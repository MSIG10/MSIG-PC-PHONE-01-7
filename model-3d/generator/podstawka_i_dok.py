# Pliki trafiają do model-3d/<nazwa>/ w tym repozytorium.
import os,sys
TU=os.path.dirname(os.path.abspath(__file__));MODEL=os.path.dirname(TU);REPO=os.path.dirname(MODEL)
def katalog(n):
    p=os.path.join(MODEL,n);os.makedirs(p,exist_ok=True);return p+os.sep
KAT={'stand':'podstawka','dock':'dok'}
import math,sys
import lab,gniazda
from gniazda import F,MET,GOLD,BLK
HF='  frame home = place(origin: [0, 0, 0], z: [0, 0, 1], x: [1, 0, 0])\n}\n'
def mk(D,a,yo,zo):
    s,c=math.sin(math.radians(a)),math.cos(math.radians(a))
    def w(n,t): open(katalog(KAT[D])+n+'.part.txt','w').write('partdown 3\n'+t+HF)
    def fr(name,n,v=0,x=0): # punkt na oparciu: v wzdłuż telefonu, n w stronę użytkownika
        return f'  frame {name} = place(origin: [{x} mm, {yo+v*s-n*c:.4f} mm, {zo+v*c+n*s:.4f} mm], z: [0, {-c:.6f}, {s:.6f}], x: [1, 0, 0])\n'
    def pt(v,n): return (round(yo+v*s-n*c,3),round(zo+v*c+n*s,3))
    return w,fr,pt
import shutil
def seat(pt,a):
    y,z=pt(0,7.25);return f'  // Miejsce telefonu w etui, plecki etui leżą na oparciu\n  frame seat = place(origin: [0 mm, {y} mm, {z} mm], z: [0, {math.sin(math.radians(a)):.6f}, {math.cos(math.radians(a)):.6f}], x: [1, 0, 0])\n'
P17=katalog('telefon')
def phone(D,w):
    for f,p in(('case_magnets',katalog('etui')),('display',P17)): shutil.copy(p+f+'.part.txt',katalog(KAT[D]))
    open(katalog(KAT[D])+'case.part.txt','w').write(lab.bez_napisu(open(katalog('etui')+'case.part.txt').read()))   # napis etui jest tylko w modelu etui
    w('phone','partdown_x'.replace('partdown_x','')+'''part "Telefon (makieta)" {
  material "Phone" (density: 2350 kg/m3)
  color "#b7a78f"
  mass 316 g
  bought
  // Tylko obrys telefonu, żeby sprawdzić dopasowanie, ekran jest osobną częścią
  sketch plan on xz(-6.2 mm) { outline = rect(80 mm, 167 mm, center: [0, 83.5 mm], corner: 8 mm) }
  body = extrude(plan, 12.45 mm)
  sketch seat_plan on xz(6.25 mm) { a = rect(77.4 mm, 164.4 mm, center: [0, 83.5 mm], corner: 6.7 mm) }
  seat = cut(seat_plan, depth: 1.7 mm)
  sketch cam_plan on xz(-8.4 mm) { a = slot(from: [-24 mm, 153 mm], to: [-12.25 mm, 153 mm], width: 20 mm) }
  cam = extrude(cam_plan, 2.3 mm)
  color cam "#c96f3b"
  sketch key_plan on yz(39.9 mm) { a = slot(from: [0 mm, 97 mm], to: [0 mm, 111 mm], width: 3.2 mm)
    b = slot(from: [0 mm, 118 mm], to: [0 mm, 138 mm], width: 3.2 mm) }
  keys = extrude(key_plan, 0.6 mm)
  color keys "#c96f3b"
  sketch usb_plan on xy(14 mm) { a = slot(from: [4.6 mm, 0 mm], to: [10.4 mm, 0 mm], width: 3 mm)
    b = slot(from: [-10.4 mm, 0 mm], to: [-4.6 mm, 0 mm], width: 3 mm) }
  usb = cut(usb_plan, depth: 15 mm)
''')
PH=['phone','display','case','case_magnets']
def asm(D,t,ps,qr=None):
    s=f'partdown 3\nassembly "{t}" {{\n'+''.join(f'  use {p} = part("{f}.part")\n' for p,f in ps)
    s+=f'  joint base = fixed(world, {ps[0][0]}.home, same_way: true)\n'+''.join(f'  joint j_{p} = fixed({ps[0][0]}.{"seat" if p in PH else "home"}, {p}.home, same_way: true)\n' for p,_ in ps[1:])
    if qr: s=s.replace('  use phone =','  use qr_label = part("qr_label.part")\n  use phone =',1)+f'  joint j_qr = fixed({qr}.qr_seat, qr_label.home, same_way: true)\n'
    open(katalog(KAT[D])+'main.asm.txt','w').write(s+'  check no_collisions(sweep: [])\n}\n')
# ---------------- podstawka
w,fr,pt=mk('stand',25,-25.5,10)
phone('stand',w)
BK=-13.4 # tył oparcia, równoległy do telefonu
BH=BK+.06 # łuk jest zatopiony o 0,06 mm, żeby nie powstały powierzchnie na styk
_j=(round(pt(0,BH)[0]+(12.94-pt(0,BH)[1])*math.tan(math.radians(25)),3),12.94) # miejsce, gdzie tył oparcia schodzi na podstawę
BL=[pt(26,BH),pt(26,BK+4),(_j[0]-4,10),(_j[0]+17,10),(_j[0]+17,12.94),_j]; BLC=[0,0,0,0,0,10]
CH=[pt(40,-7.4),pt(6,-7.4),(-20+1.5,8.2),(-20+1.5,8),(70,4),(70,9),(61.8,9),(59,11.3),(-10,11.3),pt(9,-10.9),pt(40,-10.9)]
PL=lambda ps: ', '.join(f'[{y} mm, {z} mm]' for y,z in ps)
PV,PN=-5.4,15.3 # wgłębienie na telefon: dno 2,6 mm pod etui, przednia ścianka 0,8 mm przed etui
hook=[pt(-2.8,13),pt(-2.8,-1.6),(-24,2),(round(pt(-2.8,13)[0]+1,3),2)]
w('body','''part "Korpus podstawki" {
  material "PETG"
  color "#d8cfbd"
  made by print(process: "FDM")
  or made by print(process: "SLS"), material "PA12"
  // Szeroka, niska stopa z miejscem na stalowy ciężarek od spodu
  sketch foot_plan on xy { outline = rect(100 mm, 142 mm, center: [0, 19 mm], corner: 18 mm) }
  foot = extrude(foot_plan, 13 mm)
  foot_soft = fillet(edges(foot.top, foot.sides), 3 mm)
  // Przód ma tę samą wysokość co reszta podstawy. Telefon stoi w samym wgłębieniu, pochylonym tak jak on
  frame pocket_top = place(origin: [0 mm, '''+f'{pt(25,0)[0]:.4f} mm, {pt(25,0)[1]:.4f}'+''' mm], z: [0, '''+f'{math.sin(math.radians(25)):.6f}, {math.cos(math.radians(25)):.6f}'+'''], x: [1, 0, 0])
  sketch pocket_plan on pocket_top { a = rect(86.4 mm, '''+f'{PN+1.4:.2f} mm, center: [0, {-(PN-1.4)/2:.2f}'+''' mm], corner: 5 mm) }
  pocket = cut(pocket_plan, depth: '''+f'{25-PV:.1f}'+''' mm)
  // Oparcie pochylone o 25 stopni
'''+fr('rest',-1.4)+'''  sketch rest_plan on rest { outline = rect(68 mm, 94.5 mm, center: [0, 42.75 mm], corner: 20 mm) + rect(68 mm, 40 mm, center: [0, 15.5 mm]) }
  rest_plate = extrude(rest_plan, 12 mm, down: true)
  // Tył oparcia jest równoległy do telefonu. Łagodne przejście w podstawę zastępuje klin
  sketch blend_plan on yz(-34 mm) { a = polygon(['''+PL(BL)+'''], corner: ['''+', '.join(f'{x} mm' for x in BLC)+''']) }
  blend = extrude(blend_plan, 68 mm)
  // Dwie listwy na dnie wgłębienia podpierają dolną ściankę etui poza portami i głośnikiem, telefon bez etui stoi na wkładce 2,6 mm
'''+''.join(f'''  sketch hook{k}_plan on yz({x-2.3:.1f} mm) {{ a = polygon([{PL(hook)}]) }}
  hook{k} = extrude(hook{k}_plan, 4.6 mm)
''' for k,x in enumerate((-29.7,29.7)))+'''  // Gniazdo ładowarki Qi2, środek 57 mm nad dolną krawędzią telefonu
  sketch puck_plan on rest { a = circle(d: 59.2 mm, center: [0, 57 mm]) }
  puck_seat = cut(puck_plan, depth: 6.5 mm)
  // Otwór oddaje ciepło i pozwala wypchnąć ładowarkę
  sketch vent_plan on rest { a = circle(d: 20 mm, center: [0, 57 mm]) }
  vent = cut(vent_plan, depth: 60 mm)
  // Kanał na przewód: w dół środkiem oparcia, potem pod wierzchem podstawy nad ciężarkiem, do gniazda z tyłu. Otwarty od spodu
  sketch cable_plan on yz(3 mm) { a = polygon(['''+PL(CH)+''']) }
  cable = cut(cable_plan, depth: 6 mm)
  // Kieszeń na ciężarek
  sketch weight_plan on foot.bottom { a = rect(80.6 mm, 78.6 mm, center: [0, -19.5 mm], corner: 2 mm) }
  weight_seat = cut(weight_plan, depth: 8.3 mm)
  // Kieszeń na płytkę z gniazdem USB-C na dole z tyłu
  sketch port_plan on foot.bottom { a = rect(22 mm, 26 mm, center: [0, -75 mm], corner: 2 mm) }
  port_seat = cut(port_plan, depth: 9 mm)
  sketch lid_plan on foot.bottom { a = rect(26 mm, 28.4 mm, center: [0, -74.3 mm], corner: 3 mm) }
  lid_seat = cut(lid_plan, depth: 1.4 mm)
  sketch peg_plan on xy(3.7 mm) { a = circle(d: 5 mm, center: [-7.5 mm, 69 mm])
    b = circle(d: 5 mm, center: [7.5 mm, 69 mm]) }
  pegs = extrude(peg_plan, 6 mm)
  sketch peg_hole_plan on xy(8.7 mm) { a = circle(d: 1.6 mm, center: [-7.5 mm, 69 mm])
    b = circle(d: 1.6 mm, center: [7.5 mm, 69 mm]) }
  peg_holes = cut(peg_hole_plan, depth: 5 mm)
  sketch usb_plan on foot.back { a = slot(from: [-3 mm, 5.3 mm], to: [3 mm, 5.3 mm], width: 3.8 mm) }
  usb = cut(usb_plan, depth: 4 mm)
  feet_seats = hole(foot.bottom, at: [[-39 mm, 41 mm], [39 mm, 41 mm], [-39 mm, -80 mm], [39 mm, -80 mm]], d: 10.4 mm, depth: 1 mm)
'''+lab.logo('xy(13 mm)','Wireless Charging',-36,-46.6,lab.INK)+lab.block('foot.bottom',22,'Wireless Charging',0,34,lab.INK,(0,0,0),(0,0,-1),(1,0,0),(0,-1,0))+seat(pt,25))
w('puck','''part "Ładowarka Qi2 15 W" {
  material "Electronics" (density: 2200 kg/m3)
  color "#e6e2d8"
  bought
  // rough: gabaryt gotowego modułu 58,56 x 7,9 mm z magnesami
'''+fr('f',0)+'''  sketch plan on f { a = circle(d: 58.56 mm, center: [0, 57 mm]) }
  puck = extrude(plan, 7.9 mm, down: true)
  soft = fillet(edges(puck.start, puck.sides), 0.8 mm)
''')
w('port','''part "Płytka z gniazdem USB-C" {
  material "Electronics" (density: 2200 kg/m3)
  color "#2b4fa3"
  mass 2 g
  bought
  // rough: gotowa płytka z gniazdem, cztery przewody do ładowarki: zasilanie, masa, CC1 i CC2
  sketch board_plan on xy(2.7 mm) { a = rect(20 mm, 19 mm, center: [0, 75.5 mm]) - circle(d: 2.2 mm, center: [-7.5 mm, 69 mm]) - circle(d: 2.2 mm, center: [7.5 mm, 69 mm]) }
  board = extrude(board_plan, 1 mm)
  sketch usb_plan on xz(-89.6 mm) { a = slot(from: [-2.87 mm, 5.3 mm], to: [2.87 mm, 5.3 mm], width: 3.2 mm) }
  usb = extrude(usb_plan, 7.5 mm)
  color usb "#d5d9db"
  sketch mouth_plan on xz(-83 mm) { a = slot(from: [-2.87 mm, 5.3 mm], to: [2.87 mm, 5.3 mm], width: 2.6 mm) - rect(6.7 mm, 0.7 mm, center: [0, 5.3 mm]) }
  mouth = cut(mouth_plan, depth: 7 mm)
''')
w('port_lid','''part "Zaślepka gniazda" {
  material "PETG"
  color "#b7a78f"
  made by print(process: "FDM")
  sketch plan on xy { a = rect(25.6 mm, 28 mm, center: [0, 74.3 mm], corner: 2.8 mm) }
  plate = extrude(plan, 1.2 mm)
''')
w('weight','''part "Stalowy ciężarek 80 x 78 x 8" {
  material "1018 steel"
  color "#9aa3a8"
  bought
  sketch plan on xy(0.2 mm) { a = rect(80 mm, 78 mm, center: [0, 19.5 mm], corner: 2 mm) }
  plate = extrude(plan, 8 mm)
''')
def feet(w,ps,d=10,h=2.4):
    w('feet','''part "Gumowe nóżki" {
  material "Silicone" (density: 1100 kg/m3)
  color "#2b3033"
  bought
  sketch plan on xy('''+f'{.9-h:.1f}'+''' mm) { '''+'\n    '.join(f'f{i} = circle(d: {d} mm, center: [{x} mm, {y} mm])' for i,(x,y) in enumerate(ps))+''' }
  feet = extrude(plan, '''+str(h)+''' mm)
''')
feet(w,[(-39,-41),(39,-41),(-39,80),(39,80)])
lab.sticker(katalog('podstawka')+'qr_label.part.txt',22)
asm('stand','Podstawka Qi2',[(p,p) for p in('body','puck','weight','port','port_lid','feet')+tuple(PH)],'body')
w('pad','''part "Wkładka do telefonu bez etui" {
  material "PETG"
  color "#b7a78f"
  made by print(process: "FDM")
  // Nasuwana od przodu na oba haczyki, podnosi goły telefon o grubość dolnej ścianki etui
  sketch cap_plan on xy(-5.2 mm) { a = rect(8.3 mm, 13.6 mm, center: [-29.7 mm, -0.8 mm], corner: 1 mm)
    b = rect(8.3 mm, 13.6 mm, center: [29.7 mm, -0.8 mm], corner: 1 mm) }
  caps = extrude(cap_plan, 5.05 mm)
  sketch slot_plan on xy(-2.75 mm) { a = rect(5.1 mm, 14 mm, center: [-29.7 mm, 1 mm])
    b = rect(5.1 mm, 14 mm, center: [29.7 mm, 1 mm]) }
  slots = cut(slot_plan, depth: 4 mm)
  sketch bridge_plan on xy(-2.9 mm) { a = rect(53 mm, 2 mm, center: [0, 5 mm]) }
  bridge = extrude(bridge_plan, 2.75 mm)
''')
# ---------------- dok
ZO=21.36 # telefon stoi tak nisko, że przednia krawędź dna wgłębienia jest równa z wierzchem skrzynki (z = 24), a tylna leży 5,8 mm niżej
w,fr,pt=mk('dock',20,-22,ZO)
TD,TE=22,26 # głębokość tunelu za telefonem: przy wentylatorze i u wylotu
F0,F1=28,108 # wentylator z tyłu, od portów USB do procesora
GR,FN=TD+7,TD+7+25 # tył pierścienia z kratką i tył wentylatora
PY=lambda ps: ', '.join(f'[{round(y,3)} mm, {round(z,3)} mm]' for y,z in ps)
phone('dock',w)
low=pt(F0-2,-FN-2.5)
NK=TD+3.4 # tył cienkiego komina nad wentylatorem: 3 mm ścianki za tunelem
outer=[pt(-2.8,0),pt(140,0),pt(140,-TE-2.6),pt(F1+3.4,-NK-.2),pt(F1+3.4,-FN-2.5),low,(low[0]+5,23.7),(low[0]+5,21),(pt(-2.8,0)[0],15)]
OC=[0,0,1,8,3,0,0,0,0] # promienie rogów: łagodne przejście komina w gniazdo wentylatora
_y=pt(8,-TD)[0]+3; _v=(_y+22-(TD+3)*math.cos(math.radians(20)))/math.sin(math.radians(20)) # ścianka 3 mm za tunelem
_d=pt(F0-3.4,-FN+.5)
under=[(_y,20),pt(_v,-TD-3),pt(F0-3.4,-TD-3),_d,(low[0]-3,_d[1]-.8),(low[0]-3,20)] # komora pod wentylatorem, otwarta w dół do skrzynki
inner=[pt(150,1),pt(-2.6,1),pt(-2.6,-1.6),(pt(-2.6,-1.6)[0],16),(pt(8,-TD)[0],16),pt(8,-TD),pt(F1-1,-TD),pt(150,-TE-.6)]
_k=pt(-10,13.6); _kz=lambda y: ZO-10*math.cos(math.radians(20))-(y+22+10*math.sin(math.radians(20)))*math.tan(math.radians(20)) # spód półki: 7,2 mm pod dnem wgłębienia
keel=[_k,(-21.8,round(_kz(-21.8),3)),(-21.8,17.5),(_k[0],17.5)]
# Dwie podpórki telefonu (obliczenia: podpora.py). Listwa z przodu stoi na skrzynce, listwa z tyłu trzyma się obu brzegów otworu wentylatora,
# łączą je trzy skośne poprzeczki, a u góry belka od ścianki do ścianki, schowana pod dolną krawędzią radiatora
RX,RT=13.8,3.2 # położenie takie jak dwóch prętów kratki, grubość
RA,RP,RF,RB,RR=(16,42,68),5,5,TD-3,TD+5 # dolne końce poprzeczek, ich wysokość, grubość listwy z przodu, przód i tył listwy z tyłu
rl=lambda a,n: a+12*(n+TD+1)/(TD+.6) # skos 48 stopni do stołu, drukuje się bez podpór
rib=[(4,17.5),(-10,17.5),(-10,15.5),(-24,15.5),(-24,18.6),pt(-2.4,-.4),pt(85,-.4),pt(rl(RA[-1]+RP,-RB),-RB),pt(106,-RB),pt(112,-TD-1),pt(112,-RR),pt(28,-RR),pt(20,-TD-1),(4,24)]
RW=[[(-18.6,10),(-1.2,10),(-1.2,24),pt(rl(RA[0],-RB),-RB),pt(rl(RA[0],-.4-RF),-.4-RF),pt(3,-.4-RF)]]
RW+=[[pt(rl(a+RP,-.4-RF),-.4-RF),pt(rl(b,-.4-RF),-.4-RF),pt(rl(b,-RB),-RB),pt(rl(a+RP,-RB),-RB)] for a,b in zip(RA,RA[1:])]
RC=[pt(79.8,-.6),pt(85,-.6),pt(85,-3),pt(82.2,-3)]
SP,SPH=[(-42,-21.8),(31.2,42)],9.4 # miękkie podkładki we wgłębieniu: zakres x i szerokość, omijają wtyki, głośnik i mikrofon
SCR=[(x,v) for x in(-38.2,38.2) for v in(92,130)] # wkręty radiatora
FS=[(x,v) for x in(-35.75,35.75) for v in((F0+F1)/2-35.75,(F0+F1)/2+35.75)] # śruby wentylatora co 71,5 mm
FC=(F0+F1)/2
GRID='\n    '.join(f'g{i} = rect(1.6 mm, 80 mm, center: [{x} mm, {FC} mm])' for i,x in enumerate((-25.6,0,25.6))) # z podpórkami odstępy do 11,4 mm, palec nie wejdzie
TAPS='\n    '.join(f't{i} = circle(d: 3.4 mm, center: [{x} mm, {v} mm])' for i,(x,v) in enumerate(FS))
_wins=' - '.join('polygon(['+PY(q)+'], corner: 2 mm)' for q in RW[1:])+' - polygon(['+PY(RW[0])+'])'
SUP='\n  '.join(f'sketch support_{k}_plan on yz({x-RT/2:.2f} mm) {{ a = polygon([{PY(rib)}]) - {_wins} }}\n  support_{k} = extrude(support_{k}_plan, {RT} mm)' for k,x in(('right',RX),('left',-RX)))+f'\n  sketch support_bar_plan on yz(-37 mm) {{ a = polygon([{PY(RC)}]) }}\n  support_bar = extrude(support_bar_plan, 74 mm)'
plugf=lambda nm,v: f'  frame {nm} = place(origin: [7.5 mm, {pt(v,7.25)[0]} mm, {pt(v,7.25)[1]} mm], z: [0, {math.sin(math.radians(20)):.6f}, {math.cos(math.radians(20)):.6f}], x: [1, 0, 0])\n'
w('body',"""part "Korpus doku" {
  material "PETG"
  color "#d8cfbd"
  made by print(process: "FDM")
  or made by print(process: "SLS"), material "PA12"
  // Niska skrzynka na elektronikę i stal, telefon stoi tuż nad stołem
  sketch box_plan on xy { outline = rect(124 mm, 132 mm, center: [0, 20 mm], corner: 14 mm) }
  box = extrude(box_plan, 24 mm)
  box_soft = fillet(edges(box.top, box.sides), 3 mm)
  // Oparcie z tunelem powietrza i miejscem na wentylator z tyłu. Nad wentylatorem zostaje tylko cienki komin
  sketch tower_plan on yz(-43.5 mm) { a = polygon(["""+PY(outer)+"""], corner: ["""+', '.join(f'{r} mm' for r in OC)+"""]) }
  tower = extrude(tower_plan, 87 mm)
  // Wgłębienie na telefon. Dno podpiera całą dolną ściankę etui, z przodu jest równe z wierzchem skrzynki, z tyłu 5,8 mm niżej
  frame shelf_top = place(origin: [0 mm, """+str(pt(-2.8,7.25)[0])+""" mm, """+str(pt(-2.8,7.25)[1])+""" mm], z: [0, 0.342020, 0.939693], x: [1, 0, 0])
  sketch clear_plan on yz(43.2 mm) { a = polygon(["""+PY([pt(-2.8,0),pt(-2.8,16),pt(30,16),pt(30,0)])+"""]) }
  clear = cut(clear_plan, depth: 86.4 mm)
  sketch sound_plan on shelf_top { a = rect(14.4 mm, 12.75 mm, center: [22.8 mm, -4.375 mm], corner: 1 mm)
    b = rect(6.5 mm, 12.75 mm, center: [-16.7 mm, -4.375 mm], corner: 1 mm) }
  sound = cut(sound_plan, depth: 2.2 mm)
  // Dwie płytkie kieszenie na miękkie podkładki TPU. Podkładka wystaje 0,2 mm, więc etui dotyka tylko jej
  sketch soft_plan on shelf_top { """+'\n    '.join(f'a{i} = rect({x1-x0+.4:.2f} mm, {SPH+.4} mm, center: [{(x0+x1)/2:.2f} mm, 0], corner: 1.7 mm)' for i,(x0,x1) in enumerate(SP))+""" }
  soft_seat = cut(soft_plan, depth: 0.6 mm)
  // Otwory na kołki wkładki do telefonu bez etui
  sketch pin_plan on shelf_top { a = circle(d: 4.4 mm, center: [-34 mm, 0])
    b = circle(d: 4.4 mm, center: [34 mm, 0]) }
  pins = cut(pin_plan, depth: 4.5 mm)
  // Wnętrze skrzynki, otwarte od spodu, niższe pod półką
  sketch cavity_plan on xy(21 mm) { a = rect(118 mm, 126 mm, center: [0, 20 mm], corner: 11 mm) & rect(130 mm, 120 mm, center: [0, 39 mm]) }
  cavity = cut(cavity_plan, depth: 21 mm)
  sketch cavity_front_plan on xy(16.5 mm) { a = rect(118 mm, 126 mm, center: [0, 20 mm], corner: 11 mm) & rect(130 mm, 40 mm, center: [0, -40 mm]) }
  cavity_front = cut(cavity_front_plan, depth: 16.5 mm)
  // Półka pod wgłębieniem ma 7,2 mm, w niej trzymają wkręty docisku wtyków. Dwa wycięcia z tyłu przepuszczają taśmy nad stal
  sketch keel_plan on yz(-44 mm) { a = polygon(["""+PY(keel)+"""]) }
  keel = extrude(keel_plan, 88 mm)
  sketch tape_plan on yz(11.9 mm) { a = rect(3.9 mm, 7.4 mm, center: [-22.85 mm, 12.7 mm]) }
  tape = cut(tape_plan, depth: 10.3 mm)
  sketch tape_l_plan on yz(-2.4 mm) { a = rect(3.9 mm, 7.4 mm, center: [-22.85 mm, 12.7 mm]) }
  tape_l = cut(tape_l_plan, depth: 9.7 mm)
  // Tunel: w górę przez radiator do wylotu, w dół do skrzynki z elektroniką
  sketch duct_plan on yz(36.5 mm) { a = polygon(["""+PY(inner)+"""]) }
  air_duct = cut(duct_plan, depth: 73 mm)
  // Żebro pod wierzchem skrzynki, pod tylną stopą tunelu: tam naprężenia są największe
  sketch foot_plan on xy(17 mm) { a = rect(100 mm, 8 mm, center: [0, 40.5 mm]) }
  foot_rib = extrude(foot_plan, 4.5 mm)
  // Pod wentylatorem jest pusto: dwie komory otwarte do skrzynki, żebro 3 mm pośrodku
  sketch under_plan on yz(40.5 mm) { a = polygon(["""+PY(under)+"""]) }
  under_right = cut(under_plan, depth: 39 mm)
  sketch under_l_plan on yz(-1.5 mm) { a = polygon(["""+PY(under)+"""]) }
  under_left = cut(under_l_plan, depth: 39 mm)
"""+fr('fan_front',-TD)+fr('fan_open',-TD+4)+fr('fan_seat',-GR)+fr('fan_deep',-TD+2)+f"""  // Gniazdo wentylatora od tyłu, cztery śruby M4 trzymają go razem z osłoną
  sketch fan_plan on fan_seat {{ a = rect(80.8 mm, 80.8 mm, center: [0, {FC} mm], corner: 4 mm) }}
  fan_pocket = cut(fan_plan, depth: 40 mm)
  sketch ring_plan on fan_open {{ a = circle(d: 77 mm, center: [0, {FC} mm]) & rect(73 mm, 80 mm, center: [0, {FC} mm]) }}
  ring = cut(ring_plan, depth: 12 mm)
  // Rzadka kratka od strony telefonu chroni palce, razem z podpórkami zasłania jak najmniej. Otwór jest cięty z zapasem 4 mm, żeby nie została błona
  sketch grid_plan on fan_front {{ {GRID} }}
  grid = extrude(grid_plan, 2 mm, down: true)
  // Dwie podpórki: telefon odłożony krzywo nie wpada do tunelu. Stoją na skrzynce i trzymają się obu brzegów otworu wentylatora,
  // a u góry łączy je belka od ścianki do ścianki. Powietrze przechodzi przez okna i po obu stronach
  {SUP}
  sketch fan_taps_plan on fan_deep {{ {TAPS} }}
  fan_taps = cut(fan_taps_plan, depth: 12 mm)
  // Przewód wentylatora schodzi do skrzynki
  sketch lead_plan on xy(40 mm) {{ a = rect(8 mm, 6 mm, center: [30 mm, {pt(30,-GR-15)[0]:.2f} mm], corner: 1 mm) }}
  lead = cut(lead_plan, depth: 22 mm)
"""+"""  // Gniazdo radiatora za procesorem, 4 wkręty M2
"""+fr('rest',0)+"""  sketch sink_plan on rest { a = rect(81.4 mm, 50.6 mm, center: [0, 111 mm], corner: 1 mm) }
  sink_seat = cut(sink_plan, depth: 2.8 mm)
"""+fr('sink_floor',-2.8)+"""  sketch sink_taps_plan on sink_floor { """+'\n    '.join(f't{i} = circle(d: 1.6 mm, center: [{x} mm, {v} mm])' for i,(x,v) in enumerate(SCR))+""" }
  sink_taps = cut(sink_taps_plan, depth: 6 mm)
  // Dwa wtyki USB-C przechodzą przez półkę: jeden do portów i zasilania, drugi do portu eGPU z tyłu
"""+plugf('plug_frame',0)+plugf('plug_seat',-10)+plugf('plug_deep',-5.8)+"""  sketch plug_plan on plug_frame { a = rect(13 mm, 8.2 mm, corner: 2 mm)
    b = rect(13 mm, 8.2 mm, center: [-15 mm, 0], corner: 2 mm) }
  plug_hole = cut(plug_plan, depth: 30 mm)
  sketch plug_seat_plan on plug_seat { a = rect(55 mm, 15 mm, center: [-7 mm, 0]) }
  plug_seat_cut = cut(plug_seat_plan, depth: 7 mm)
  sketch plug_taps_plan on plug_deep { a = circle(d: 2.1 mm, center: [16 mm, -4.4 mm])
    b = circle(d: 2.1 mm, center: [16 mm, 4.4 mm])
    c = circle(d: 2.1 mm, center: [-30.5 mm, -4.4 mm])
    d = circle(d: 2.1 mm, center: [-30.5 mm, 4.4 mm]) }
  plug_taps = cut(plug_taps_plan, depth: 6 mm)
  // Otwory złączy z tyłu. Gniazda kończą się równo ze ścianką, więc wtyczka wchodzi do końca
  sketch io_plan on box.back { egpu = rect(9.8 mm, 4 mm, center: [44 mm, 8.2 mm], corner: 1.9 mm)
    power = rect(9.8 mm, 4 mm, center: [30 mm, 8.2 mm], corner: 1.9 mm)
    hdmi = """+gniazda.hdmi_shape(12,9.37,.95)+"""
    usb_c = rect(9.8 mm, 4 mm, center: [-6 mm, 8.2 mm], corner: 1.9 mm)
    usb_a = rect(14 mm, 6.6 mm, center: [-22 mm, 9.45 mm], corner: 0.8 mm)
    lan = rect(16.8 mm, 14.3 mm, center: [-40 mm, 13.35 mm], corner: 0.8 mm) }
  io = cut(io_plan, depth: 4 mm)
  // Z prawego boku drugi port USB-C i Jack 3,5 mm, pod ręką
  sketch side_plan on yz(63 mm) { usb_c = rect(9.8 mm, 4 mm, center: [40.4 mm, 8.2 mm], corner: 1.9 mm)
    jack = circle(d: 6.4 mm, center: [52 mm, 9.1 mm]) }
  side_io = cut(side_plan, depth: 5 mm)
  // Korpus i dno dzielą się na wysokości 9 mm, w połowie gniazd. Dzięki temu wszystkie gniazda są na jednej płytce, a dok da się złożyć prosto z góry
  sketch split_back_plan on xy(9 mm) { a = rect(104 mm, 12 mm, center: [0, 82 mm]) }
  split_back = cut(split_back_plan, depth: 12 mm)
  sketch split_side_plan on xy(9 mm) { a = rect(6 mm, 26 mm, center: [61 mm, 45 mm]) }
  split_side = cut(split_side_plan, depth: 12 mm)
  // Podpisy złączy na tylnej ściance, nad gniazdami. USB4 / eGPU to drugi port telefonu: zwykłe USB-C, USB4, monitor albo skrzynka eGPU. Gniazdo LAN jest za wysokie na podpis i widać, czym jest
  sketch names_plan on box.back { a = text("eGPU", height: 2.6 mm, font: bold, at: [44 mm, 14.1 mm], align: center)
    a2 = text("USB4", height: 2.6 mm, font: bold, at: [44 mm, 17.4 mm], align: center)
    b = text("DC IN", height: 2.6 mm, font: bold, at: [30 mm, 14.1 mm], align: center)
    c = text("HDMI", height: 2.6 mm, font: bold, at: [12 mm, 14.1 mm], align: center)
    d = text("USB-C", height: 2.6 mm, font: bold, at: [-6 mm, 14.1 mm], align: center)
    e = text("USB-A", height: 2.6 mm, font: bold, at: [-22 mm, 14.1 mm], align: center) }
  names = cut(names_plan, depth: 0.4 mm)
  color names.floor "#5b5346"
  // Szczeliny po bokach i z tyłu: powietrze z tunelu przechodzi nad płytką portów i tędy wychodzi
  sketch slit_plan on yz(70 mm) { """+'\n    '.join(f's{i} = slot(from: [{34+i*6} mm, 14.4 mm], to: [{34+i*6} mm, 18 mm], width: 2.6 mm)' for i in range(7))+""" }
  slits = cut(slit_plan, depth: 140 mm)
  // Słupki dna z otworami na śruby M3
  sketch boss_plan on xy(3 mm) { a = circle(d: 8 mm, center: [-36 mm, -38 mm])
    b = circle(d: 8 mm, center: [36 mm, -38 mm])
    c = circle(d: 8 mm, center: [-53 mm, 62 mm])
    d = circle(d: 8 mm, center: [53 mm, 62 mm]) }
  bosses = extrude(boss_plan, 19 mm)
  sketch tap_plan on xy(15 mm) { a = circle(d: 2.6 mm, center: [-36 mm, -38 mm])
    b = circle(d: 2.6 mm, center: [36 mm, -38 mm])
    c = circle(d: 2.6 mm, center: [-53 mm, 62 mm])
    d = circle(d: 2.6 mm, center: [53 mm, 62 mm]) }
  taps = cut(tap_plan, depth: 13 mm)
"""+lab.logo('xz(46 mm)','Dock',-46,5,lab.INK)+seat(pt,20))
PINS=[(-43,44),(-43,70),(42.5,37),(42.5,52.4),(24,64),(-8,36)]   # jedna płytka portów: cztery wkręty M2,5 i dwa kołki ustalające
# Śruby doku. Ramka stoi w środku łba, na jego wierzchu, oś z wychodzi z łba na zewnątrz, trzpień idzie w przeciwną stronę
LIDS=[(-36,-38),(36,-38),(-53,62),(53,62)]
S20,C20=math.sin(math.radians(20)),math.cos(math.radians(20))
sfr=lambda n,x,y,z,a: f'  frame {n} = place(origin: [{x:.4f} mm, {y:.4f} mm, {z:.4f} mm], z: [0, {a[0]:.6f}, {a[1]:.6f}], x: [1, 0, 0])\n'
SF={'lid':''.join(sfr(f'm3_{i+1}',x,y,0,(0,-1)) for i,(x,y) in enumerate(LIDS))+''.join(sfr(f'pcb_{i+1}',x,y,6.6,(0,1)) for i,(x,y) in enumerate(PINS[:4])),
    'guard':''.join(sfr(f'm4_{i+1}',x,*pt(v,-FN-2.4),(C20,-S20)) for i,(x,v) in enumerate(FS)),
    'sink':''.join(sfr(f'm2_{i+1}',x,*pt(v,-.3),(-C20,S20)) for i,(x,v) in enumerate(SCR)),
    'plug_clip':''.join(sfr(f'm25_{i+1}',7.5+a,pt(-16.15,7.25)[0]+b*C20,pt(-16.15,7.25)[1]-b*S20,(-S20,-C20)) for i,(a,b) in enumerate([(16,-4.4),(16,4.4),(-30.5,-4.4),(-30.5,4.4)]))}
def screw(n,t,d,L,core,t0,dh,hex,csk,note): # core: średnica rdzenia w gwincie, t0: od jakiej głębokości zaczyna się gwint w plastiku
    k=(dh-d)/2; h=round(k+.15,3) if csk else dh*.32; o=0 if csk else h
    w(n,f'''part "{t}" {{
  material "304 stainless"
  color "#a9b0b4"
  bought
  // {note} Gwint pominięty, w części wkręconej w plastik narysowany jest sam rdzeń
  sketch head_plan on xy({g3(o)} mm) {{ a = circle(d: {dh} mm) }}
  head = extrude(head_plan, {g3(h)} mm, down: true)
'''+(f'  cone = chamfer(edges(head.end, head.sides), {g3(k)} mm)\n' if csk else f'  soft = fillet(edges(head.start, head.sides), {g3(h*.6)} mm)\n')+f'''  sketch shank_plan on xy({g3(-(h-.05) if csk else .05)} mm) {{ a = circle(d: {d} mm) }}
  shank = extrude(shank_plan, {g3(t0-(h-.05) if csk else t0+.05)} mm, down: true)
  sketch core_plan on xy({g3(-t0+.05)} mm) {{ a = circle(d: {core} mm) }}
  core = extrude(core_plan, {g3(L-t0+.05)} mm, down: true)
  sketch key_plan on xy({g3(o+1)} mm) {{ a = polygon([{', '.join(f'[{hex/1.7320508*math.cos(math.radians(60*i)):.3f} mm, {hex/1.7320508*math.sin(math.radians(60*i)):.3f} mm]' for i in range(6))}]) }}
  key = cut(key_plan, depth: {g3(1+min(h*.75,hex*.6))} mm)
  color key.floor "#2b3033"
  color key.walls "#4a5257"
''')
g3=lambda v: f'{round(v,3):g}'
w('lid',"""part "Dno doku" {
  material "PETG"
  color "#b7a78f"
  made by print(process: "FDM")
  // Trzyma płytkę portów i stal, przykręcane czterema śrubami M3
  sketch plan on xy { outline = rect(117.4 mm, 125.4 mm, center: [0, 20 mm], corner: 10.7 mm) }
  plate = extrude(plan, 3 mm)
  // Dolne połowy otworów na gniazda: z tyłu i z prawego boku dno jest częścią ścianki, do wysokości 9 mm
  sketch back_plan on xy { a = rect(124 mm, 132 mm, center: [0, 20 mm], corner: 14 mm) & rect(103.7 mm, 12 mm, center: [0, 82 mm]) }
  back_strip = extrude(back_plan, 3 mm)
  sketch back_up_plan on xy(2 mm) { a = (rect(124 mm, 132 mm, center: [0, 20 mm], corner: 14 mm) & rect(103.7 mm, 12 mm, center: [0, 82 mm])) - rect(118 mm, 126 mm, center: [0, 20 mm], corner: 11 mm) }
  back_wall = extrude(back_up_plan, 6.85 mm)
  sketch side_plan on xy { a = rect(4 mm, 25.7 mm, center: [60 mm, 45 mm]) }
  side_strip = extrude(side_plan, 3 mm)
  sketch side_up_plan on xy(2 mm) { a = rect(3 mm, 25.7 mm, center: [60.5 mm, 45 mm]) }
  side_wall = extrude(side_up_plan, 6.85 mm)
  color back_strip "#d8cfbd"
  color back_wall "#d8cfbd"
  color side_strip "#d8cfbd"
  color side_wall "#d8cfbd"
  sketch io_plan on xz(-81.5 mm) { egpu = rect(9.8 mm, 4 mm, center: [-44 mm, 8.2 mm], corner: 1.9 mm)
    power = rect(9.8 mm, 4 mm, center: [-30 mm, 8.2 mm], corner: 1.9 mm)
    hdmi = """+gniazda.hdmi_shape(-12,9.37,.95)+"""
    usb_c = rect(9.8 mm, 4 mm, center: [6 mm, 8.2 mm], corner: 1.9 mm)
    usb_a = rect(14 mm, 6.6 mm, center: [22 mm, 9.45 mm], corner: 0.8 mm)
    lan = rect(16.8 mm, 14.3 mm, center: [40 mm, 13.35 mm], corner: 0.8 mm) }
  io = cut(io_plan, depth: 5.5 mm)
  sketch side_io_plan on yz(63 mm) { usb_c = rect(9.8 mm, 4 mm, center: [40.4 mm, 8.2 mm], corner: 1.9 mm)
    jack = circle(d: 6.4 mm, center: [52 mm, 9.1 mm]) }
  side_io = cut(side_io_plan, depth: 5 mm)
  // Krawędź płytki wchodzi 0,4 mm w ściankę, żeby nóżki gniazd trzymały się laminatu. Ścianka ma tam 2,2 mm
  sketch edge_plan on xy(9 mm) { a = rect(99.4 mm, 1.8 mm, center: [0, 82.9 mm])
    b = rect(1.7 mm, 30 mm, center: [58.85 mm, 45 mm]) }
  board_edge = cut(edge_plan, depth: 4.1 mm)
  // Listwy ustalają stalowy płaskownik
  sketch rail_plan on plate.top { a = rect(100 mm, 2 mm, center: [0, -22.4 mm])
    b = rect(100 mm, 2 mm, center: [0, 30.4 mm]) }
  rails = extrude(rail_plan, 3 mm)
  // Słupki podpierają płytkę portów. Trzymają ją cztery wkręty M2,5 x 5, a dwa kołki ustalają położenie
  sketch post_plan on plate.top { """+'\n    '.join(f'p{i} = circle(d: 6 mm, center: [{x} mm, {y} mm])' for i,(x,y) in enumerate(PINS))+""" }
  posts = extrude(post_plan, 2 mm)
  sketch pin_plan on xy(4.9 mm) { """+'\n    '.join(f'p{i} = circle(d: 2.4 mm, center: [{x} mm, {y} mm])' for i,(x,y) in enumerate(PINS[4:]))+""" }
  pins = extrude(pin_plan, 1.5 mm)
  sketch pilot_plan on xy(6 mm) { """+'\n    '.join(f'p{i} = circle(d: 2.1 mm, center: [{x} mm, {y} mm])' for i,(x,y) in enumerate(PINS[:4]))+""" }
  pilots = cut(pilot_plan, depth: 5 mm)
  screws = hole(plate.bottom, at: [[-36 mm, 38 mm], [36 mm, 38 mm], [-53 mm, -62 mm], [53 mm, -62 mm]], d: 3.4 mm, depth: 3 mm, countersink_d: 6 mm)
  feet_seats = hole(plate.bottom, at: [[-51 mm, 35 mm], [51 mm, 35 mm], [-51 mm, -75 mm], [51 mm, -75 mm]], d: 10.4 mm, depth: 1 mm)
"""+lab.block('plate.bottom',26,'Dock',0,-20,lab.INK,(0,0,0),(0,0,-1),(1,0,0),(0,-1,0))+SF['lid'])
def bx(w,n,t,mat,col,note,bs,mass=None):
    s=f'part "{t}" {{\n  material {mat}\n  color "{col}"\n'+(f'  mass {mass} g\n' if mass else '')+f'  bought\n  // rough: {note}\n'
    for nm,x0,x1,y0,y1,z0,z1,cc in bs:
        s+=f'  sketch {nm}_plan on xy({z0} mm) {{ a = rect({x1-x0:.2f} mm, {y1-y0:.2f} mm, center: [{(x0+x1)/2:.2f} mm, {(y0+y1)/2:.2f} mm]) }}\n  {nm} = extrude({nm}_plan, {z1-z0:.2f} mm)\n'+(f'  color {nm} "{cc}"\n' if cc else '')
    w(n,s)
EL='"Electronics" (density: 2200 kg/m3)'
# Gniazda na płytkach. Z tyłu kończą się równo ze ścianką (y = 85,8), z boku na x = 61,8
Yb,Xs=F('+Y',85.8),F('+X',61.8)
def pcb(n,t,col,note,mass,outline,pins,ports,chips):
    s=f'part "{t}" {{\n  material {EL}\n  color "{col}"\n  mass {mass} g\n  bought\n  // rough: {note}\n  sketch board_plan on xy(5 mm) {{ a = {outline}'+''.join(f' - circle(d: 2.8 mm, center: [{x} mm, {y} mm])' for x,y in pins)+' }\n  board = extrude(board_plan, 1.6 mm)\n'
    for nm,x0,x1,y0,y1,h,c in chips: s+=f'  sketch {nm}_plan on xy(6.6 mm) {{ a = rect({x1-x0:.2f} mm, {y1-y0:.2f} mm, center: [{(x0+x1)/2:.2f} mm, {(y0+y1)/2:.2f} mm]) }}\n  {nm} = extrude({nm}_plan, {h} mm)\n  color {nm} "{c}"\n'
    w(n,s+ports)
sys.path[:0]=[__file__.rsplit('/',1)[0]+'/../../plytka-doku/zrodlo']; import parts as PB # ta sama lista części co schemat i płytka w KiCad
def _chips():
    o=[]
    for c in PB.P:
        if c['fp'] and c['ref'] not in('J11','J12') or c['z']<.3: continue
        r=c['ref']; col='#4b5257' if r[0]=='L' else '#b9a06b' if r[0] in 'CY' else '#efe8d6' if r in('J11','J12') else GOLD if r in('J1','J2') else BLK
        h=1.8 if r in('J1','J2') else c['z']
        o.append((r.lower(),c['x']-c['w']/2,c['x']+c['w']/2,c['y']-c['h']/2,c['y']+c['h']/2,h,col))
    return o
pcb('ports_board','Płytka portów (jedna na wszystkie gniazda)','#2b4fa3','płytka na zamówienie, rozmieszczenie i połączenia w plikach KiCad (plytka-doku). Hub USB 10 Gb/s, obraz na HDMI, LAN, dźwięk, zasilanie 5 V i ładowanie telefonu do 45 W, sterownik wentylatora. Osobno port USB4 / eGPU, czyli drugi port telefonu przez układ odnawiający. 5 V do 3 A daje dok przez klucz, który nie wpuszcza prądu z powrotem. Gabaryty układów z kart producentów, drobnica uproszczona, bez ścieżek. Gniazda w skali 1:1',60,
 'polygon(['+', '.join(f'[{x} mm, {y} mm]' for x,y in PB.OUT)+'])',PINS,
 Yb.usb_c('egpu',-44,8.2)+Yb.usb_c('power',-30,8.2)+Yb.hdmi('hdmi',-12,9.37,10.5)+Yb.usb_c('usbc',6,8.2)+Yb.usb_a('usba',22,9.45)+Yb.lan('lan',40,13.35)+Xs.usb_c('side_usbc',40.4,8.2)+Xs.jack('jack',52,9.1),_chips())
assert [q[:2] for q in PB.HOLES]==PINS
w('weight',"""part "Stalowy płaskownik 50 x 12 x 110" {
  material "1018 steel"
  color "#9aa3a8"
  bought
  // Zwykły płaskownik 50 x 12 mm ucięty na 110 mm
  sketch plan on xy(3.1 mm) { a = rect(110 mm, 50 mm, center: [0, 4 mm], corner: 1 mm) }
  plate = extrude(plan, 12 mm)
""")
w('sink','''part "Radiator za procesorem" {
  material "6063-T5 aluminum"
  color "#c3c9cc"
  made by mill
  // Płytka 2,5 mm i 11 rzadkich żeberek 1 x 14 mm wzdłuż przepływu
'''+fr('back',-2.8)+'''  sketch base_plan on back { a = rect(80.8 mm, 50 mm, center: [0, 111 mm], corner: 0.8 mm) }
  base = extrude(base_plan, 2.5 mm)
  sketch fins_plan on back { '''+'\n    '.join(f'f{i} = rect(1 mm, 50 mm, center: [{(i-5)*6.8:.1f} mm, 111 mm])' for i in range(11))+''' }
  fins = extrude(fins_plan, 14 mm, down: true)
'''+fr('face',-.3)+'''  sketch screws_plan on face { '''+'\n    '.join(f's{i} = circle(d: 2.2 mm, center: [{x} mm, {v} mm])' for i,(x,v) in enumerate(SCR))+''' }
  screws = cut(screws_plan, depth: 2.5 mm)
  heads = chamfer(edges(screws.walls, base.end), 0.85 mm)
  // Skos od strony wentylatora, powietrze nie uderza w krawędź płytki
  sketch nose_plan on yz(36 mm) { a = polygon(['''+PY([pt(85.9,-2.9),pt(85.9,-.9),pt(89.2,-2.9)])+''']) }
  nose = cut(nose_plan, depth: 72 mm)
'''+SF['sink'])
w('sink_pad','''part "Miękka podkładka termiczna 0,5 mm" {
  material "Silicone rubber" (density: 2200 kg/m3)
  color "#8fa7b8"
  bought
  // rough: 71 x 48 mm, narysowana po ściśnięciu do 0,3 mm
'''+fr('front',-.3)+'''  sketch plan on front { a = rect(71 mm, 48 mm, center: [0, 111 mm], corner: 1 mm) }
  pad = extrude(plan, 0.3 mm)
''')
w('fan','part "Wentylator Noctua NF-A8 5V PWM" {\n  material "PBT GF30" (density: 700 kg/m3)\n  color "#b08d6a"\n  mass 90 g\n  bought\n  // rough: Noctua NF-A8 5V PWM, 80 x 80 x 25 mm (wybór MSIG). Gabaryt i kolory, bez szczegółów, śruby co 71,5 mm, dmucha na plecki telefonu\n'+fr('f',-FN)+f'  sketch plan on f {{ a = rect(80 mm, 80 mm, center: [0, {FC} mm], corner: 4 mm) - circle(d: 77 mm, center: [0, {FC} mm])'+''.join(f' - circle(d: 4.4 mm, center: [{x} mm, {v} mm])' for x,v in FS)+' }\n  frame_body = extrude(plan, 25 mm)\n'+fr('r',-FN+2)+f'  sketch rotor_plan on r {{ a = spin(rect(16 mm, 25 mm, center: [0, {FC+25.5} mm], corner: 6 mm), count: 7, about: [0, {FC} mm]) + circle(d: 30 mm, center: [0, {FC} mm]) }}\n  rotor = extrude(rotor_plan, 20 mm)\n  color rotor "#6b4a35"\n')
w('guard','part "Osłona wentylatora z tyłu" {\n  material "PETG"\n  color "#b7a78f"\n  made by print(process: "FDM")\n  // Rzadka kratka od strony wlotu, cztery śruby M4 x 35 przechodzą przez nią i przez wentylator\n'+fr('f',-FN-2.4)+f'  sketch plan on f {{ a = rect(80.4 mm, 80.4 mm, center: [0, {FC} mm], corner: 4 mm) - circle(d: 76 mm, center: [0, {FC} mm])\n    b = circle(d: 78 mm, center: [0, {FC} mm]) & (spin(rect(1.8 mm, 80 mm, center: [0, {FC} mm]), count: 6, about: [0, {FC} mm]) + '+' + '.join(f'(circle(d: {2*q+1.6:.1f} mm, center: [0, {FC} mm]) - circle(d: {2*q-1.6:.1f} mm, center: [0, {FC} mm]))' for q in (10,19.6,29.2))+') }\n  plate = extrude(plan, 2.4 mm)\n'+fr('g',-FN)+f'  sketch holes_plan on g {{ '+'\n    '.join(f'h{i} = circle(d: 4.4 mm, center: [{x} mm, {v} mm])' for i,(x,v) in enumerate(FS))+' }\n  holes = cut(holes_plan, depth: 4 mm)\n  // Stożkowe gniazda, łby śrub M4 chowają się równo z osłoną\n  heads = chamfer(edges(holes.walls, plate.start), 1.9 mm)\n'+SF['guard'])
w('pad','''part "Wkładka do telefonu bez etui" {
  material "PETG"
  color "#b7a78f"
  made by print(process: "FDM")
  // Leży na półce, zastępuje dolną ściankę i plecki etui, więc wtyk trafia tak samo
  sketch plan on xy(-2.75 mm) { a = rect(76 mm, 14 mm, center: [0, 0.05 mm], corner: 1.5 mm) - rect(13.4 mm, 8.2 mm, center: [7.5 mm, 0.5 mm], corner: 2 mm) - rect(13.4 mm, 8.2 mm, center: [-7.5 mm, 0.5 mm], corner: 2 mm) - rect(13.8 mm, 3.6 mm, center: [22.3 mm, 0], corner: 1.5 mm) - rect(6 mm, 3 mm, center: [-15.5 mm, 0]) }
  plate = extrude(plan, 2.6 mm)
  sketch lip_plan on xy(-2.75 mm) { a = rect(76 mm, 0.8 mm, center: [0, 6.7 mm]) }
  lip = extrude(lip_plan, 10 mm)
  sketch pin_plan on xy(-6.5 mm) { a = circle(d: 3.8 mm, center: [-34 mm, 0])
    b = circle(d: 3.8 mm, center: [34 mm, 0]) }
  pins = extrude(pin_plan, 4 mm)
''')
w('soft_pad','''part "Miękkie podkładki we wgłębieniu" {
  material "TPU 95A"
  color "#2b3033"
  made by print(process: "FDM")
  // 0,8 mm TPU, cztery warstwy po 0,2 mm, wklejone w kieszenie 0,6 mm. Wycięcia przepuszczają kołki wkładki do telefonu bez etui
'''+f'  frame seat = place(origin: [0 mm, {pt(-3.4,7.25)[0]:.4f} mm, {pt(-3.4,7.25)[1]:.4f} mm], z: [0, 0.342020, 0.939693], x: [1, 0, 0])\n'+'''  sketch plan on seat { '''+'\n    '.join(f'a{i} = rect({x1-x0:.2f} mm, {SPH} mm, center: [{(x0+x1)/2:.2f} mm, 0], corner: 1.5 mm)'+(' - circle(d: 5 mm, center: [-34 mm, 0])' if x0<0 else ' - rect(5 mm, 5 mm, center: [34 mm, 0], corner: 1 mm) - rect(3 mm, 5 mm, center: [32 mm, 0])') for i,(x0,x1) in enumerate(SP))+''' }
  pads = extrude(plan, 0.8 mm)
''')
w('plug',"""part "Dwa wtyki USB-C na jednej płytce" {
  material """+EL+"""
  color "#2b3033"
  bought
  // rough: dwa wtyki co 15 mm na płytce 54 x 14 mm, luz około 0,5 mm w każdą stronę. Prawy idzie do portów, lewy do eGPU
"""+plugf('f',-10)+"""  sketch grip_plan on f { a = rect(12 mm, 6.4 mm, corner: 2 mm)
    b = rect(12 mm, 6.4 mm, center: [-15 mm, 0], corner: 2 mm) }
  grip = extrude(grip_plan, 9.7 mm)
"""+plugf('f2',-.3)+"""  sketch shell_plan on f2 { a = slot(from: [-2.89 mm, 0 mm], to: [2.89 mm, 0 mm], width: 2.56 mm)
    b = slot(from: [-17.89 mm, 0 mm], to: [-12.11 mm, 0 mm], width: 2.56 mm) }
  shell = extrude(shell_plan, 6.6 mm)
  color shell "#d5d9db"
  sketch board_plan on f { a = rect(54 mm, 14 mm, center: [-7 mm, 0]) - circle(d: 3.2 mm, center: [16 mm, -4.4 mm]) - circle(d: 3.2 mm, center: [16 mm, 4.4 mm]) - circle(d: 3.2 mm, center: [-30.5 mm, -4.4 mm]) - circle(d: 3.2 mm, center: [-30.5 mm, 4.4 mm]) }
  board = extrude(board_plan, 1.6 mm, down: true)
  color board "#2b4fa3"
""")
up=[(-25.9,10.3),(-22.4,10.3),(-22.4,15.6),(-20,15.6),(-20,16.2),(-23,16.2),(-23,10.9),(-25.9,10.9)] # od płytki wtyków w górę nad stal
w('ribbon',"""part "Taśma od wtyku do huba" {
  material """+EL+"""
  color "#e8cf7a"
  mass 3 g
  bought
  // rough: krótka taśma koncentryczna, idzie za półką w górę i nad stalą
  sketch up_plan on yz(2 mm) { a = polygon(["""+PY(up)+"""]) }
  up = extrude(up_plan, 9.5 mm)
  sketch top_plan on xy(15.6 mm) { a = rect(9.5 mm, 52.5 mm, center: [6.75 mm, 5.75 mm]) }
  top = extrude(top_plan, 0.6 mm)
  sketch down_plan on xy(8.5 mm) { a = rect(9.5 mm, 0.6 mm, center: [6.75 mm, 32 mm]) }
  down = extrude(down_plan, 7.4 mm)
  sketch end_plan on xy(8.5 mm) { a = rect(9.5 mm, 4 mm, center: [6.75 mm, 33.8 mm]) }
  end = extrude(end_plan, 0.6 mm)
""")
w('egpu_ribbon',"""part "Taśma od wtyku do portu eGPU" {
  material """+EL+"""
  color "#d59a5a"
  mass 3 g
  bought
  // rough: taśma mikrokoncentryczna ok. 11 cm, idzie nad stalą i lewą stroną do wzmacniacza przy porcie eGPU
  sketch up_plan on yz(-11.7 mm) { a = polygon(["""+PY(up)+"""]) }
  up = extrude(up_plan, 8.9 mm)
  sketch top_plan on xy(15.6 mm) { a = polygon([[-2.8 mm, -20.5 mm], [-2.8 mm, -7.5 mm], [-38.5 mm, -7.5 mm], [-38.5 mm, 32.6 mm], [-47.5 mm, 32.6 mm], [-47.5 mm, -16.5 mm], [-11.7 mm, -16.5 mm], [-11.7 mm, -20.5 mm]]) }
  top = extrude(top_plan, 0.6 mm)
  sketch down_plan on xy(8.5 mm) { a = rect(9 mm, 0.6 mm, center: [-43 mm, 32.3 mm]) }
  down = extrude(down_plan, 7.4 mm)
  sketch end_plan on xy(8.5 mm) { a = rect(9 mm, 5 mm, center: [-43 mm, 34.5 mm]) }
  end = extrude(end_plan, 0.6 mm)
""")
w('plug_clip',"""part "Docisk wtyków USB-C" {
  material "PETG"
  color "#b7a78f"
  made by print(process: "FDM")
  // Od środka, cztery wkręty M2,5 x 10 po obu stronach wtyków. Przejmuje nacisk przy wkładaniu telefonu
"""+plugf('f',-11.65)+"""  sketch plan on f { a = rect(54 mm, 14 mm, center: [-7 mm, 0], corner: 1 mm) - circle(d: 2.8 mm, center: [16 mm, -4.4 mm]) - circle(d: 2.8 mm, center: [16 mm, 4.4 mm]) - circle(d: 2.8 mm, center: [-30.5 mm, -4.4 mm]) - circle(d: 2.8 mm, center: [-30.5 mm, 4.4 mm]) }
  bar = extrude(plan, 4.5 mm, down: true)
"""+SF['plug_clip'])
feet(w,[(-51,-35),(51,-35),(-51,75),(51,75)],10,3.4)
screw('screw_m3','Śruba M3 x 12, łeb stożkowy',3,12,2.5,3,5.5,2,True,'Łączy dno z korpusem, 9 mm w słupku, klucz 2 mm.')
screw('screw_m4','Śruba M4 x 35, łeb stożkowy',4,35,3.3,27.3,7.6,2.5,True,'Trzyma osłonę i wentylator w korpusie, 7 mm w plastiku, klucz 2,5 mm.')
screw('screw_m2','Wkręt M2 x 6, łeb stożkowy',2,6,1.5,2.5,3.5,1.3,True,'Trzyma radiator w korpusie, 3,5 mm w plastiku.')
screw('screw_m25','Wkręt M2,5 x 10, łeb kulisty',2.5,10,2,6.15,4.7,1.5,False,'Trzyma docisk i płytkę wtyków w korpusie, klucz 1,5 mm.')
screw('screw_pcb','Wkręt M2,5 x 5, łeb kulisty',2.5,5,2,1.6,4.7,1.5,False,'Trzyma płytkę portów na dnie, klucz 1,5 mm.')
SCREWS=[(f'{f}_{i}',p,o) for f,p,o in(('m3','screw_m3','lid'),('pcb','screw_pcb','lid'),('m4','screw_m4','guard'),('m2','screw_m2','sink'),('m25','screw_m25','plug_clip')) for i in(1,2,3,4)]
asm('dock','Dok do monitora',[(p,p) for p in('body','soft_pad','lid','sink','sink_pad','ports_board','weight','fan','guard','plug','ribbon','egpu_ribbon','plug_clip','feet')+tuple(PH)],'lid')
_p=katalog('dok')+'main.asm.txt'; _s=open(_p).read()
_s=_s.replace('  check no_collisions','  // Śruby: 4 w dnie, 4 w płytce portów, 4 w wentylatorze, 4 w radiatorze, 4 w docisku wtyków\n'+''.join(f'  use s_{f} = part("{p}.part")\n  joint j_s_{f} = fixed({o}.{f}, s_{f}.home, same_way: true)\n' for f,p,o in SCREWS)+'  check no_collisions',1); open(_p,'w').write(_s)
lab.sticker(katalog('dok')+'qr_label.part.txt',26)

