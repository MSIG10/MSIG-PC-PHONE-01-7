# Składana podstawka podróżna pod telefon-PC: podstawa, oparcie, rozpórka. X w prawo, przód w stronę -Y, Z w górę.
# Użycie: podstawka_podrozna.py [kąt 20, 35 lub 50; 90 = złożona] [folder] [bare = bez etui]. Najpierw uruchom gamepad.py.
# Pliki trafiają do model-3d/<nazwa>/ w tym repozytorium.
import os,sys
TU=os.path.dirname(os.path.abspath(__file__));MODEL=os.path.dirname(TU);REPO=os.path.dirname(MODEL)
def katalog(n):
    p=os.path.join(MODEL,n);os.makedirs(p,exist_ok=True);return p+os.sep
import math,sys,json,shutil,os
import lab
TH=float(sys.argv[1]) if len(sys.argv)>1 else 35      # pochylenie telefonu od pionu; 90 = złożona
O=sys.argv[2] if len(sys.argv)>2 else katalog('podstawka-podrozna'); BARE='bare' in sys.argv
os.makedirs(O,exist_ok=True)
HF='  frame home = place(origin: [0, 0, 0], z: [0, 0, 1], x: [1, 0, 0])\n'
def w(n,t): open(O+n+'.part.txt','w').write('partdown 3\n'+t+HF+'}\n')
HZ,E,PY,PZ,L,FZ=5.7,5.6,30,7.8,32,5.1                 # oś oparcia, odsunięcie jego przodu, oś rozpórki, jej długość, wysokość stopki
RB,TP,FL=5.5,11.3,3.9                               # promień zawiasu, wierzch podstawy, dno wgłębienia
U,AL,YV,T=8.0,30,-20.5,14.75; UF=round(U+(-5.5-YV)*math.tan(math.radians(AL)),2)   # grubość przy osi, kąt ukosu, przód podstawy, grubość telefonu w etui
FEET=((-38.5,-15.3),(38.5,-15.3),(-38.5,61.5),(38.5,61.5))
def geo(th):
    s,c=math.sin(math.radians(th)),math.cos(math.radians(th))
    P=(PY*s-(PZ-HZ)*c,HZ+PY*c+(PZ-HZ)*s); dz=P[1]-FZ; dy=math.sqrt(L*L-dz*dz); yf=P[0]+dy
    a=math.degrees(math.atan2(-dz,dy))-(90-th)
    # telefon stoi na ukosie tylną albo przednią krawędzią, zależnie od kąta
    k=math.tan(math.radians(AL)); v=max((U+(-5.5+n*c)*k-HZ-n*s)/(c+s*k) for n in(E,E+T))
    return yf,a,v
NOT=[geo(t)[0] for t in(20,35,50)]
PETG='  material "PETG"\n  color "{}"\n  made by print(walls: 6, infill: 100)\n'
R=lambda a,b,c,d,r=0: f'rect({b-a:.2f} mm, {d-c:.2f} mm, center: [{(a+b)/2:.2f} mm, {(c+d)/2:.2f} mm]'+(f', corner: {r} mm' if r else '')+')'
w('base','part "Podstawa" {\n'+PETG.format('#46545c')+'''  // Przekrój: rynna na dolną krawędź telefonu, bez progu z przodu, brzegi z osią oparcia
  sketch profile on yz(-45 mm) { a = polygon([['''+f'{YV}'+''' mm, 0], ['''+f'{YV}'+''' mm, '''+f'{UF}'+''' mm], [-5.5 mm, '''+f'{U}'+''' mm], [-4 mm, 7.5 mm], [0 mm, 11.3 mm], [68.5 mm, 11.3 mm], [68.5 mm, 0]], corner: [1.5 mm, 1 mm, 0 mm, 0 mm, 0 mm, 1.5 mm, 1.5 mm]) + circle(d: 11 mm, center: [0 mm, 5.7 mm]) }
  body = extrude(profile, 90 mm)
  corners = fillet(edges(body.end + body.start, body.sides), 0.8 mm)
  // Wgłębienie, w które składa się oparcie
  sketch tray_plan on xy(11.3 mm) { a = '''+R(-32,32,0,65)+''' }
  tray = cut(tray_plan, depth: 7.4 mm)
  tray_round = fillet(edges(tray.walls, tray.floor), 1.2 mm)
  // Miejsce na obrót oparcia i wycięcie na palec
  sketch turn_plan on yz(32 mm) { a = circle(d: 11.7 mm, center: [0 mm, 5.7 mm]) + '''+R(-5.85,6.8,5.7,20)+''' + '''+R(-3.2,3.2,-1,5)+''' }
  turn_room = cut(turn_plan, depth: 64 mm)
  turn_round = fillet(edges(turn_room.walls, turn_room.start + turn_room.floor), 1.2 mm)
  sketch finger_plan on xy(12 mm) { a = '''+R(-13,13,60,72,3)+''' }
  finger = cut(finger_plan, depth: 6 mm)
  // Wycięcie pośrodku ukosu odsłania dół ekranu i ułatwia chwycenie telefonu
  sketch notch_plan on xy(30 mm) { a = '''+R(-21,21,YV-4,YV+5.5,1)+''' }
  front_notch = cut(notch_plan, depth: 18.7 mm)
  frame body_bottom = place(origin: [0, 0, 0], z: [0, 0, -1], x: [1, 0, 0])
  // Trzy ustawienia: stopka rozpórki wchodzi w rowek i opiera się o ząbek
  sketch groove_plan on xy(3.9 mm) { '''+'\n    '.join(f'g{i} = {R(-13.5,13.5,y-2.4,y+2.4)}' for i,y in enumerate(NOT))+''' }
  grooves = cut(groove_plan, depth: 1 mm)
  sketch tooth_plan on xy(2.5 mm) { '''+'\n    '.join(f't{i} = {R(-12.3,12.3,y+2.4,y+5.4)}' for i,y in enumerate(NOT))+''' }
  teeth = extrude(tooth_plan, 2.5 mm)
  // Oś: jeden stalowy kołek 4 x 86 mm przez całą szerokość, bez gwintów w plastiku
  sketch bore_plan on yz(46 mm) { a = circle(d: 4.2 mm, center: [0 mm, 5.7 mm]) }
  bore = cut(bore_plan, depth: 89.3 mm)
  // Mały otwór do wypchnięcia kołka przy naprawie
  sketch eject_plan on yz(-40 mm) { a = circle(d: 1.8 mm, center: [0 mm, 5.7 mm]) }
  eject = cut(eject_plan, depth: 8 mm)
  // Gniazda gumowych nóżek
  sketch foot_plan on xy(0.8 mm) { '''+'\n    '.join(f'f{i} = circle(d: 8.4 mm, center: [{x} mm, {y} mm])' for i,(x,y) in enumerate(FEET))+''' }
  foot_seats = cut(foot_plan, depth: 1 mm)
'''+lab.front(f'xz({-YV} mm)','Travel Stand',4.8,0,3.3,lab.LIGHT)+lab.block('body_bottom',24,'Travel Stand',0,-38,lab.LIGHT,(0,0,0),(0,0,-1),(1,0,0),(0,-1,0))+'''  frame hinge = place(origin: [0, 0, 5.7 mm], z: [1, 0, 0], x: [0, 1, 0])
''')
yf,a,v=geo(TH if TH<60 else 35)
w('rest','part "Oparcie" {\n'+PETG.format('#c96f3b')+f'''  // Płytka z okrągłym końcem na osi
  sketch plan on xy(4.3 mm) {{ a = {R(-31.5,31.5,0,60,1)} }}
  plate = extrude(plan, 7 mm)
  sketch barrel_plan on yz(-31.5 mm) {{ a = circle(d: 11 mm, center: [0 mm, 5.7 mm]) }}
  barrel = extrude(barrel_plan, 63 mm)
  // Okno na rozpórkę
  sketch window_plan on xy(12 mm) {{ a = {R(-12.7,12.7,21.3,62)} }}
  window = cut(window_plan, depth: 9 mm)
  // Kołek 4 mm siedzi tu na wcisk, obraca się razem z oparciem
  sketch bore_plan on yz(32 mm) {{ a = circle(d: 4.02 mm, center: [0 mm, 5.7 mm]) }}
  bore = cut(bore_plan, depth: 64 mm)
  // Otwór na stalowy kołek 3 x 50 mm, z lewej strony ślepy
  sketch pin_plan on yz(32 mm) {{ a = circle(d: 3.05 mm, center: [{PY} mm, {PZ} mm]) }}
  pin = cut(pin_plan, depth: 57.5 mm)
  frame hinge = place(origin: [0, 0, 5.7 mm], z: [1, 0, 0], x: [0, 1, 0])
  frame prop = place(origin: [0, {PY} mm, {PZ} mm], z: [1, 0, 0], x: [0, 1, 0])
  frame seat = place(origin: [83.5 mm, {v+41.6:.3f} mm, {HZ+E+7.25+.04:.3f} mm], z: [-1, 0, 0], x: [0, 1, 0])
''')
w('prop','part "Rozpórka" {\n'+PETG.format('#dcd3c2')+f'''  // Podpiera oparcie od tyłu, okrągła stopka wchodzi w rowek podstawy
  sketch plan on xy(5.6 mm) {{ a = {R(-12.2,12.2,PY,PY+L)} - {R(-6,6,PY+7,PY+L-6,2)} }}
  plate = extrude(plan, 4.4 mm)
  sketch barrel_plan on yz(-12.2 mm) {{ a = circle(d: 7 mm, center: [{PY} mm, {PZ} mm])
    b = circle(d: 4.4 mm, center: [{PY+L} mm, {PZ} mm]) }}
  barrel = extrude(barrel_plan, 24.4 mm)
  sketch pin_plan on yz(13 mm) {{ a = circle(d: 3.25 mm, center: [{PY} mm, {PZ} mm]) }}
  pin = cut(pin_plan, depth: 26 mm)
  frame hinge = place(origin: [0, {PY} mm, {PZ} mm], z: [1, 0, 0], x: [0, 1, 0])
''')
w('pin','part "Kołek stalowy 3 x 50" {\n  material "304 stainless"\n  color "#b9c0c4"\n  bought\n'+f'  sketch plan on yz(-25 mm) {{ a = circle(d: 3 mm, center: [{PY} mm, {PZ} mm]) }}\n  rod = extrude(plan, 50 mm)\n')
w('axle','part "Kołek stalowy 4 x 86, oś oparcia" {\n  material "304 stainless"\n  color "#b9c0c4"\n  bought\n  sketch plan on yz(-43 mm) { a = circle(d: 4 mm, center: [0 mm, 5.7 mm]) }\n  rod = extrude(plan, 86 mm)\n')
w('feet','part "Gumowe nóżki 8 mm" {\n  material "Silicone" (density: 1100 kg/m3)\n  color "#2b3033"\n  bought\n  sketch plan on xy(-0.9 mm) { '+'\n    '.join(f'f{i} = circle(d: 8 mm, center: [{x} mm, {y} mm])' for i,(x,y) in enumerate(FEET))+' }\n  feet = extrude(plan, 1.7 mm)\n')
ph=[] if TH>60 else ['phone','screen','screen_image']+([] if BARE else ['case','case_magnets','glass','glass_glue'])
for p in ph: shutil.copy(katalog('gamepad')+p+'.part.txt',O)
if ph: # ekran w modelu pada ma własny układ, tu dostaje ramkę względem oparcia
    for p in('screen','screen_image'):
        t=open(O+p+'.part.txt').read(); t=t.replace('  frame home = place(origin: [0, 0, 0], z: [0, 0, 1], x: [1, 0, 0])','  frame home = place(origin: [83.5 mm, 0, 0], z: [-1, 0, 0], x: [0, 0, 1])'); open(O+p+'.part.txt','w').write(t)
lab.sticker(O+'qr_label.part.txt',24)
names=['base','rest','prop','pin','axle','feet','qr_label']+ph
r=0 if TH>60 else 90-TH; pa=0 if TH>60 else a
t='partdown 3\nassembly "Składana podstawka podróżna" {\n'+''.join(f'  use {n} = part("{n}.part")\n' for n in names)
t+='  joint j_base = fixed(world, base.home, same_way: true)\n  joint j_feet = fixed(base.home, feet.home, same_way: true)\n  joint j_qr = fixed(base.qr_seat, qr_label.home, same_way: true)\n  joint j_axle = fixed(base.home, axle.home, same_way: true)\n'
t+=f'  // Oparcie składa się płasko w podstawę\n  joint fold = revolute(base.hinge, rest.hinge, limit: 0..80 deg, at: {r:.2f} deg, same_way: true)\n  // Rozpórka ma trzy ustawienia, telefon pochylony o 20, 35 albo 50 stopni\n  joint swing = revolute(rest.prop, prop.hinge, limit: -140..0 deg, at: {pa:.2f} deg, same_way: true)\n  joint j_pin = fixed(rest.home, pin.home, same_way: true)\n'
t+=''.join(f'  joint j_{n} = fixed(rest.seat, {n}.home, same_way: true)\n' for n in ph)
open(O+'main.asm.txt','w').write(t+'  check no_collisions(sweep: [])\n}\n')
if __name__=='__main__': print('kąt',TH,'rowki',[round(y,1) for y in NOT],'rozpórka',round(a,1),'róg telefonu v',round(v,2))
