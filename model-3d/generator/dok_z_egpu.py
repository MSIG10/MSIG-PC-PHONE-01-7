# Generator: dok z eGPU w jednej obudowie. Karta w lewej komorze, telefon z przodu, zasilacz SFX i złącza z tyłu.
# X w prawo, przód w stronę -Y, Z w górę. Część z telefonem pochodzi ze zwykłego doku (acc.py).
# Pliki trafiają do model-3d/<nazwa>/ w tym repozytorium.
import os,sys
TU=os.path.dirname(os.path.abspath(__file__));MODEL=os.path.dirname(TU);REPO=os.path.dirname(MODEL)
def katalog(n):
    p=os.path.join(MODEL,n);os.makedirs(p,exist_ok=True);return p+os.sep
import re,shutil,json,os,sys
import lab
DK=katalog('dok'); O=katalog('dok-egpu')  # najpierw uruchom podstawka_i_dok.py
HF='  frame home = place(origin: [0, 0, 0], z: [0, 0, 1], x: [1, 0, 0])\n}\n'
def w(n,t): open(O+n+'.part.txt','w').write('partdown 3\n'+t+HF)
g=lambda v:f'{round(v,3):g} mm'
def R(a,b,c,d,r=0): return f'rect({g(b-a)}, {g(d-c)}, center: [{g((a+b)/2)}, {g((c+d)/2)}]'+(f', corner: {g(r)}' if r else '')+')'
def C(x,y,d): return f'circle(d: {g(d)}, center: [{g(x)}, {g(y)}])'
def sk(n,pl,*sh): return f'  sketch {n}_plan on {pl} {{ '+'\n    '.join(f'a{i} = {q}' for i,q in enumerate(sh))+' }\n'
def ext(n,pl,h,*sh,note=''): return (f'  // {note}\n' if note else '')+sk(n,pl,*sh)+f'  {n} = extrude({n}_plan, {g(h)})\n'
def cut(n,pl,h,*sh,note=''): return (f'  // {note}\n' if note else '')+sk(n,pl,*sh)+f'  {n} = cut({n}_plan, depth: {g(h)})\n'
XY=lambda z:f'xy({g(z)})'; YZ=lambda x:f'yz({g(x)})'; XZ=lambda y:f'xz({g(-y)})'   # YZ: w górę +X, cięcie w -X; XZ: w górę -Y, cięcie w +Y
Y0,Y1=-62,237; HX=66; BX=-140; H=174; HB=24; HR=96; YB=100   # obrys, wysokości, początek bloku z zasilaczem
CREAM,DARK,ACC='#d8cfbd','#3a444a','#c96f3b'
MAT='  material "PC"\n'; MADE='  made by print(process: "FDM")\n  or made by mold\n'
for p in('phone','display','case','case_magnets','sink','sink_pad','fan','guard'): shutil.copy(DK+p+'.part.txt',O)
# ---------------- korpus z telefonem i zasilaczem
s=open(DK+'body.part.txt').read()
def rep(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:70]); s=s.replace(a,b)
def drop(name,until):
    global s
    i=s.index(name); j=s.index(until,i); s=s[:i]+s[j:]
rep('part "Korpus doku"','part "Korpus z telefonem i zasilaczem"'); rep('material "PETG"','material "PC"'); rep('or made by print(process: "SLS"), material "PA12"','or made by mold')
rep('// Niska skrzynka na elektronikę i stal, telefon stoi tuż nad stołem','// Niska podstawa na elektronikę portów, telefon stoi tuż nad stołem')
rep('outline = rect(124 mm, 132 mm, center: [0, 20 mm], corner: 14 mm)',f'outline = polygon([[-66 mm, {Y0} mm], [66 mm, {Y0} mm], [66 mm, {Y1} mm], [-66 mm, {Y1} mm]], corner: [1 mm, 14 mm, 4 mm, 1 mm])')
rep('a = rect(118 mm, 126 mm, center: [0, 20 mm], corner: 11 mm) & rect(130 mm, 120 mm, center: [0, 39 mm])','a = '+R(-63,63,-21,234,3))
rep('a = rect(118 mm, 126 mm, center: [0, 20 mm], corner: 11 mm) & rect(130 mm, 40 mm, center: [0, -40 mm])','a = '+R(-63,63,-59,-8,8))
drop('  // Wycięcie z przodu do samego stołu','  // Wtyk USB-C przechodzi przez półkę')
rep('// Wtyk USB-C przechodzi przez półkę, jego płytkę dociska od środka mała belka','// Dwa wtyki USB-C przechodzą przez półkę: jeden dla karty, drugi dla portów i zasilania')
rep('sketch plug_plan on plug_frame { a = rect(13 mm, 8.2 mm, corner: 2 mm) }','sketch plug_plan on plug_frame { a = rect(13 mm, 8.2 mm, corner: 2 mm)\n    b = rect(13 mm, 8.2 mm, center: [-15 mm, 0], corner: 2 mm) }')
rep('a = rect(27 mm, 15 mm, center: [6.8 mm, 0])','a = rect(42.5 mm, 15 mm, center: [-0.7 mm, 0])')
rep('b = circle(d: 2.1 mm, center: [16 mm, 4.4 mm]) }','b = circle(d: 2.1 mm, center: [16 mm, 4.4 mm]) }')
drop('  // Otwory złączy z tyłu','  // Miejsce telefonu w etui')
rep('[[4.401 mm, 30.289 mm], [-12.732 mm, 49.295 mm], [7.448 mm, 104.737 mm], [28.685 mm, 97.007 mm]]','[[4.401 mm, 30.289 mm], [-12.732 mm, 49.295 mm], [7.448 mm, 104.737 mm], [26.805 mm, 97.691 mm], [6.797 mm, 42.719 mm], [7.479 mm, 38.746 mm]]')  # żebro kończy się tuż przed kratką
rep('rect(73 mm, 80 mm, center: [0, 68.0 mm])','rect(71.6 mm, 79 mm, center: [0, 68.0 mm])')
i=s.index('  // Miejsce telefonu w etui'); tail=s[i:]; s=s[:i]
DY=151
s+=f'''  // Blok z tyłu mieści gotowy zasilacz SFX, skos zostawia miejsce na powietrze dla wentylatora telefonu
  sketch rear_plan on yz(-66 mm) {{ a = polygon([[{YB} mm, 21 mm], [{Y1} mm, 21 mm], [{Y1} mm, {HR} mm], [128 mm, {HR} mm], [{YB} mm, 66 mm]], corner: [0 mm, 0 mm, 6 mm, 8 mm, 8 mm]) }}
  rear = extrude(rear_plan, 132 mm)
'''
s+=cut('psu_room',XY(93),68.8,R(-63.4,63.4,103,234,3)+' & '+R(-70,70,128,240),note='Komora zasilacza z półką 3 mm nad elektroniką portów')
s+=f'  // Miejsce na przewody zasilacza\n  sketch cable_room_plan on yz(63.4 mm) {{ a = polygon([[103 mm, 24 mm], [103 mm, 64.6 mm], [129.4 mm, 92.4 mm], [136 mm, 92.4 mm], [136 mm, 24 mm]]) }}\n  cable_room = cut(cable_room_plan, depth: 126.8 mm)\n'
s+=cut('cable_drop',XY(30),12,R(-30,30,106,124,3),note='Przejście przewodu 12 V do płytki portów')
s+=cut('cable_side',YZ(-60),10,R(112,129,30,62,4),R(-34,-14,5,15,3),note='Przejścia do komory karty: przewody zasilania i krótki kabel 40 Gb/s')
s+=cut('psu_window',XZ(230),12,R(-58,58,30,83,2),*[C(x,z,4) for x,z in((-56.5,86),(56.5,86),(-60.4,40),(60.4,40))],note='Zasilacz ma własne gniazdo sieciowe i sam wychodzi na tył')
s+=cut('psu_vent',XY(100),12,*[f'slot(from: [-44 mm, {y} mm], to: [44 mm, {y} mm], width: 5 mm)' for y in range(144,226,9)],note='Wlot powietrza do wentylatora zasilacza')
s+=cut('io',XZ(230),12,R(-45,-35,DY-DY+6.1,10.3,.8),R(-27,-11,6.1,12.7,.8),R(-5,5,6.1,10.3,.8),R(9.8,24.2,6.1,14.5,.8),R(30.5,47.5,6,20.8,.8),note='Te same złącza co w zwykłym doku')
s+=cut('side_io',YZ(70),8,R(35.4,45.4,6.1,10.3,.8),C(52,9.4,7),note='Z boku pod ręką drugi USB-C i jack')
s+=cut('slits',YZ(70),8,*[f'slot(from: [{y} mm, 13.6 mm], to: [{y} mm, 17.4 mm], width: 2.8 mm)' for y in [*range(64,97,6),*range(180,226,6)]],note='Tędy wychodzi powietrze znad płytki portów')
s+='  frame rear_face = place(origin: [0 mm, 237 mm, 0 mm], z: [0, 1, 0], x: [-1, 0, 0])\n  // Podpisy złączy, czyta się je od tyłu\n  sketch names_plan on rear_face { '+'\n    '.join(f't{i} = text("{t}", height: 2.8 mm, font: bold, at: [{x} mm, 22.6 mm], align: center)' for i,(t,x) in enumerate((('USB-C',40),('HDMI',19),('USB-C',0),('USB-A',-17),('LAN',-39))))+' }\n  names = cut(names_plan, depth: 0.5 mm)\n  color names.floor "#5b5346"\n'
s+=cut('button_hole',XY(30),20,C(44,-51,10.4),C(33.5,-51,2.2),note='Przycisk bezpiecznego odłączania karty i światełko')
s+='  sketch eject_plan on xy(24 mm) { a = text("ODŁĄCZ KARTĘ", height: 3 mm, font: bold, at: [10 mm, -52.5 mm], align: center) }\n  eject = cut(eject_plan, depth: 0.5 mm)\n  color eject.floor "#5b5346"\n'
BOS=[(-54,-50),(20,-50),(-57,88),(57,88),(-57,226),(57,226)]
s+=ext('bosses',XY(3),18.5,*[C(x,y,8) for x,y in BOS],note='Słupki dna z otworami na śruby M3')+cut('taps',XY(15),13,*[C(x,y,2.6) for x,y in BOS])
BLT=[(-40,12),(60,12),(107,45),(205,12)]          # śruby M4 łączące obie części, y i z
s+=cut('joint_holes',YZ(-60),8,*[C(y,z,4.4) for y,z in BLT],note='Śruby M4 łączą obie części w jedno urządzenie')
s+=lab.front(f'xz({-Y0} mm)','eGPU Dock',7,0,8.2,lab.INK)
open(O+'body.part.txt','w').write(s+tail)
t='part "Dno pod telefonem" {\n'+MAT+f'  color "#b7a78f"\n'+MADE+ext('plate',XY(0),3,R(-62.6,62.6,-58.6,233.6,3)+' - '+R(100,101,0,1) if 0 else R(-62.6,62.6,-58.6,233.6,8),note='Trzyma płytkę portów, przykręcane sześcioma śrubami M3')
t+=ext('posts',XY(2.9),2.1,*[C(x,y+DY,6) for x,y in((-44,37),(44,37),(-43,70),(20,62))],C(51,36,5),C(51,54,5))+cut('holes',XY(4),5,*[C(x,y,3.4) for x,y in BOS])+cut('vents',XY(4),5,*[f'slot(from: [{x} mm, 196 mm], to: [{x} mm, 224 mm], width: 3 mm)' for x in range(-28,36,8)],note='Dopływ powietrza pod płytką portów')
t+=lab.block('plate.bottom',26,'eGPU Dock',0,-45,lab.INK,(0,0,0),(0,0,-1),(1,0,0),(0,-1,0))
lab.sticker(O+'qr_label.part.txt',26)
w('lid',t)
# ---------------- komora karty
bay=lambda e:f'polygon([[{BX+e} mm, {Y0+e} mm], [{-HX-e if e else -HX} mm, {Y0+e} mm], [{-HX-e if e else -HX} mm, {Y1-e} mm], [{BX+e} mm, {Y1-e} mm]], corner: [{max(14-e,1)} mm, 1 mm, 1 mm, {max(8-e,1)} mm])'
t='part "Komora karty graficznej" {\n'+MAT+f'  color "{CREAM}"\n  made by print(process: "FDM")\n  or made by laser then bend, material "5052-H32"\n'
t+=ext('shell',XY(0),H,bay(0),note='Wąska wieża, karta stoi w niej pionowo i dmucha w stronę kratki')+'  soft = fillet(edges(shell.top, shell.sides), 3 mm)\n'
t+=cut('room',XY(H-3),H-6,bay(3),note='Wnętrze 68 mm szerokości, na karty do ok. 285 x 125 x 55 mm')
t+=cut('panel_window',YZ(-130),20,R(-44,219,14,160,4),note='Lewy bok otwarty, zakrywa go zdejmowana kratka')+cut('panel_seat',YZ(-138.4),5,R(-49,224,9,165,6))
t+=ext('panel_posts',YZ(-138.4),6,*[C(y,z,9) for y,z in((-44,14),(219,14),(-44,160),(219,160))])+cut('panel_taps',YZ(-131),12,*[C(y,z,2.6) for y,z in((-44,14),(219,14),(-44,160),(219,160))])
t+=cut('roof',XY(H+1),6,*[f'slot(from: [-128 mm, {y} mm], to: [-78 mm, {y} mm], width: 5 mm)' for y in range(-42,224,8)],note='Ciepłe powietrze z karty wychodzi górą, z dala od telefonu')
t+=cut('bracket_window',XZ(230),10,R(-119,-71,13,136,1.5),note='Tył karty z wyjściami na monitory')+cut('rear_vents',XZ(230),10,*[f'slot(from: [{x} mm, 149 mm], to: [{x} mm, 164 mm], width: 5 mm)' for x in range(-126,-72,8)])
t+=cut('cable_side',YZ(-60),10,R(112,129,30,62,4),R(-34,-14,5,15,3),note='Przejścia na przewody z drugiej części')
t+=ext('board_posts',XY(2.9),5.1,*[C(x,y,7) for x in(-132,-84) for y in(-14,194)],note='Słupki pod płytkę eGPU')+cut('board_taps',XY(9),5.5,*[C(x,y,2.6) for x in(-132,-84) for y in(-14,194)])
t+=cut('joint_taps',YZ(-60),10,*[C(y,z,3.4) for y,z in BLT])
t+='  frame rear_face = place(origin: [0 mm, 237 mm, 0 mm], z: [0, 1, 0], x: [-1, 0, 0])\n  sketch names_plan on rear_face { a = text("MONITOR", height: 3.4 mm, font: bold, at: [95 mm, 139.2 mm], align: center) }\n  names = cut(names_plan, depth: 0.5 mm)\n  color names.floor "#5b5346"\n'
w('bay',t)
t=f'part "Kratka boczna" {{\n  material "Mild steel" (density: 7850 kg/m3)\n  color "{DARK}"\n  made by laser\n'+ext('sheet',YZ(-140),1.5,R(-48.5,223.5,9.5,164.5,5.5),note='Blacha 1,5 mm, zdejmowana, żeby wymienić kartę')
t+=cut('slots',YZ(-138),3,*[f'slot(from: [{y} mm, {z0} mm], to: [{y+dy} mm, {z1} mm], width: 4.6 mm)' for z0,z1 in((24,62),(70,108),(116,150)) for y,dy in((y,0) for y in range(-36,214,8))],note='Ok. 45 procent powierzchni jest otwarte')
t+=cut('holes',YZ(-138),3,*[C(y,z,3.2) for y,z in((-44,14),(219,14),(-44,160),(219,160))])
w('panel',t)
# ---------------- karta, płytka eGPU, zasilacz
cx0,cx1=-118,-73; cy0,cy1=-48,232; cz0,cz1=22,137
t=f'part "Karta graficzna, gabaryt Arc B580" {{\n  material "Electronics" (density: 540 kg/m3)\n  color "#23292d"\n  mass 786 g\n  bought\n  // rough: 280 x 115 x 45 mm, dwa sloty, jedno zasilanie 8-pin. Położenie wtyków założone\n'
t+=ext('cooler',YZ(cx0),42,R(cy0,cy1-1,cz0+2,cz1,6))+'  soft = fillet(edges(cooler.start, cooler.sides), 2 mm)\n'+ext('back',YZ(cx1-3.1),3.1,R(cy0+4,cy1-1,cz0,cz1-1,3))+'  color back "#3a444a"\n'
FY=(20,128)
t+=cut('fan_wells',YZ(cx0+9),12,*[C(y,80,94) for y in FY])+ext('hubs',YZ(cx0+3),7,*[C(y,80,34) for y in FY])
import math
bl=[]
for y in FY:
    for k in range(9):
        a=math.radians(k*40); b=a+.5
        p=[(y+16*math.cos(a),80+16*math.sin(a)),(y+45*math.cos(b),80+45*math.sin(b)),(y+45*math.cos(b+.33),80+45*math.sin(b+.33)),(y+16*math.cos(a+.45),80+16*math.sin(a+.45))]
        bl.append('polygon(['+', '.join(f'[{u:.2f} mm, {v:.2f} mm]' for u,v in p)+'])')
t+=ext('blades',YZ(cx0+4.5),5,*bl)+'  color blades "#5c6870"\n  color hubs "#5c6870"\n'
t+=ext('fingers',YZ(-75.8),1.6,R(92,173,13,24))+'  color fingers "#e8cf7a"\n'+ext('power',YZ(-92),16,R(24,46,cz1-1,cz1+7))+'  color power "#0f1214"\n'
t+=ext('bracket',XZ(233.4),2.6,R(-116,-73.2,14,134,1),note='Blaszka z wyjściami obrazu')+'  color bracket "#c9ced1"\n'
t+=ext('outs',XZ(236),3,*[R(-90,-79,z,z+17,1) for z in(34,56,78,100)],note='Trzy DisplayPort i jedno HDMI')+'  color outs "#0f1214"\n'
w('gpu',t)
t='part "Płytka eGPU, klasa ADT-Link UT3G" {\n  material "Electronics" (density: 2200 kg/m3)\n  color "#2f6f9f"\n  mass 120 g\n  bought\n  // rough: 220 x 65 mm, ASM2464PD, wejście USB4 40 Gb/s, gniazdo x16 pracuje jako PCIe 4.0 x4\n'
t+=ext('board',XY(8),1.6,R(-136.5,-71.5,-20,200)+''.join(f' - {C(x,y,3.2)}' for x in(-132,-84) for y in(-14,194)))
t+=ext('slot',XY(9.5),11,R(-79,-71.6,88,177)+' - '+R(-76.2,-73.8,91,174))+'  color slot "#22292d"\n'+ext('usb',XY(9.5),3.2,R(-104,-95,-22,-13,1))+'  color usb "#c9ced1"\n'+ext('chip',XY(9.5),1.2,R(-108,-96,20,32))+ext('power',XY(9.5),12,R(-134,-124,60,112))+'  color power "#f4ead8"\n  color chip "#22292d"\n'
w('egpu_board',t)
t='part "Gotowy zasilacz SFX 450 W" {\n  material "Power supply" (density: 1500 kg/m3)\n  color "#2b3033"\n  mass 1200 g\n  bought\n  // rough: standard SFX 125 x 100 x 63,5 mm, z certyfikatem i własnym gniazdem sieciowym\n'
t+=ext('box',XY(24.6),63.5,R(-62.5,62.5,133.6,233.6,2))+cut('fan_well',XY(90),6,C(0,183,92))+ext('grille',XY(83),4.5,*[f'{C(0,183,d)} - {C(0,183,d-3)}' for d in(88,66,44,22)],R(-46,46,181.6,184.4),R(-1.4,1.4,137,229))+'  color grille "#8a949a"\n'
t+=ext('socket',XZ(236.4),3.2,R(26,54,38,60,2)+' - '+R(30,50,42,56,3),note='Gniazdo sieciowe i wyłącznik')+ext('switch',XZ(236.4),3.2,R(30,50,66,78,1))+'  color socket "#0f1214"\n  color switch "#c9ced1"\n'
t+=ext('exhaust',XZ(234.4),1,*[f'slot(from: [{x} mm, 38 mm], to: [{x} mm, 76 mm], width: 3.4 mm)' for x in range(-50,20,7)])+'  color exhaust "#0f1214"\n'
w('psu',t)
# ---------------- płytka portów, boczne złącza, wtyki
def bx(n,ti,col,note,bs,m):
    q=f'part "{ti}" {{\n  material "Electronics" (density: 2200 kg/m3)\n  color "{col}"\n  mass {m} g\n  bought\n  // rough: {note}\n'
    for nm,x0,x1,y0,y1,z0,z1,cc in bs: q+=ext(nm,XY(z0),z1-z0,R(x0,x1,y0,y1))+(f'  color {nm} "{cc}"\n' if cc else '')
    w(n,q)
hub=[('board',-48,48,32,78,5,6.6,None),('usbc0',-44.4,-35.6,76,84.5,6.6,9.8,'#c9ced1'),('hdmi',-26.5,-11.5,72,84.5,6.6,12.2,'#c9ced1'),('usbc1',-4.4,4.4,76,84.5,6.6,9.8,'#c9ced1'),('usba',10.4,23.6,70,84.5,6.6,14,'#c9ced1'),('lan',31,47,63,84.5,6.6,20.4,'#c9ced1'),('chip1',-12,0,48,60,6.6,7.6,'#2b3033'),('chip2',-38,-30,52,60,6.6,7.5,'#2b3033'),('chip3',14,22,54,62,6.6,7.6,'#2b3033'),('pd',-46,-26,33,47,6.6,14,'#e8cf7a'),('coil',-22,-13,34,43,6.6,12,'#2b3033')]
bx('hub','Płytka portów i ładowania telefonu','#2b4fa3','hub USB 3.2 z HDMI, USB-C, USB-A, Ethernetem i przetwornicą 12 V na USB-C PD do 65 W, gabaryty założone',[(n,a,b,c+DY,d+DY,e,f,k) for n,a,b,c,d,e,f,k in hub],55)
bx('side_board','Boczne złącza','#2b4fa3','USB-C i jack na małej płytce, taśma do płytki portów',[('board',48,60.5,33,57,5,6.6,None),('usbc',56.5,64.5,36,44.8,6.6,9.8,'#c9ced1'),('jack',50,62.9,48.5,55.5,6.6,12.2,'#2b3033')],8)
p=open(DK+'plug.part.txt').read()
p=p.replace('part "Wtyk USB-C na małej płytce"','part "Dwa wtyki USB-C na jednej płytce"').replace('// rough: wtyk na płytce 26 x 14 mm','// rough: dwa wtyki co 15 mm na płytce 41 x 14 mm').replace('do huba idzie krótka taśma','jeden idzie do karty, drugi do portów')
p=p.replace('{ a = rect(12 mm, 6.4 mm, corner: 2 mm) }','{ a = rect(12 mm, 6.4 mm, corner: 2 mm)\n    b = rect(12 mm, 6.4 mm, center: [-15 mm, 0], corner: 2 mm) }').replace('to: [2.89 mm, 0 mm], width: 2.56 mm) }','to: [2.89 mm, 0 mm], width: 2.56 mm)\n    b = slot(from: [-17.89 mm, 0 mm], to: [-12.11 mm, 0 mm], width: 2.56 mm) }').replace('rect(26 mm, 14 mm, center: [6.8 mm, 0])','rect(41 mm, 14 mm, center: [-0.7 mm, 0])')
open(O+'plug.part.txt','w').write(p)
p=open(DK+'plug_clip.part.txt').read().replace('Docisk wtyku USB-C','Docisk wtyków USB-C').replace('rect(26 mm, 14 mm, center: [6.8 mm, 0], corner: 1 mm)','rect(41 mm, 14 mm, center: [-0.7 mm, 0], corner: 1 mm)').replace('"PETG"','"PC"'); open(O+'plug_clip.part.txt','w').write(p)
w('button','part "Przycisk odłączania i światełko" {\n  material "PC"\n  color "'+ACC+'"\n  bought\n'+ext('cap',XY(17),8.4,C(44,-51,9.8))+ext('led',XY(17),7.1,C(33.5,-51,2)))
w('bolts','part "Śruby M4 łączące obie części" {\n  material "304 stainless"\n  color "#b9c0c4"\n  bought\n'+ext('heads',YZ(-63),2.4,*[C(y,z,7.2) for y,z in BLT])+ext('rods',YZ(-69),6.1,*[C(y,z,3.3) for y,z in BLT]))
FT=[(-126,-48),(-52,-36),(52,-36),(-126,223),(-52,206),(52,206)]
w('feet','part "Gumowe nóżki" {\n  material "Silicone" (density: 1100 kg/m3)\n  color "#2b3033"\n  bought\n'+ext('feet',XY(-4),4,*[C(x,y,14) for x,y in FT]))
# ---------------- złożenie
P1=['body','lid','bay','panel','gpu','egpu_board','psu','hub','side_board','plug','plug_clip','button','bolts','feet','sink','sink_pad','fan','guard']; P2=['phone','display','case','case_magnets']
a='partdown 3\nassembly "Dok z eGPU w jednej obudowie" {\n'+''.join(f'  use {p} = part("{p}.part")\n' for p in P1+['qr_label']+P2)+'  joint base = fixed(world, body.home, same_way: true)\n'+''.join(f'  joint j_{p} = fixed(body.home, {p}.home, same_way: true)\n' for p in P1[1:])+''.join(f'  joint j_{p} = fixed(body.seat, {p}.home, same_way: true)\n' for p in P2)+'  joint j_qr = fixed(lid.qr_seat, qr_label.home, same_way: true)\n  check no_collisions(sweep: [])\n}\n'
open(O+'main.asm.txt','w').write(a)
