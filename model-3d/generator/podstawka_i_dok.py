# Pliki trafiają do model-3d/<nazwa>/ w tym repozytorium.
import os,sys
TU=os.path.dirname(os.path.abspath(__file__));MODEL=os.path.dirname(TU);REPO=os.path.dirname(MODEL)
def katalog(n):
    p=os.path.join(MODEL,n);os.makedirs(p,exist_ok=True);return p+os.sep
KAT={'stand':'podstawka','dock':'dok'}
import math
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
    for f,p in(('case',katalog('etui')),('case_magnets',katalog('etui')),('display',P17)): shutil.copy(p+f+'.part.txt',katalog(KAT[D]))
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
def asm(D,t,ps):
    s=f'partdown 3\nassembly "{t}" {{\n'+''.join(f'  use {p} = part("{f}.part")\n' for p,f in ps)
    s+=f'  joint base = fixed(world, {ps[0][0]}.home, same_way: true)\n'+''.join(f'  joint j_{p} = fixed({ps[0][0]}.{"seat" if p in PH else "home"}, {p}.home, same_way: true)\n' for p,_ in ps[1:])
    open(katalog(KAT[D])+'main.asm.txt','w').write(s+'  check no_collisions(sweep: [])\n}\n')
# ---------------- podstawka
w,fr,pt=mk('stand',25,-18,26)
phone('stand',w)
q=[pt(-8,-13.4),pt(84,-13.4),(pt(84,-13.4)[0]+3,pt(84,-13.4)[1]-10),(60,15),(64,9),(0,9)]
w('body','''part "Korpus podstawki" {
  material "PETG"
  color "#d8cfbd"
  made by print(process: "FDM")
  or made by print(process: "SLS"), material "PA12"
  // Stopa z miejscem na stalowy ciężarek od spodu
  sketch foot_plan on xy { outline = rect(84 mm, 138 mm, center: [0, 21 mm], corner: 18 mm) }
  foot = extrude(foot_plan, 13 mm)
  foot_soft = fillet(edges(foot.top, foot.sides), 3 mm)
  // Oparcie pochylone o 25 stopni
'''+fr('rest',-1.4)+'''  sketch rest_plan on rest { outline = rect(68 mm, 112 mm, center: [0, 34 mm], corner: 20 mm) }
  rest_plate = extrude(rest_plan, 12 mm, down: true)
  // Żebro usztywnia oparcie od tyłu
  sketch rib_plan on yz(-14 mm) { a = polygon(['''+', '.join(f'[{y} mm, {z} mm]' for y,z in q)+''']) }
  rib = extrude(rib_plan, 28 mm)
  // Dwa haczyki podpierają dolną ściankę etui poza portami i głośnikiem, telefon bez etui stoi na wkładce 2,6 mm
  sketch hook_plan on rest { a = rect(4.6 mm, 8 mm, center: [-29.7 mm, -6.8 mm], corner: 1 mm)
    b = rect(4.6 mm, 8 mm, center: [29.7 mm, -6.8 mm], corner: 1 mm) }
  hooks = extrude(hook_plan, 14.4 mm)
  // Gniazdo ładowarki Qi2, środek 57 mm nad dolną krawędzią telefonu
  sketch puck_plan on rest { a = circle(d: 59.2 mm, center: [0, 57 mm]) }
  puck_seat = cut(puck_plan, depth: 6.5 mm)
  // Otwór oddaje ciepło i pozwala wypchnąć ładowarkę
  sketch vent_plan on rest { a = circle(d: 20 mm, center: [0, 57 mm]) }
  vent = cut(vent_plan, depth: 60 mm)
  // Kanał na przewód w żebrze, od ładowarki do gniazda z tyłu
  sketch cable_plan on yz(3 mm) { a = polygon([[3 mm, 64 mm], [3 mm, 58 mm], [44 mm, 9.7 mm], [55.4 mm, 9.7 mm], [55.4 mm, 4 mm], [66 mm, 4 mm], [66 mm, 9 mm], [55 mm, 11 mm], [50 mm, 14 mm], [11 mm, 64 mm]]) }
  cable = cut(cable_plan, depth: 6 mm)
  // Kieszeń na ciężarek
  sketch weight_plan on foot.bottom { a = rect(64.6 mm, 88.6 mm, center: [0, -10 mm], corner: 2 mm) }
  weight_seat = cut(weight_plan, depth: 8.3 mm)
  // Kieszeń na płytkę z gniazdem USB-C na dole z tyłu
  sketch port_plan on foot.bottom { a = rect(22 mm, 26 mm, center: [0, -75 mm], corner: 2 mm) }
  port_seat = cut(port_plan, depth: 9 mm)
  sketch lid_plan on foot.bottom { a = rect(26 mm, 29 mm, center: [0, -74 mm], corner: 3 mm) }
  lid_seat = cut(lid_plan, depth: 1.4 mm)
  sketch peg_plan on xy(3.7 mm) { a = circle(d: 5 mm, center: [-7.5 mm, 69 mm])
    b = circle(d: 5 mm, center: [7.5 mm, 69 mm]) }
  pegs = extrude(peg_plan, 6 mm)
  sketch peg_hole_plan on xy(8.7 mm) { a = circle(d: 1.6 mm, center: [-7.5 mm, 69 mm])
    b = circle(d: 1.6 mm, center: [7.5 mm, 69 mm]) }
  peg_holes = cut(peg_hole_plan, depth: 5 mm)
  sketch usb_plan on foot.back { a = slot(from: [-3 mm, 5.3 mm], to: [3 mm, 5.3 mm], width: 3.8 mm) }
  usb = cut(usb_plan, depth: 4 mm)
  feet_seats = hole(foot.bottom, at: [[-31 mm, 40 mm], [31 mm, 40 mm], [-31 mm, -82 mm], [31 mm, -82 mm]], d: 10.4 mm, depth: 1 mm)
'''+seat(pt,25))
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
  sketch plan on xy { a = rect(25.6 mm, 28.6 mm, center: [0, 74 mm], corner: 2.8 mm) }
  plate = extrude(plan, 1.2 mm)
''')
w('weight','''part "Stalowy ciężarek 64 x 88 x 8" {
  material "1018 steel"
  color "#9aa3a8"
  bought
  sketch plan on xy(0.2 mm) { a = rect(64 mm, 88 mm, center: [0, 10 mm], corner: 2 mm) }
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
feet(w,[(-31,-40),(31,-40),(-31,82),(31,82)])
asm('stand','Podstawka Qi2',[(p,p) for p in('body','puck','weight','port','port_lid','feet')+tuple(PH)])
w('pad','''part "Wkładka do telefonu bez etui" {
  material "PETG"
  color "#b7a78f"
  made by print(process: "FDM")
  // Nasuwana od przodu na oba haczyki, podnosi goły telefon o grubość dolnej ścianki etui
  sketch cap_plan on xy(-6 mm) { a = rect(8.3 mm, 13.6 mm, center: [-29.7 mm, -0.8 mm], corner: 1 mm)
    b = rect(8.3 mm, 13.6 mm, center: [29.7 mm, -0.8 mm], corner: 1 mm) }
  caps = extrude(cap_plan, 5.85 mm)
  sketch slot_plan on xy(-2.75 mm) { a = rect(5.1 mm, 14 mm, center: [-29.7 mm, 1 mm])
    b = rect(5.1 mm, 14 mm, center: [29.7 mm, 1 mm]) }
  slots = cut(slot_plan, depth: 4 mm)
  sketch bridge_plan on xy(-2.9 mm) { a = rect(53 mm, 2 mm, center: [0, 5 mm]) }
  bridge = extrude(bridge_plan, 2.75 mm)
''')
# ---------------- dok
w,fr,pt=mk('dock',20,-24,58)
TD,TE=18,24 # głębokość tunelu za telefonem: nad lejem i u wylotu
PY=lambda ps: ', '.join(f'[{y} mm, {z} mm]' for y,z in ps)
phone('dock',w)
outer=[(-22,42.5),(35,42.5),(35,45),pt(46,-TD-4.6),pt(46,-6),pt(-10,-6)]
inner=[pt(150,1),pt(-2.6,1),pt(-2.6,-.6),pt(-19.5,-.6),(30,39),(30,44),pt(46,-TD),pt(150,-TE-.64)]
rib=[pt(47,-TD-1),pt(58,-.4),pt(85,-.4),pt(85,-TD-3.4)]
SCR=[(x,v) for x in(-38.2,38.2) for v in(92,130)] # wkręty radiatora
trim=[pt(150,-TE-5.24),pt(46,-TD-4.6),pt(-6.6,-TD-4.6),pt(-.2,-40),pt(150,-40)]
w('body','''part "Korpus doku" {
  material "PETG"
  color "#d8cfbd"
  made by print(process: "FDM")
  or made by print(process: "SLS"), material "PA12"
  // Skrzynka na elektronikę
  sketch box_plan on xy { outline = rect(124 mm, 148 mm, center: [0, 22 mm], corner: 14 mm) }
  box = extrude(box_plan, 44 mm)
  box_soft = fillet(edges(box.top, box.sides), 3 mm)
  // Oparcie: tunel powietrza za telefonem, szerokość 73, głębokość 18 mm, u wylotu 24 mm
'''+fr('rest',0)+fr('plate',-8)+'''  sketch plate_plan on rest { outline = rect(84 mm, 152 mm, center: [0, 64 mm], corner: 5 mm) }
  back_plate = extrude(plate_plan, '''+str(TE+5)+''' mm, down: true)
  sketch trim_plan on yz(43 mm) { a = polygon(['''+PY(trim)+''']) }
  back_taper = cut(trim_plan, depth: 86 mm)
  // Lej zbiera powietrze znad całego wentylatora
  sketch funnel_plan on yz(-42 mm) { a = polygon(['''+PY(outer)+''']) }
  funnel = extrude(funnel_plan, 84 mm)
  // Półka podpiera całą dolną ściankę etui i sięga do podstawy, więc zakrywa wtyczkę z przodu i z boków
  sketch shelf_plan on plate { a = rect(88 mm, 22.2 mm, center: [0, -13.9 mm], corner: 2 mm) }
  shelf = extrude(shelf_plan, 24 mm)
  frame shelf_top = place(origin: [0 mm, '''+str(pt(-2.8,7.25)[0])+''' mm, '''+str(pt(-2.8,7.25)[1])+''' mm], z: [0, 0.342020, 0.939693], x: [1, 0, 0])
  sketch sound_plan on shelf_top { a = rect(15.4 mm, 14 mm, center: [22.3 mm, -5 mm], corner: 1 mm)
    b = rect(6.5 mm, 14 mm, center: [-16.7 mm, -5 mm], corner: 1 mm) }
  sound = cut(sound_plan, depth: 3 mm)
  // Otwory na kołki wkładki do telefonu bez etui
  sketch pin_plan on shelf_top { a = circle(d: 4.4 mm, center: [-34 mm, 0])
    b = circle(d: 4.4 mm, center: [34 mm, 0]) }
  pins = cut(pin_plan, depth: 4.5 mm)
  // Wnętrze skrzynki, otwarte od spodu
  sketch cavity_plan on xy(41 mm) { a = rect(118 mm, 142 mm, center: [0, 22 mm], corner: 11 mm) }
  cavity = cut(cavity_plan, depth: 41 mm)
  // Kanał: powietrze idzie z wentylatora prosto w górę, przez lej i tunel
  sketch duct_plan on yz(36.5 mm) { a = polygon(['''+PY(inner)+''']) }
  air_duct = cut(duct_plan, depth: 73 mm)
  // Podpora pośrodku: telefon odłożony krzywo nie wpada do tunelu, kończy się pod procesorem
  sketch rib_plan on yz(-1 mm) { a = polygon(['''+PY(rib)+''']) }
  rib = extrude(rib_plan, 2 mm)
  rib_soft = fillet(edges(rib.start, rib.sides) + edges(rib.end, rib.sides), 0.8 mm)
  // Gniazdo radiatora za procesorem, 4 wkręty M2
  sketch sink_plan on rest { a = rect(81.4 mm, 50.6 mm, center: [0, 111 mm], corner: 1 mm) }
  sink_seat = cut(sink_plan, depth: 2.8 mm)
'''+fr('sink_floor',-2.8)+'''  sketch sink_taps_plan on sink_floor { '''+'\n    '.join(f't{i} = circle(d: 1.6 mm, center: [{x} mm, {v} mm])' for i,(x,v) in enumerate(SCR))+''' }
  sink_taps = cut(sink_taps_plan, depth: 6 mm)
  // Kratka pod lejem, przerwy 7,7 mm, 11 mm nad łopatkami, chroni palce i drobiazgi
  sketch grid_plan on xy(41 mm) { '''+'\n    '.join(f'g{i} = rect(1.6 mm, 65 mm, center: [{(i-3)*9.28:.2f} mm, 0])' for i in range(7))+''' }
  grid = extrude(grid_plan, 3 mm)
  // Ścianka oddziela elektronikę, okno u góry przepuszcza trochę powietrza i przewód wtyku
  sketch wall_plan on xy(3.3 mm) { a = rect(119 mm, 2 mm, center: [0, 38.5 mm]) }
  wall = extrude(wall_plan, 38.7 mm)
  sketch window_plan on xz(-37 mm) { a = rect(46 mm, 6.5 mm, center: [27 mm, 37.3 mm], corner: 1 mm) }
  window = cut(window_plan, both: true, depth: 8 mm)
  // Przejście wtyczki USB-C do prawego portu i wycięcie pod drugi port
'''+fr('under',6.2)+f'''  frame plug_frame = place(origin: [7.5 mm, {pt(0,6.2)[0]} mm, {pt(0,6.2)[1]} mm], z: [0, {math.sin(math.radians(20)):.6f}, {math.cos(math.radians(20)):.6f}], x: [1, 0, 0])
  sketch plug_plan on plug_frame {{ a = rect(13 mm, 8.2 mm, center: [0, -0.55 mm], corner: 2 mm) }}
  plug_hole = cut(plug_plan, depth: 32 mm)
  sketch second_plan on plug_frame {{ a = rect(13 mm, 20 mm, center: [-15 mm, -6.3 mm], corner: 2 mm) }}
  second_port = cut(second_plan, depth: 18 mm)
  // Dwa otwory na wkręty docisku wtyczki, od środka
  sketch clip_taps_plan on xy(50 mm) {{ a = circle(d: 2.6 mm, center: [-19.5 mm, -37.5 mm])
    b = circle(d: 2.6 mm, center: [19.5 mm, -37.5 mm]) }}
  clip_taps = cut(clip_taps_plan, depth: 9 mm)
  // Otwory złączy z tyłu
  sketch io_plan on box.back {{ power = rect(10 mm, 4.2 mm, center: [40 mm, 10.2 mm], corner: 0.8 mm)
    hdmi = rect(16 mm, 6.6 mm, center: [19 mm, 11.4 mm], corner: 0.8 mm)
    usb_c = rect(10 mm, 4.2 mm, center: [0 mm, 10.2 mm], corner: 0.8 mm)
    usb_a = rect(14.4 mm, 8.4 mm, center: [-17 mm, 12.3 mm], corner: 0.8 mm)
    lan = rect(17 mm, 14.8 mm, center: [-39 mm, 15.5 mm], corner: 0.8 mm) }}
  io = cut(io_plan, depth: 4 mm)
  // Z prawego boku drugi port USB-C i Jack 3,5 mm, pod ręką
  sketch side_plan on yz(63 mm) {{ usb_c = rect(10 mm, 4.2 mm, center: [54 mm, 10.2 mm], corner: 0.8 mm)
    jack = circle(d: 7 mm, center: [71 mm, 11.4 mm]) }}
  side_io = cut(side_plan, depth: 5 mm)
  // Podpisy złączy
  sketch names_plan on box.back {{ a = text("ZASILANIE", height: 2.5 mm, font: bold, at: [37 mm, 25.2 mm], align: center)
    b = text("HDMI", height: 3 mm, font: bold, at: [19 mm, 25.2 mm], align: center)
    c = text("USB-C", height: 3 mm, font: bold, at: [0 mm, 25.2 mm], align: center)
    d = text("USB-A", height: 3 mm, font: bold, at: [-17 mm, 25.2 mm], align: center)
    e = text("LAN", height: 3 mm, font: bold, at: [-39 mm, 25.2 mm], align: center) }}
  names = cut(names_plan, depth: 0.5 mm)
  color names.floor "#5b5346"
  // Szczeliny chłodzą elektronikę
  sketch slit_plan on yz {{ '''+'\n    '.join(f's{i} = slot(from: [{46+i*7} mm, 25 mm], to: [{46+i*7} mm, 35 mm], width: 3 mm)' for i in range(5))+''' }
  slits = cut(slit_plan, both: true, depth: 130 mm)
  // Słupki dna z otworami na śruby M3
  sketch boss_plan on xy(3 mm) { a = circle(d: 8 mm, center: [-53 mm, -43 mm])
    b = circle(d: 8 mm, center: [53 mm, -43 mm])
    c = circle(d: 8 mm, center: [-53 mm, 87 mm])
    d = circle(d: 8 mm, center: [53 mm, 87 mm]) }
  bosses = extrude(boss_plan, 39 mm)
  sketch tap_plan on xy(17 mm) { a = circle(d: 2.6 mm, center: [-53 mm, -43 mm])
    b = circle(d: 2.6 mm, center: [53 mm, -43 mm])
    c = circle(d: 2.6 mm, center: [-53 mm, 87 mm])
    d = circle(d: 2.6 mm, center: [53 mm, 87 mm]) }
  taps = cut(tap_plan, depth: 14 mm)
'''+seat(pt,20))
w('lid','''part "Dno doku" {
  material "PETG"
  color "#b7a78f"
  made by print(process: "FDM")
  // Trzyma wentylator, płytkę i ciężarki, przykręcane czterema śrubami M3
  sketch plan on xy { outline = rect(117.4 mm, 141.4 mm, center: [0, 22 mm], corner: 10.7 mm) }
  plate = extrude(plan, 3 mm)
  // Kołnierz trzyma wentylator 8 mm nad spodem i uszczelnia go, żeby powietrze nie krążyło w kółko
  sketch collar_plan on plate.top { a = rect(81 mm, 81 mm, center: [0, -4 mm], corner: 5 mm) }
  collar = extrude(collar_plan, 5 mm)
  sketch inlet_plan on xy(8 mm) { a = circle(d: 76 mm, center: [0, -4 mm]) }
  inlet = cut(inlet_plan, depth: 8 mm)
  inlet_soft = fillet(edges(inlet.walls, plate.bottom), 2.5 mm)
  // Rzadka osłona na samym dole, 7,5 mm od łopatek
  sketch guard_plan on xy { a = (circle(d: 81 mm, center: [0, -4 mm]) & ('''+' + '.join(f'spin(rect(1.8 mm, 82 mm, center: [0, -4 mm]), count: 6, about: [0, -4 mm])' for _ in range(1))+''')) + '''+' + '.join(f'(circle(d: {2*q+1.6:.1f} mm, center: [0, -4 mm]) - circle(d: {2*q-1.6:.1f} mm, center: [0, -4 mm]))' for q in (10,19.6,29.2))+''' }
  guard = extrude(guard_plan, 2 mm)
  sketch fan_plan on xy(8 mm) { '''+'\n    '.join(f'b{i} = circle(d: 4.4 mm, center: [{x} mm, {y} mm])' for i,(x,y) in enumerate([(-35.75,-39.75),(35.75,-39.75),(-35.75,31.75),(35.75,31.75)]))+''' }
  fan_holes = cut(fan_plan, depth: 8 mm)
  sketch post_plan on plate.top { a = circle(d: 6 mm, center: [-44 mm, 49 mm])
    b = circle(d: 6 mm, center: [44 mm, 49 mm])
    c = circle(d: 6 mm, center: [-44 mm, 86 mm])
    d = circle(d: 6 mm, center: [44 mm, 86 mm]) }
  posts = extrude(post_plan, 4 mm)
  screws = hole(plate.bottom, at: [[-53 mm, 43 mm], [53 mm, 43 mm], [-53 mm, -87 mm], [53 mm, -87 mm]], d: 3.4 mm, depth: 3 mm, countersink_d: 6 mm)
  feet_seats = hole(plate.bottom, at: [[-50 mm, 30 mm], [50 mm, 30 mm], [-40 mm, -82 mm], [40 mm, -82 mm]], d: 14.4 mm, depth: 1 mm)
''')
def bx(w,n,t,mat,col,note,bs,mass=None):
    s=f'part "{t}" {{\n  material {mat}\n  color "{col}"\n'+(f'  mass {mass} g\n' if mass else '')+f'  bought\n  // rough: {note}\n'
    for nm,x0,x1,y0,y1,z0,z1,cc in bs:
        s+=f'  sketch {nm}_plan on xy({z0} mm) {{ a = rect({x1-x0:.2f} mm, {y1-y0:.2f} mm, center: [{(x0+x1)/2:.2f} mm, {(y0+y1)/2:.2f} mm]) }}\n  {nm} = extrude({nm}_plan, {z1-z0:.2f} mm)\n'+(f'  color {nm} "{cc}"\n' if cc else '')
    w(n,s)
EL='"Electronics" (density: 2200 kg/m3)'
# x złączy z tyłu: widok od tyłu odwraca x
bx(w,'hub','Płytka huba USB-C',EL,'#2b4fa3','hub USB 3.2 z HDMI, trzema portami danych, Ethernetem, dźwiękiem i przepustem zasilania, układy do dobrania, gabaryty założone',[
 ('board',-48,48,42,88,7,8.6,None),('board_side',47.9,56,43,81,7,8.6,None),('power',-44.4,-35.6,86,94.5,8.6,11.8,'#c9ced1'),('hdmi',-26.5,-11.5,82,94.5,8.6,14.2,'#c9ced1'),('usbc1',-4.4,4.4,86,94.5,8.6,11.8,'#c9ced1'),('usba',10.4,23.6,80,94.5,8.6,16,'#c9ced1'),('lan',31,47,73,94.5,8.6,22.4,'#c9ced1'),
 ('usbc2',52.5,60.5,49.6,58.4,8.6,11.8,'#c9ced1'),('jack',48,58.8,67.5,74.5,8.6,14.2,'#2b3033'),
 ('chip1',-12,0,58,70,8.6,9.6,'#2b3033'),('chip2',-38,-30,62,70,8.6,9.5,'#2b3033'),('chip3',14,22,64,72,8.6,9.6,'#2b3033'),('chip4',30,36,58,64,8.6,9.5,'#2b3033'),('plug_socket',17,28,43,49,8.6,12,'#e8cf7a')],50)
w('weight','''part "Dwa stalowe ciężarki 16 x 73 x 33" {
  material "1018 steel"
  color "#9aa3a8"
  bought
  sketch plan on xy(3 mm) { a = rect(16 mm, 73 mm, center: [-50 mm, -1 mm], corner: 2 mm)
    b = rect(16 mm, 73 mm, center: [50 mm, -1 mm], corner: 2 mm) }
  plate = extrude(plan, 33 mm)
''')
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
w('fan','''part "Wentylator 80 x 80 x 25 mm" {
  material "PBT GF30" (density: 700 kg/m3)
  color "#b08d6a"
  mass 90 g
  bought
  // rough: gabaryt Noctua NF-A8 5V PWM, śruby co 71,5 mm, dmucha w górę
  sketch plan on xy(8 mm) { a = rect(80 mm, 80 mm, center: [0, -4 mm], corner: 4 mm) - circle(d: 77 mm, center: [0, -4 mm])'''+''.join(f' - circle(d: 4.4 mm, center: [{x} mm, {y} mm])' for x in (-35.75,35.75) for y in (-39.75,31.75))+''' }
  frame_body = extrude(plan, 25 mm)
  sketch rotor_plan on xy(9.5 mm) { a = spin(rect(16 mm, 25 mm, center: [0, 21.5 mm], corner: 6 mm), count: 7, about: [0, -4 mm]) + circle(d: 30 mm, center: [0, -4 mm]) }
  rotor = extrude(rotor_plan, 20 mm)
  color rotor "#6b4a35"
''')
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
sn,cs=math.sin(math.radians(20)),math.cos(math.radians(20))
o=pt(-18,7.25)
w('plug',f'''part "Wtyk USB-C na elastycznym mocowaniu" {{
  material {EL}
  color "#2b3033"
  bought
  // rough: krótki przewód z wtykiem, luz około 0,5 mm pozwala trafić w port
  frame f = place(origin: [7.5 mm, {o[0]} mm, {o[1]} mm], z: [0, {sn:.6f}, {cs:.6f}], x: [1, 0, 0])
  sketch grip_plan on f {{ a = rect(12 mm, 6.4 mm, corner: 2 mm) }}
  grip = extrude(grip_plan, 17.7 mm)
  frame f2 = place(origin: [7.5 mm, {pt(-.3,7.25)[0]} mm, {pt(-.3,7.25)[1]} mm], z: [0, {sn:.6f}, {cs:.6f}], x: [1, 0, 0])
  sketch shell_plan on f2 {{ a = slot(from: [-2.89 mm, 0 mm], to: [2.89 mm, 0 mm], width: 2.56 mm) }}
  shell = extrude(shell_plan, 6.6 mm)
  color shell "#d5d9db"
  // Przewód schodzi przez docisk, idzie przed wentylatorem, nad prawym ciężarkiem i przez okno w ściance
  sketch riser_plan on xy(34 mm) {{ a = rect(4 mm, 4 mm, center: [7.5 mm, -37.5 mm], corner: 1 mm) }}
  riser = extrude(riser_plan, 10.5 mm)
  sketch front_plan on xy(34 mm) {{ a = rect(4 mm, 13 mm, center: [7.5 mm, -42 mm], corner: 1 mm)
    b = rect(39.5 mm, 4 mm, center: [25.25 mm, -46.5 mm], corner: 1 mm) }}
  front = extrude(front_plan, 4 mm)
  sketch wire_a on xy(36.3 mm) {{ b = rect(4 mm, 96.5 mm, center: [43 mm, -0.25 mm], corner: 1 mm)
    c = rect(22.5 mm, 4 mm, center: [33.75 mm, 46 mm], corner: 1 mm) }}
  wire = extrude(wire_a, 4 mm)
  sketch wire_b on xy(12.2 mm) {{ a = rect(4 mm, 4 mm, center: [24.5 mm, 46 mm], corner: 1 mm) }}
  wire_down = extrude(wire_b, 25 mm)
''')
w('plug_clip',f'''part "Docisk wtyczki USB-C" {{
  material "PETG"
  color "#b7a78f"
  made by print(process: "FDM")
  // Od środka, dwa wkręty M3 x 12. Przejmuje nacisk przy wkładaniu telefonu, po odkręceniu wtyczka wychodzi w dół
  sketch plan on xy(36.6 mm) {{ a = rect(47 mm, 12 mm, center: [0, -37.5 mm], corner: 2 mm) }}
  bar = extrude(plan, 4.3 mm)
  frame f = place(origin: [7.5 mm, {pt(-18.15,7.25)[0]} mm, {pt(-18.15,7.25)[1]} mm], z: [0, {sn:.6f}, {cs:.6f}], x: [1, 0, 0])
  sketch pads_plan on f {{ a = rect(12 mm, 6 mm, corner: 1 mm) }}
  pads = extrude(pads_plan, 4 mm, down: true)
  // Rowek na przewód, otwarty do przodu
  sketch notch_plan on xy(48 mm) {{ a = rect(5 mm, 12 mm, center: [7.5 mm, -41 mm]) }}
  notch = cut(notch_plan, depth: 12 mm)
  sketch holes_plan on xy(41 mm) {{ a = circle(d: 3.4 mm, center: [-19.5 mm, -37.5 mm])
    b = circle(d: 3.4 mm, center: [19.5 mm, -37.5 mm]) }}
  holes = cut(holes_plan, depth: 5 mm)
''')
feet(w,[(-50,-30),(50,-30),(-40,82),(40,82)],14,12)
asm('dock','Dok do monitora',[(p,p) for p in('body','lid','sink','sink_pad','hub','weight','fan','plug','plug_clip','feet')+tuple(PH)])

