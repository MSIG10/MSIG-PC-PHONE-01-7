# Pliki trafiają do model-3d/<nazwa>/ w tym repozytorium.
import os,sys
TU=os.path.dirname(os.path.abspath(__file__));MODEL=os.path.dirname(TU);REPO=os.path.dirname(MODEL)
def katalog(n):
    p=os.path.join(MODEL,n);os.makedirs(p,exist_ok=True);return p+os.sep
KAT={'stand':'podstawka','dock':'dok'}
import math,sys
import lab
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
q=[pt(1,-13.4),pt(84,-13.4),(round(pt(84,-13.4)[0]+3,3),round(pt(84,-13.4)[1]-10,3)),(60,15),(64,9),(0,9)]
PL=lambda ps: ', '.join(f'[{y} mm, {z} mm]' for y,z in ps)
valley=[(-60,5),(-32,5),pt(-3.2,-.5),pt(8,-.5),(-60,17)]
hook=[pt(-2.8,13),pt(-2.8,-1.6),(-24,2),(round(pt(-2.8,13)[0]+1,3),2)]
w('body','''part "Korpus podstawki" {
  material "PETG"
  color "#d8cfbd"
  made by print(process: "FDM")
  or made by print(process: "SLS"), material "PA12"
  // Szeroka, niska stopa z miejscem na stalowy ciężarek od spodu
  sketch foot_plan on xy { outline = rect(100 mm, 138 mm, center: [0, 21 mm], corner: 18 mm) }
  foot = extrude(foot_plan, 13 mm)
  foot_soft = fillet(edges(foot.top, foot.sides), 3 mm)
  // Telefon schodzi w obniżenie z przodu, dolna krawędź jest 10 mm nad spodem stopy
  sketch valley_plan on yz(60 mm) { a = polygon(['''+PL(valley)+''']) }
  valley = cut(valley_plan, depth: 120 mm)
  // Oparcie pochylone o 25 stopni
'''+fr('rest',-1.4)+'''  sketch rest_plan on rest { outline = rect(68 mm, 94.5 mm, center: [0, 42.75 mm], corner: 20 mm) + rect(68 mm, 40 mm, center: [0, 15.5 mm]) }
  rest_plate = extrude(rest_plan, 12 mm, down: true)
  // Żebro usztywnia oparcie od tyłu
  sketch rib_plan on yz(-14 mm) { a = polygon(['''+PL(q)+''']) }
  rib = extrude(rib_plan, 28 mm)
  // Dwa haczyki podpierają dolną ściankę etui poza portami i głośnikiem, telefon bez etui stoi na wkładce 2,6 mm
'''+''.join(f'''  sketch hook{k}_plan on yz({x-2.3:.1f} mm) {{ a = polygon([{PL(hook)}]) }}
  hook{k} = extrude(hook{k}_plan, 4.6 mm)
''' for k,x in enumerate((-29.7,29.7)))+'''  // Gniazdo ładowarki Qi2, środek 57 mm nad dolną krawędzią telefonu
  sketch puck_plan on rest { a = circle(d: 59.2 mm, center: [0, 57 mm]) }
  puck_seat = cut(puck_plan, depth: 6.5 mm)
  // Otwór oddaje ciepło i pozwala wypchnąć ładowarkę
  sketch vent_plan on rest { a = circle(d: 20 mm, center: [0, 57 mm]) }
  vent = cut(vent_plan, depth: 60 mm)
  // Kanał na przewód w żebrze, od ładowarki do gniazda z tyłu
  sketch cable_plan on yz(3 mm) { a = polygon([[-4.5 mm, 48 mm], [-4.5 mm, 42 mm], [48 mm, 9.9 mm], [61.8 mm, 9.9 mm], [61.8 mm, 4 mm], [70 mm, 4 mm], [70 mm, 9 mm], [61 mm, 11.5 mm], [52 mm, 14.5 mm], [14 mm, 40.7 mm], [14 mm, 45 mm], [3.5 mm, 49.5 mm]]) }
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
  feet_seats = hole(foot.bottom, at: [[-39 mm, 37 mm], [39 mm, 37 mm], [-39 mm, -80 mm], [39 mm, -80 mm]], d: 10.4 mm, depth: 1 mm)
'''+lab.front('xy(5 mm)','Wireless Charging',3.8,0,-44.3,lab.INK)+lab.block('foot.bottom',22,'Wireless Charging',0,34,lab.INK,(0,0,0),(0,0,-1),(1,0,0),(0,-1,0))+seat(pt,25))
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
feet(w,[(-39,-37),(39,-37),(-39,80),(39,80)])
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
w,fr,pt=mk('dock',20,-22,25)
TD,TE=22,26 # głębokość tunelu za telefonem: przy wentylatorze i u wylotu
F0,F1=28,108 # wentylator z tyłu, od portów USB do procesora
GR,FN=TD+7,TD+7+25 # tył pierścienia z kratką i tył wentylatora
PY=lambda ps: ', '.join(f'[{round(y,3)} mm, {round(z,3)} mm]' for y,z in ps)
phone('dock',w)
low=pt(F0-3.5,-FN-2.5)
outer=[pt(-2.8,0),pt(140,0),pt(140,-TE-4),pt(F1+5,-FN-2.5),low,(low[0],21),(pt(-2.8,0)[0],21)]
inner=[pt(150,1),pt(-2.6,1),pt(-2.6,-1.6),(pt(-2.6,-1.6)[0],16),(pt(8,-TD)[0],16),pt(8,-TD),pt(F1-1,-TD),pt(150,-TE-.6)]
shelf=[pt(-2.8,-1.6),pt(-2.8,15.4),(round(pt(-2.8,15.4)[0]-3,3),21),(pt(-2.8,-1.6)[0],21)]
rib=[pt(14,-TD-1),pt(26,-.4),pt(85,-.4),pt(85,-TD-1)]
SCR=[(x,v) for x in(-38.2,38.2) for v in(92,130)] # wkręty radiatora
FS=[(x,v) for x in(-35.75,35.75) for v in((F0+F1)/2-35.75,(F0+F1)/2+35.75)] # śruby wentylatora co 71,5 mm
FC=(F0+F1)/2
GRID='\n    '.join(f'g{i} = rect(1.6 mm, 80 mm, center: [{(i-3.5)*9.2:.2f} mm, {FC} mm])' for i in range(8))
TAPS='\n    '.join(f't{i} = circle(d: 3.4 mm, center: [{x} mm, {v} mm])' for i,(x,v) in enumerate(FS))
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
  // Oparcie z tunelem powietrza i miejscem na wentylator z tyłu, od portów USB do procesora
  sketch tower_plan on yz(-43.5 mm) { a = polygon(["""+PY(outer)+"""]) }
  tower = extrude(tower_plan, 87 mm)
  // Półka podpiera całą dolną ściankę etui
  sketch shelf_plan on yz(-44 mm) { a = polygon(["""+PY(shelf)+"""]) }
  shelf = extrude(shelf_plan, 88 mm)
  frame shelf_top = place(origin: [0 mm, """+str(pt(-2.8,7.25)[0])+""" mm, """+str(pt(-2.8,7.25)[1])+""" mm], z: [0, 0.342020, 0.939693], x: [1, 0, 0])
  sketch clear_plan on yz(45 mm) { a = polygon(["""+PY([pt(-2.8,0),pt(-2.8,16),pt(30,16),pt(30,0)])+"""]) }
  clear = cut(clear_plan, depth: 90 mm)
  sketch sound_plan on shelf_top { a = rect(14.4 mm, 14 mm, center: [22.8 mm, -5 mm], corner: 1 mm)
    b = rect(6.5 mm, 14 mm, center: [-16.7 mm, -5 mm], corner: 1 mm) }
  sound = cut(sound_plan, depth: 3 mm)
  // Otwory na kołki wkładki do telefonu bez etui
  sketch pin_plan on shelf_top { a = circle(d: 4.4 mm, center: [-34 mm, 0])
    b = circle(d: 4.4 mm, center: [34 mm, 0]) }
  pins = cut(pin_plan, depth: 4.5 mm)
  // Wnętrze skrzynki, otwarte od spodu, niższe pod półką
  sketch cavity_plan on xy(21 mm) { a = rect(118 mm, 126 mm, center: [0, 20 mm], corner: 11 mm) & rect(130 mm, 120 mm, center: [0, 39 mm]) }
  cavity = cut(cavity_plan, depth: 21 mm)
  sketch cavity_front_plan on xy(16.5 mm) { a = rect(118 mm, 126 mm, center: [0, 20 mm], corner: 11 mm) & rect(130 mm, 40 mm, center: [0, -40 mm]) }
  cavity_front = cut(cavity_front_plan, depth: 16.5 mm)
  // Tunel: w górę przez radiator do wylotu, w dół do skrzynki z elektroniką
  sketch duct_plan on yz(36.5 mm) { a = polygon(["""+PY(inner)+"""]) }
  air_duct = cut(duct_plan, depth: 73 mm)
  // Podpora pośrodku: telefon odłożony krzywo nie wpada do tunelu
  sketch rib_plan on yz(-1 mm) { a = polygon(["""+PY(rib)+"""]) }
  rib = extrude(rib_plan, 2 mm)
"""+fr('fan_front',-TD)+fr('fan_seat',-GR)+fr('fan_deep',-TD+2)+f"""  // Gniazdo wentylatora od tyłu, cztery śruby M4 trzymają go razem z osłoną
  sketch fan_plan on fan_seat {{ a = rect(80.8 mm, 80.8 mm, center: [0, {FC} mm], corner: 4 mm) }}
  fan_pocket = cut(fan_plan, depth: 40 mm)
  sketch ring_plan on fan_front {{ a = circle(d: 77 mm, center: [0, {FC} mm]) & rect(73 mm, 80 mm, center: [0, {FC} mm]) }}
  ring = cut(ring_plan, depth: 8 mm)
  // Kratka od strony telefonu chroni palce, 5 mm przed wentylatorem
  sketch grid_plan on fan_front {{ {GRID} }}
  grid = extrude(grid_plan, 2 mm, down: true)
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
  // Wycięcie z przodu do samego stołu: kątowa wtyczka do drugiego portu telefonu
  sketch notch_wall_plan on xy(2 mm) { a = rect(17 mm, 22 mm, center: [-7.5 mm, -34 mm]) }
  notch_wall = extrude(notch_wall_plan, 18 mm)
  sketch notch_plan on xy(30 mm) { a = rect(13 mm, 40 mm, center: [-7.5 mm, -45 mm], corner: 2 mm) }
  second_port = cut(notch_plan, depth: 40 mm)
  // Wtyk USB-C przechodzi przez półkę, jego płytkę dociska od środka mała belka
"""+plugf('plug_frame',0)+plugf('plug_seat',-10)+plugf('plug_deep',-5.5)+"""  sketch plug_plan on plug_frame { a = rect(13 mm, 8.2 mm, corner: 2 mm) }
  plug_hole = cut(plug_plan, depth: 30 mm)
  sketch plug_seat_plan on plug_seat { a = rect(27 mm, 15 mm, center: [6.8 mm, 0]) }
  plug_seat_cut = cut(plug_seat_plan, depth: 7 mm)
  sketch plug_taps_plan on plug_deep { a = circle(d: 2.1 mm, center: [16 mm, -4.4 mm])
    b = circle(d: 2.1 mm, center: [16 mm, 4.4 mm]) }
  plug_taps = cut(plug_taps_plan, depth: 6 mm)
  // Otwory złączy z tyłu
  sketch io_plan on box.back { power = rect(10 mm, 4.2 mm, center: [40 mm, 8.2 mm], corner: 0.8 mm)
    hdmi = rect(16 mm, 6.6 mm, center: [19 mm, 9.4 mm], corner: 0.8 mm)
    usb_c = rect(10 mm, 4.2 mm, center: [0 mm, 8.2 mm], corner: 0.8 mm)
    usb_a = rect(14.4 mm, 8.4 mm, center: [-17 mm, 10.3 mm], corner: 0.8 mm)
    lan = rect(17 mm, 14.8 mm, center: [-39 mm, 13.4 mm], corner: 0.8 mm) }
  io = cut(io_plan, depth: 4 mm)
  // Z prawego boku drugi port USB-C i Jack 3,5 mm, pod ręką
  sketch side_plan on yz(63 mm) { usb_c = rect(10 mm, 4.2 mm, center: [40.4 mm, 8.2 mm], corner: 0.8 mm)
    jack = circle(d: 7 mm, center: [52 mm, 9.4 mm]) }
  side_io = cut(side_plan, depth: 5 mm)
  // Podpisy złączy na wierzchu, czyta się je z góry
  sketch names_plan on box.top { a = text("ZASILANIE", height: 2.5 mm, font: bold, at: [-42 mm, 76 mm], align: center)
    b = text("HDMI", height: 3 mm, font: bold, at: [-19 mm, 76 mm], align: center)
    c = text("USB-C", height: 3 mm, font: bold, at: [0 mm, 76 mm], align: center)
    d = text("USB-A", height: 3 mm, font: bold, at: [18 mm, 76 mm], align: center)
    e = text("LAN", height: 3 mm, font: bold, at: [39 mm, 76 mm], align: center) }
  names = cut(names_plan, depth: 0.5 mm)
  color names.floor "#5b5346"
  // Szczeliny po bokach i z tyłu: powietrze z tunelu przechodzi nad płytką huba i tędy wychodzi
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
"""+lab.front('xz(46 mm)','Dock',5.6,24.6,9.2,lab.INK)+seat(pt,20))
w('lid',"""part "Dno doku" {
  material "PETG"
  color "#b7a78f"
  made by print(process: "FDM")
  // Trzyma płytkę huba i stal, przykręcane czterema śrubami M3
  sketch plan on xy { outline = rect(117.4 mm, 125.4 mm, center: [0, 20 mm], corner: 10.7 mm) - rect(17.6 mm, 40 mm, center: [-7.5 mm, -42.7 mm]) }
  plate = extrude(plan, 3 mm)
  // Listwy ustalają stalowy płaskownik
  sketch rail_plan on plate.top { a = rect(32 mm, 2 mm, center: [-34 mm, -22.4 mm])
    c = rect(46 mm, 2 mm, center: [27 mm, -22.4 mm])
    b = rect(100 mm, 2 mm, center: [0, 30.4 mm]) }
  rails = extrude(rail_plan, 3 mm)
  sketch post_plan on plate.top { a = circle(d: 6 mm, center: [-44 mm, 37 mm])
    b = circle(d: 6 mm, center: [44 mm, 37 mm])
    c = circle(d: 6 mm, center: [-43 mm, 70 mm])
    d = circle(d: 6 mm, center: [20 mm, 62 mm]) }
  posts = extrude(post_plan, 2 mm)
  screws = hole(plate.bottom, at: [[-36 mm, 38 mm], [36 mm, 38 mm], [-53 mm, -62 mm], [53 mm, -62 mm]], d: 3.4 mm, depth: 3 mm, countersink_d: 6 mm)
  feet_seats = hole(plate.bottom, at: [[-51 mm, 35 mm], [51 mm, 35 mm], [-51 mm, -75 mm], [51 mm, -75 mm]], d: 10.4 mm, depth: 1 mm)
"""+lab.block('plate.bottom',26,'Dock',0,-20,lab.INK,(0,0,0),(0,0,-1),(1,0,0),(0,-1,0)))
def bx(w,n,t,mat,col,note,bs,mass=None):
    s=f'part "{t}" {{\n  material {mat}\n  color "{col}"\n'+(f'  mass {mass} g\n' if mass else '')+f'  bought\n  // rough: {note}\n'
    for nm,x0,x1,y0,y1,z0,z1,cc in bs:
        s+=f'  sketch {nm}_plan on xy({z0} mm) {{ a = rect({x1-x0:.2f} mm, {y1-y0:.2f} mm, center: [{(x0+x1)/2:.2f} mm, {(y0+y1)/2:.2f} mm]) }}\n  {nm} = extrude({nm}_plan, {z1-z0:.2f} mm)\n'+(f'  color {nm} "{cc}"\n' if cc else '')
    w(n,s)
EL='"Electronics" (density: 2200 kg/m3)'
# x złączy z tyłu: widok od tyłu odwraca x
bx(w,'hub','Płytka huba USB-C',EL,'#2b4fa3','hub USB 3.2 z HDMI, trzema portami danych, Ethernetem, dźwiękiem i przepustem zasilania, układy do dobrania, gabaryty założone',[
 ('board',-48,48,32,78,5,6.6,None),('board_side',47.9,56,33,56.5,5,6.6,None),('power',-44.4,-35.6,76,84.5,6.6,9.8,'#c9ced1'),('hdmi',-26.5,-11.5,72,84.5,6.6,12.2,'#c9ced1'),('usbc1',-4.4,4.4,76,84.5,6.6,9.8,'#c9ced1'),('usba',10.4,23.6,70,84.5,6.6,14,'#c9ced1'),('lan',31,47,63,84.5,6.6,20.4,'#c9ced1'),
 ('usbc2',52.5,60.5,36,44.8,6.6,9.8,'#c9ced1'),('jack',48,58.8,48.5,55.5,6.6,12.2,'#2b3033'),
 ('chip1',-12,0,48,60,6.6,7.6,'#2b3033'),('chip2',-38,-30,52,60,6.6,7.5,'#2b3033'),('chip3',14,22,54,62,6.6,7.6,'#2b3033'),('chip4',30,36,48,54,6.6,7.5,'#2b3033'),('ribbon_socket',0,16,33,37,6.6,8.4,'#e8cf7a')],50)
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
''')
w('sink_pad','''part "Miękka podkładka termiczna 0,5 mm" {
  material "Silicone rubber" (density: 2200 kg/m3)
  color "#8fa7b8"
  bought
  // rough: 71 x 48 mm, narysowana po ściśnięciu do 0,3 mm
'''+fr('front',-.3)+'''  sketch plan on front { a = rect(71 mm, 48 mm, center: [0, 111 mm], corner: 1 mm) }
  pad = extrude(plan, 0.3 mm)
''')
w('fan','part "Wentylator 80 x 80 x 25 mm" {\n  material "PBT GF30" (density: 700 kg/m3)\n  color "#b08d6a"\n  mass 90 g\n  bought\n  // rough: gabaryt Noctua NF-A8 5V PWM, śruby co 71,5 mm, dmucha na plecki telefonu\n'+fr('f',-FN)+f'  sketch plan on f {{ a = rect(80 mm, 80 mm, center: [0, {FC} mm], corner: 4 mm) - circle(d: 77 mm, center: [0, {FC} mm])'+''.join(f' - circle(d: 4.4 mm, center: [{x} mm, {v} mm])' for x,v in FS)+' }\n  frame_body = extrude(plan, 25 mm)\n'+fr('r',-FN+2)+f'  sketch rotor_plan on r {{ a = spin(rect(16 mm, 25 mm, center: [0, {FC+25.5} mm], corner: 6 mm), count: 7, about: [0, {FC} mm]) + circle(d: 30 mm, center: [0, {FC} mm]) }}\n  rotor = extrude(rotor_plan, 20 mm)\n  color rotor "#6b4a35"\n')
w('guard','part "Osłona wentylatora z tyłu" {\n  material "PETG"\n  color "#b7a78f"\n  made by print(process: "FDM")\n  // Rzadka kratka od strony wlotu, cztery śruby M4 x 35 przechodzą przez nią i przez wentylator\n'+fr('f',-FN-2.4)+f'  sketch plan on f {{ a = rect(80.4 mm, 80.4 mm, center: [0, {FC} mm], corner: 4 mm) - circle(d: 76 mm, center: [0, {FC} mm])\n    b = circle(d: 78 mm, center: [0, {FC} mm]) & (spin(rect(1.8 mm, 80 mm, center: [0, {FC} mm]), count: 6, about: [0, {FC} mm]) + '+' + '.join(f'(circle(d: {2*q+1.6:.1f} mm, center: [0, {FC} mm]) - circle(d: {2*q-1.6:.1f} mm, center: [0, {FC} mm]))' for q in (10,19.6,29.2))+') }\n  plate = extrude(plan, 2.4 mm)\n'+fr('g',-FN)+f'  sketch holes_plan on g {{ '+'\n    '.join(f'h{i} = circle(d: 4.4 mm, center: [{x} mm, {v} mm])' for i,(x,v) in enumerate(FS))+' }\n  holes = cut(holes_plan, depth: 4 mm)\n')
w('pad','''part "Wkładka do telefonu bez etui" {
  material "PETG"
  color "#b7a78f"
  made by print(process: "FDM")
  // Leży na półce, zastępuje dolną ściankę i plecki etui, więc wtyk trafia tak samo
  sketch plan on xy(-2.75 mm) { a = rect(76 mm, 14 mm, center: [0, 0.05 mm], corner: 1.5 mm) - rect(13.4 mm, 8.2 mm, center: [7.5 mm, 0.5 mm], corner: 2 mm) - rect(13.4 mm, 12 mm, center: [-7.5 mm, -1.4 mm]) - rect(13.8 mm, 3.6 mm, center: [22.3 mm, 0], corner: 1.5 mm) - rect(6 mm, 3 mm, center: [-15.5 mm, 0]) }
  plate = extrude(plan, 2.6 mm)
  sketch lip_plan on xy(-2.75 mm) { a = rect(76 mm, 0.8 mm, center: [0, 6.7 mm]) }
  lip = extrude(lip_plan, 10 mm)
  sketch pin_plan on xy(-6.5 mm) { a = circle(d: 3.8 mm, center: [-34 mm, 0])
    b = circle(d: 3.8 mm, center: [34 mm, 0]) }
  pins = extrude(pin_plan, 4 mm)
''')
w('plug',"""part "Wtyk USB-C na małej płytce" {
  material """+EL+"""
  color "#2b3033"
  bought
  // rough: wtyk na płytce 26 x 14 mm, luz około 0,5 mm w każdą stronę, do huba idzie krótka taśma
"""+plugf('f',-10)+"""  sketch grip_plan on f { a = rect(12 mm, 6.4 mm, corner: 2 mm) }
  grip = extrude(grip_plan, 9.7 mm)
"""+plugf('f2',-.3)+"""  sketch shell_plan on f2 { a = slot(from: [-2.89 mm, 0 mm], to: [2.89 mm, 0 mm], width: 2.56 mm) }
  shell = extrude(shell_plan, 6.6 mm)
  color shell "#d5d9db"
  sketch board_plan on f { a = rect(26 mm, 14 mm, center: [6.8 mm, 0]) - circle(d: 3.2 mm, center: [16 mm, -4.4 mm]) - circle(d: 3.2 mm, center: [16 mm, 4.4 mm]) }
  board = extrude(board_plan, 1.6 mm, down: true)
  color board "#2b4fa3"
""")
w('ribbon',"""part "Taśma od wtyku do huba" {
  material """+EL+"""
  color "#e8cf7a"
  mass 3 g
  bought
  // rough: krótka taśma koncentryczna, idzie nad stalą
  sketch top_plan on xy(15.6 mm) { a = rect(12 mm, 54.6 mm, center: [8 mm, 4.7 mm]) }
  top = extrude(top_plan, 0.6 mm)
  sketch down_plan on xy(8.5 mm) { a = rect(12 mm, 0.6 mm, center: [8 mm, 32 mm]) }
  down = extrude(down_plan, 7.4 mm)
  sketch end_plan on xy(8.5 mm) { a = rect(12 mm, 4 mm, center: [8 mm, 33.8 mm]) }
  end = extrude(end_plan, 0.6 mm)
""")
w('plug_clip',"""part "Docisk wtyku USB-C" {
  material "PETG"
  color "#b7a78f"
  made by print(process: "FDM")
  // Od środka, dwa wkręty M2,5 x 10. Przejmuje nacisk przy wkładaniu telefonu
"""+plugf('f',-11.65)+"""  sketch plan on f { a = rect(26 mm, 14 mm, center: [6.8 mm, 0], corner: 1 mm) - circle(d: 2.8 mm, center: [16 mm, -4.4 mm]) - circle(d: 2.8 mm, center: [16 mm, 4.4 mm]) }
  bar = extrude(plan, 4.5 mm, down: true)
""")
feet(w,[(-51,-35),(51,-35),(-51,75),(51,75)],10,3.4)
asm('dock','Dok do monitora',[(p,p) for p in('body','lid','sink','sink_pad','hub','weight','fan','guard','plug','ribbon','plug_clip','feet')+tuple(PH)],'lid')
lab.sticker(katalog('dok')+'qr_label.part.txt',26)

