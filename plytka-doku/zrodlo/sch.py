# Cztery arkusze schematu z tej samej listy połączeń, potem odczyt listy sieci i porównanie
import uuid,collections,subprocess,re,sys
from parts import *
U_=lambda:str(uuid.uuid4());g=lambda v:round(round(v/1.27)*1.27,2);root=U_()
SH=[Z,U,A,E]
def build(i,t,cs):
    big=True
    o=[f'(kicad_sch (version 20230121) (generator msigdock) (uuid {root if i==1 else U_()}) (paper "A3")\n(title_block (title "MSIG Dock, płytka portów: {t}") (rev "A") (comment 1 "Schemat połączeń. Nazwy nóżek układów są funkcjonalne, bez numerów z kart."))\n(lib_symbols\n'];inst=[]
    x=12;y=24;rowh=0;XM=412
    for c in cs:
        n=c['ref'];pins=sorted(c['pins'].items(),key=lambda q:0) ;k=(len(pins)+1)//2;w=45.72 if len(pins)>2 else 25.4;h=g(2.54*k+2.54)
        nm=c['kind'].replace('"','')
        ef=lambda s,e='':f'(effects (font (size {s} {s})){e})'
        s=f'(symbol "d:{n}" (pin_numbers hide) (in_bom yes) (on_board yes) (property "Reference" "{n}" (at 0 {h/2+1.5:.2f} 0) {ef(1.6)}) (property "Value" "{nm}" (at 0 {-h/2-1.5:.2f} 0) {ef(1.27)}) (property "Footprint" "" (at 0 0 0) {ef(1.27," hide")}) (property "Datasheet" "" (at 0 0 0) {ef(1.27," hide")}) (symbol "{n}_1_1" (rectangle (start {-w/2:.2f} {h/2:.2f}) (end {w/2:.2f} {-h/2:.2f}) (stroke (width 0.25) (type default)) (fill (type background)))'
        Q=[]
        for j,(pn,nn) in enumerate(pins):
            L=j<k;m=j if L else j-k;px=(-1 if L else 1)*g(w/2+2.54);py=g(1.27*(k-1))-2.54*m
            s+=f' (pin passive line (at {px:.2f} {py:.2f} {0 if L else 180}) (length {abs(px)-w/2:.2f}) (name "{pn}" {ef(1.1)}) (number "{pn}" {ef(1.1)}))';Q.append((px,py,L,nn))
        o.append(s+'))\n');WW=w+52
        if x+WW>XM: x=12;y=g(y+rowh+12);rowh=0
        cx=g(x+WW/2);cy=g(y+h/2);x+=WW;rowh=max(rowh,h)
        q=f'(symbol (lib_id "d:{n}") (at {cx} {cy} 0) (unit 1) (in_bom yes) (on_board yes) (dnp no) (uuid {U_()}) (property "Reference" "{n}" (at {cx} {cy-h/2-3.6:.2f} 0) {ef(1.6)}) (property "Value" "{nm}" (at {cx} {cy-h/2-1.5:.2f} 0) {ef(1.1)}) (property "Footprint" "" (at {cx} {cy} 0) {ef(1.27," hide")}) (property "Datasheet" "{c["src"]}" (at {cx} {cy} 0) {ef(1.27," hide")})'
        q+=f' (property "Opis" "{c["name"]}" (at {cx} {cy+h/2+1.8:.2f} 0) {ef(1.1)})'
        q+=''.join(f' (pin "{pn}" (uuid {U_()}))' for pn,_ in pins)+f' (instances (project "msig-dock" (path "/{root}" (reference "{n}") (unit 1)))))\n';inst.append(q)
        for px,py,L,nn in Q: inst.append(f'(global_label "{nn}" (shape passive) (at {cx+px:.2f} {cy-py:.2f} {180 if L else 0}) (fields_autoplaced) (effects (font (size 1.1 1.1)) (justify {"right" if L else "left"})) (uuid {U_()}))\n')
    open(f'out/schemat-{i}.kicad_sch','w').write(''.join(o)+')\n'+''.join(inst)+'(sheet_instances (path "/" (page "1")))\n)\n');print(i,t,len(cs),'części, dół',y+rowh)
got=collections.defaultdict(set)
for i,t in enumerate(SH,1):
    cs=sorted([c for c in P if c['sh']==t],key=lambda c:(-len(c['pins']),c['ref']));build(i,t,cs)
    r=subprocess.run(['kicad-cli','sch','export','pdf','-o',f'out/schemat-{i}.pdf',f'out/schemat-{i}.kicad_sch'],capture_output=True,text=True)
    subprocess.run(['kicad-cli','sch','export','netlist','-o',f'/tmp/n{i}.net',f'out/schemat-{i}.kicad_sch'],capture_output=True)
    for m in re.finditer(r'\(net \(code "\d+"\) \(name "([^"]+)"\)(.*?)(?=\(net \(code|\Z)',open(f'/tmp/n{i}.net').read(),re.S):
        for q in re.finditer(r'\(ref "([^"]+)"\) \(pin "([^"]+)"\)',m[2]): got[m[1].lstrip('/')].add(q[1]+'.'+q[2])
want=collections.defaultdict(set)
for c in P:
    for a,b in c['pins'].items(): want[b].add(c['ref']+'.'+a)
print('sieci zgodne ze schematem:',got==want,len(got),len(want),[(n,got.get(n,set())^want[n]) for n in want if got.get(n)!=want[n]][:3])
import pcbnew as p
b=p.LoadBoard('out/plytka-portow.kicad_pcb');pc=collections.defaultdict(set)
for f in b.GetFootprints():
    for a in f.Pads():
        if a.GetNetname(): pc[a.GetNetname()].add(f.GetReference()+'.'+a.GetNumber())
print('sieci zgodne z płytką:',pc==want,len(pc))
