import uuid,collections,subprocess,re
from parts import C
U=lambda:str(uuid.uuid4());g=lambda v:round(round(v/1.27)*1.27,2)
sheets=[('Zasilanie',lambda r:r in('J1','J15','Q1','Y1') or re.match(r'U1[0-9]$|Q1[56]$|Q2$|RT|C15$|L15$|C2[3567]$|U2|U7|C7|FL|J10|L[12]\d|L16|U42|U43|L42|L43|C1$|S1',r)),
        ('Procesor, pamieci i lacznosc',lambda r:re.match(r'U[1-4]$|U4[01]|J[479]$|J1[678]$|J2[012]$|H10|U5|H9|J[56]$',r)),
        ('USB, ekran i plytka dolna',lambda r:True)]
left=list(C);used=[]
for t,f in sheets:
    s=[c for c in left if f(c['ref'])];left=[c for c in left if c not in s];used.append((t,s))
root=U()
def build(fn,title,cs,page):
    out=[f'(kicad_sch (version 20230121) (generator pcphone) (uuid {root if page==1 else U()}) (paper "{"A2" if len(cs)>20 else "A3"}")\n(title_block (title "PC-PHONE 01: {title}") (rev "R") (comment 1 "Schemat blokowy. Jedna linia to cala grupa sygnalow."))\n(lib_symbols\n'];inst=[]
    x=60;y=30;rowh=0
    for c in cs:
        n=c['ref'];pins=list(c['pins'].items());k=(len(pins)+1)//2;w=45.72 if len(pins)>2 else 25.4;h=g(2.54*k+2.54)
        s=f'(symbol "pc:{n}" (pin_numbers hide) (in_bom yes) (on_board yes) (property "Reference" "{n}" (at 0 {h/2+1.5:.2f} 0) (effects (font (size 1.6 1.6) bold))) (property "Value" "{c["name"]}" (at 0 {-h/2-1.5:.2f} 0) (effects (font (size 1.27 1.27)))) (property "Footprint" "" (at 0 0 0) (effects (font (size 1.27 1.27)) hide)) (property "Datasheet" "" (at 0 0 0) (effects (font (size 1.27 1.27)) hide))\n (symbol "{n}_0_1" (rectangle (start {-w/2:.2f} {h/2:.2f}) (end {w/2:.2f} {-h/2:.2f}) (stroke (width 0.25) (type default)) (fill (type background))))\n (symbol "{n}_1_1"'
        P=[]
        for i,(pn,nn) in enumerate(pins):
            L=i<k;j=i if L else i-k;px=(-1 if L else 1)*g(w/2+2.54);py=g(1.27*(k-1))-2.54*j
            s+=f' (pin passive line (at {px:.2f} {py:.2f} {0 if L else 180}) (length {abs(px)-w/2:.2f}) (name "{pn}" (effects (font (size 1.1 1.1)))) (number "{pn}" (effects (font (size 1.1 1.1)) hide)))'
            P.append((px,py,L,nn))
        out.append(s+'))\n')
        W=w+76
        if x+W>(585 if len(cs)>20 else 400): x=60;y=g(y+rowh+12);rowh=0
        cx=g(x+W/2-20);cy=g(y+h/2);x+=W;rowh=max(rowh,h)
        q=f'(symbol (lib_id "pc:{n}") (at {cx} {cy} 0) (unit 1) (in_bom yes) (on_board yes) (dnp no) (uuid {U()}) (property "Reference" "{n}" (at {cx} {cy-h/2-1.5:.2f} 0) (effects (font (size 1.6 1.6) bold))) (property "Value" "{c["name"]}" (at {cx} {cy+h/2+1.5:.2f} 0) (effects (font (size 1.27 1.27)))) (property "Footprint" "" (at 0 0 0) (effects (font (size 1.27 1.27)) hide)) (property "Datasheet" "" (at 0 0 0) (effects (font (size 1.27 1.27)) hide))'
        q+=''.join(f' (pin "{pn}" (uuid {U()}))' for pn,_ in pins)+f' (instances (project "pc-phone" (path "/{root}" (reference "{n}") (unit 1)))))\n'
        inst.append(q)
        for px,py,L,nn in P: inst.append(f'(global_label "{nn}" (shape passive) (at {cx+px:.2f} {cy-py:.2f} {180 if L else 0}) (fields_autoplaced) (effects (font (size 1.1 1.1)) (justify {"right" if L else "left"})) (uuid {U()}))\n')
    open(fn,'w').write(''.join(out)+')\n'+''.join(inst)+f'(sheet_instances (path "/" (page "{page}")))\n)\n');print(title,len(cs),'y',y+rowh)
for i,(t,cs) in enumerate(used,1): build(f'out/schemat-{i}.kicad_sch',t,cs,1)
for i in(1,2,3):
    print(subprocess.run(['kicad-cli','sch','export','pdf','-o',f'out/schemat-{i}.pdf',f'out/schemat-{i}.kicad_sch'],capture_output=True,text=True).stdout.strip()[-80:])
    subprocess.run(['kicad-cli','sch','export','netlist','-o',f'/tmp/n{i}.net',f'out/schemat-{i}.kicad_sch'],capture_output=True)
got=collections.defaultdict(set)
for i in(1,2,3):
    for m in re.finditer(r'\(net \(code "\d+"\) \(name "([^"]+)"\)(.*?)(?=\(net \(code|\Z)',open(f'/tmp/n{i}.net').read(),re.S):
        for q in re.finditer(r'\(ref "([^"]+)"\) \(pin "([^"]+)"\)',m[2]): got[m[1].lstrip('/')].add(q[1]+'.'+q[2])
want=collections.defaultdict(set)
for c in C:
    for a,b in c['pins'].items(): want[b].add(c['ref']+'.'+a.replace(' ','_'))
print('sieci zgodne ze schematem:',got==want,len(got),len(want),[n for n in want if got.get(n)!=want[n]][:5])
