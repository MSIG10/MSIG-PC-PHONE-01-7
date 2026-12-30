# Pliki trafiają do model-3d/<nazwa>/ w tym repozytorium.
import os,sys
TU=os.path.dirname(os.path.abspath(__file__));MODEL=os.path.dirname(TU);REPO=os.path.dirname(MODEL)
def katalog(n):
    p=os.path.join(MODEL,n);os.makedirs(p,exist_ok=True);return p+os.sep
# Generator modelu: rozsuwany gamepad do telefonu-PC (X w prawo, Z w górę, przód w stronę -Y, jak w rękach)
import shutil,json,sys,re,os
EXTRA=katalog('gamepad-wkladki')
D=katalog('gamepad'); ET=katalog('etui')  # najpierw uruchom etui.py i podstawka_i_dok.py
HF='  frame home = place(origin: [0, 0, 0], z: [0, 0, 1], x: [1, 0, 0])\n}\n'
def w(n,t): open(D+n+'.part.txt','w').write('partdown 3\n'+t+HF)
f=lambda v:f'{round(v,3):g}'
def P(v): return f'{f(v)} mm'
def X(s,x): return x if s>0 else 1-x            # lewa strona to odbicie prawej względem x = 0,5 mm
def pt(s,x,z): return f'[{P(X(s,x))}, {P(z)}]'
def box(s,x0,x1,z0,z1,c=0):
    a,b=sorted((X(s,x0),X(s,x1))); return f'rect({P(b-a)}, {P(z1-z0)}, center: [{P((a+b)/2)}, {P((z0+z1)/2)}]'+(f', corner: {P(c)}' if c else '')+')'
def cir(s,x,z,d): return f'circle(d: {P(d)}, center: {pt(s,x,z)})'
def poly(s,q):
    q=q if s>0 else q[::-1]
    return 'polygon(['+', '.join(pt(s,x,z) for x,z,_ in q)+'], corner: ['+', '.join(P(r) for *_,r in q)+'])'
def sk(name,y,*shapes): # szkic na płaszczyźnie y; bez nazw kształty dostają a0, a1...
    return f'  sketch {name}_plan on xz({P(-y)}) {{ '+'\n    '.join(f'a{i} = {t}' for i,t in enumerate(shapes))+' }\n'
def cut(name,y0,y1,*sh,note=''): return (f'  // {note}\n' if note else '')+sk(name,y0,*sh)+f'  {name} = cut({name}_plan, depth: {P(y1-y0)})\n'
def ext(name,y1,y0,*sh,note=''): # od tyłu (y1) do przodu (y0)
    return (f'  // {note}\n' if note else '')+sk(name,y1,*sh)+f'  {name} = extrude({name}_plan, {P(y1-y0)})\n'
BASE=[(76.2,44.5,2.5),(134,46.5,9),(143,30,14),(142,-46,22),(131,-66,11),(112,-64,8),(103,-45.5,7),(76.2,-44.5,2.5)]
S10=[(84,44.2,3)]+BASE[1:7]+[(84,-44.2,3)]
S22=[(95,38,4),(131,39,8),(140,27,12),(139.5,-45,20),(129,-62,10),(114,-60,7),(106,-44,6),(96,-38,4)]
S31=[(108,22,5),(126,22,6),(132,16,8),(131,-40,12),(125.5,-49,6),(117,-48,5),(111.5,-38,5),(108,-28,5)]
S33=[(113,16,3),(122,16,3),(126,11,4),(125,-36,7),(121.5,-43,2),(118.5,-42,2),(115.5,-34,3),(113,-24,3)]
BO=[(101.5,40),(136,3),(122,-50),(97,-30)]; TOP=[13.5,21,25,17]      # wkręty M2,5 łączące przód z tyłem
STK={1:(113,-15),-1:(115,14)}                  # drążki przesunięte względem siebie
CR,DP=(115,19),(112,-16)                         # środek przycisków A B X Y i krzyżaka
FOUR=[('A',CR[0],CR[1]-9.6),('B',CR[0]+9.6,CR[1]),('X',CR[0]-9.6,CR[1]),('Y',CR[0],CR[1]+9.6)]
EAR={1:[(113,-29),(113,-1)],-1:[(101,14),(129,14)]}
HY,HZ=9.4,41.2                                   # oś spustu
BZ=26                                            # środek szyny
SAND,DARK,ACC,INK='#dcd3c2','#46545c','#c96f3b','#2f3a40'
PR='  made by print(process: "SLS")\n  or made by mold, material "ABS"\n  or made by print(process: "FDM"), material "PETG"\n'
SIDES=((1,'r','prawy'),(-1,'l','lewy'))
usb='a = rect(7.6 mm, 13.2 mm, center: [0 mm, 7.5 mm], corner: 1.6 mm)\n    b = rect(7.6 mm, 13.2 mm, center: [0 mm, -7.5 mm], corner: 1.6 mm)'
for s,n,side in SIDES:
    sx,sz=STK[s]; R=s>0
    snd=(15.4,29.5) if R else (4.8,28.6)
    slits=[17.6,22.2,26.8] if R else [7.5,12.1,16.7,21.3,25.9]
    # ---------------- przód
    t=f'part "Przód, {side} uchwyt" {{\n  material "PA12"\n  color "{SAND}"\n'+PR
    t+=ext('body',3,-9.3,poly(s,BASE),note='Obrys uchwytu widziany od przodu')
    t+='  // Miękka krawędź pod kciuk\n  soft = fillet(edges(body.end, body.sides), 2.5 mm)\n'
    t+=cut('pocket',-7.8,5,box(s,60,86.2,-41.9,41.9),note='Miejsce na koniec telefonu w etui, z luzem 0,3 mm')
    t+=cut('window',-12,-7,box(s,60,83.6,-39.2,39.2,4),note='Warga trzyma brzeg etui i nie zasłania obrazu')
    t+=cut('hollow',-7.1,5,f'offset({poly(s,BASE)}, -2.4 mm) & {box(s,91.7,160,-80,80)}',note='Wnętrze na płytkę i drążek')
    t+=ext('posts',3,-7.3,*[cir(s,x,z,6.4) for x,z in BO],note='Słupki na wkręty M2,5')
    t+=cut('taps',-6,4,*[cir(s,x,z,2.1) for x,z in BO])
    t+=ext('stick_posts',7.75,-7.3,*[cir(s,x,z,4.8) for x,z in EAR[s]],note='Dwa słupki pod płytkę drążka')+cut('stick_taps',0,9,*[cir(s,x,z,1.7) for x,z in EAR[s]])
    t+=cut('sound',-7.8,5,box(s,86,89.2,*snd),note='Komora kieruje dźwięk głośnika telefonu do przodu, w stronę gracza')
    t+=cut('slits',-12,-7,*[f'slot(from: {pt(s,88,z-1)}, to: {pt(s,88,z+1)}, width: 1.7 mm)' for z in slits]+([cir(s,87.9,-17.5,1.7)] if R else []))
    if R:
        t+=cut('mic_room',-7.8,5,box(s,86,89.2,-19.4,-15.6),note='Kanał mikrofonu na dole telefonu')
        t+=f'  // Dwa okna na wtyki USB-C z luzem, żeby wtyki same trafiały w porty\n  sketch plug_plan on yz(95 mm) {{ {usb} }}\n  plug_windows = cut(plug_plan, depth: 12 mm)\n'
        t+=cut('plug_seat',-6.8,5,box(s,88.7,92.7,-14.4,14.4),note='Miejsce na płytkę z wtykami')
        t+='  // Port ładowania na dolnej krawędzi, przewód schodzi w dół\n  sketch port_plan on xy(-30 mm) { a = slot(from: [90.7 mm, -1.57 mm], to: [96.3 mm, -1.57 mm], width: 3.7 mm) }\n  port = cut(port_plan, depth: 30 mm)\n'
    t+=cut('stick_hole',-12,-6.5,cir(s,sx,sz,20.6),note='Otwór drążka')+f'  color stick_hole.wall(a0.rim) "{INK}"\n'
    if R: t+=cut('face_holes',-12,-6.5,*[cir(s,x,z,9.8) for _,x,z in FOUR],note='Cztery przyciski, A na dole, B po prawej, X po lewej, Y na górze')
    else: t+=cut('pad_hole',-12,-6.5,box(s,DP[0]-11.4,DP[0]+11.4,DP[1]-4,DP[1]+4,1)+' + '+box(s,DP[0]-4,DP[0]+4,DP[1]-11.4,DP[1]+11.4,1),note='Krzyżak')
    t+=cut('small_holes',-12,-6.5,box(s,92.75,100.25,28.95,33.05,1.9),cir(s,96,-19,6.9),note='Dwa małe przyciski')
    t+=cut('bumper_seat',-6.3,5,box(s,107.6,132.4,42,60),note='Wycięcie na górny przycisk')
    w(f'front_{n}',t)
    # ---------------- tył
    hol=lambda Q:f'(offset({poly(s,Q)}, -2.4 mm) & {box(s,91.7,160,-80,80)}) - {box(s,105.4,160,25.8,80)}'
    t=f'part "Tył, {side} uchwyt" {{\n  material "PA12"\n  color "{DARK}"\n'+PR
    t+=ext('body',9.8,3,poly(s,BASE),note='Ten sam obrys co z przodu, do pleców telefonu')
    t+='  // Dłoń opiera się na zwężającym się garbie\n'+sk('s10',9.8,poly(s,S10))+sk('s22',22,poly(s,S22))+sk('s31',29.5,poly(s,S31))+sk('s33',32.5,poly(s,S33))+'  hump = loft([s10_plan, s22_plan, s31_plan, s33_plan])\n'
    if R: t+=ext('sleeve',22.8,8,box(s,6,99,11.5,40.5,3),note='Zamknięta prowadnica szyny za telefonem, bliżej górnej krawędzi, żeby plecy oddawały ciepło')
    else: t+=ext('arm',21,8.3,'rect(55 mm, 25 mm, center: [-69.5 mm, 26 mm], corner: 3 mm)',note='Ramię trzyma szynę i omija aparaty')
    t+=cut('pocket',0,7.55,box(s,60,86.2,-41.9,41.9),note='Miejsce na koniec telefonu w etui')
    t+=cut('hollow',2,9.85,hol(BASE),note='Wnętrze na elektronikę')
    t+=sk('h1',9.8,hol(S10))+sk('h2',20.5,hol(S22))+'  hollow_deep = cut(loft: [h1_plan, h2_plan])\n'
    t+=''.join(ext(f'post{i}',TOP[i],3,cir(s,x,z,8),note='' if i else 'Słupki na wkręty M2,5') for i,(x,z) in enumerate(BO))
    t+=cut('screws',0,45,*[cir(s,x,z,2.9) for x,z in BO])+cut('screw_heads',7.5,45,*[cir(s,x,z,5.2) for x,z in BO])
    if not R: t+=cut('notch',TOP[0],45,cir(s,*BO[0],9))
    t+=cut('trig_seat',5.5,45,box(s,107.6,132.4,28,70),note='Wycięcie na spust')
    x0,x1=sorted((X(s,104.6),X(s,134.6)))
    t+=f'  // Oś spustu, stalowy kołek 2,5 mm\n  sketch axle_plan on yz({P(x1)}) {{ a = circle(d: 2.55 mm, center: [{HY} mm, {HZ} mm]) }}\n  axle = cut(axle_plan, depth: {P(x1-x0)})\n'
    t+=cut('sound',0,5.5,box(s,86,89.2,*snd),*([box(s,86,89.2,-19.4,-15.6)] if R else []),note='Komora dźwięku')
    if R:
        t+=f'  // Okna na wtyki USB-C i miejsce na ich płytkę\n  sketch plug_plan on yz(95 mm) {{ {usb} }}\n  plug_windows = cut(plug_plan, depth: 12 mm)\n'
        t+=cut('plug_seat',0,6.8,box(s,88.7,92.7,-14.4,14.4))
        t+=f'  // Kanał szyny 20 x 4 mm z zaokrąglonymi narożami, żeby nie pękał\n  sketch rail_plan on yz(97 mm) {{ a = rect(4.55 mm, 20.6 mm, center: [14.775 mm, {BZ} mm], corner: 0.8 mm) }}\n  rail = cut(rail_plan, depth: 100 mm)\n'
        t+=ext('reel_ribs',12.45,3,box(s,89,102,19.4,21),box(s,89,102,31,32.6),note='Dwa żeberka trzymają bębenek sprężyny')
        t+=''.join(f'  sketch reel{k}_plan on xy({P(z)}) {{ a = slot(from: [98.6 mm, 0 mm], to: [98.6 mm, 6.6 mm], width: 3.2 mm) }}\n  reel{k} = cut(reel{k}_plan, depth: 2 mm)\n' for k,z in((1,21.2),(2,32.8)))
        t+=cut('flex',12.5,20.3,box(s,0,100,BZ-7.9,BZ+7.9),note='Miejsce na taśmę sygnałową za szyną')
        t+=cut('tape',12,13,box(s,30,95,BZ-4.6,BZ+4.6),note='Rowek na taśmę sprężyny')
        t+=cut('pins',12,45,cir(1,10,BZ,3.2),cir(1,22,BZ,3.2),note='Dwie śruby M3 przechodzą przez szczelinę szyny i zatrzymują ją na końcu ruchu')+cut('pin_taps',8.8,13,cir(1,10,BZ,2.6),cir(1,22,BZ,2.6))
        t+=cut('pin_heads',21.8,45,cir(1,10,BZ,6),cir(1,22,BZ,6))
    else:
        t+=cut('camera',7,9.85,'rect(26 mm, 53 mm, center: [-71.4 mm, -11.5 mm], corner: 3 mm)',note='Otwarte miejsce za aparatami i lampą')
        t+=cut('flash',7,45,'circle(d: 13 mm, center: [-74 mm, 9 mm])')
        t+=f'  // Gniazdo aluminiowej szyny, metal kończy się przed antenami telefonu\n  sketch rail_plan on yz(-41 mm) {{ a = rect(4.2 mm, 20.3 mm, center: [14.8 mm, {BZ} mm], corner: 0.7 mm) }}\n  rail = cut(rail_plan, depth: 21.1 mm)\n'
        t+='  // Kanał taśmy sygnałowej do prawego uchwytu\n  sketch flex_plan on yz(-41 mm) { a = rect(1.8 mm, 6.4 mm, center: [17.6 mm, 32.4 mm]) }\n  flex = cut(flex_plan, depth: 58 mm)\n'
        t+=cut('pins',15,45,cir(1,-48.5,BZ,3.3),cir(1,-57,BZ,3.3),note='Dwie śruby M3 wchodzą w nagwintowaną szynę')+cut('pin_heads',19.1,45,cir(1,-48.5,BZ,6),cir(1,-57,BZ,6))
    t+=f'  frame trig = place(origin: [{P(X(s,122))}, {HY} mm, {HZ} mm], z: [1, 0, 0], x: [0, 1, 0])\n  frame slide = place(origin: [0, 0, 0], z: [-1, 0, 0], x: [0, 0, 1])\n'
    if R: t+='  // Telefon leży poziomo, górą w lewo, portami w prawo\n  frame seat = place(origin: [83.5 mm, 0, 0], z: [-1, 0, 0], x: [0, 0, 1])\n'
    w(f'back_{n}',t)
    # ---------------- spust i górny przycisk
    prof=[(6.6,46.2,1),(12,48.6,3),(22,48.4,5),(30.5,43.5,4),(33,37.4,1),(30.4,35.6,1),(24,36.4,3),(12.6,37,1),(6.8,38,1.2)]
    a,b=sorted((X(s,108.2),X(s,131.8)))
    t=f'part "Spust, {side}" {{\n  material "PA12"\n  color "{ACC}"\n'+PR
    t+=f'  // Dźwignia pod palec wskazujący, łagodnie zagięta w dół\n  sketch prof_plan on yz({P(a)}) {{ a = polygon(['+', '.join(f'[{y} mm, {z} mm]' for y,z,_ in prof)+'], corner: ['+', '.join(f'{r} mm' for *_,r in prof)+']) }\n'
    t+=f'  blade = extrude(prof_plan, {P(b-a)})\n  soft = fillet(edges(blade.end + blade.start, blade.sides), 0.8 mm)\n'
    t+=f'  // Wybranie od spodu odchudza spust, w środku jest magnes czujnika\n  sketch scoop_plan on yz({P(b-2.2)}) {{ a = polygon([[13.4 mm, 30 mm], [13.4 mm, 44.4 mm], [21.4 mm, 45 mm], [27.8 mm, 41.2 mm], [28.2 mm, 30 mm]], corner: [0 mm, 1 mm, 3 mm, 2 mm, 0 mm]) }}\n  scoop = cut(scoop_plan, depth: {P(b-a-4.4)})\n'
    t+=f'  // Otwór na kołek 2,5 mm\n  sketch pin_plan on yz({P(b+1)}) {{ a = circle(d: 2.8 mm, center: [{HY} mm, {HZ} mm]) }}\n  pin = cut(pin_plan, depth: {P(b-a+2)})\n'
    t+=f'  frame hinge = place(origin: [{P(X(s,122))}, {HY} mm, {HZ} mm], z: [1, 0, 0], x: [0, 1, 0])\n'
    w(f'trigger_{n}',t)
    t=f'part "Górny przycisk, {side}" {{\n  material "PA12"\n  color "{INK}"\n'+PR
    t+=ext('bar',2.6,-6,box(s,108,132,41,47.6),note='Krótki przycisk nad spustem')+'  soft = fillet(edges(bar.end + bar.start, bar.sides), 1 mm)\n'
    t+=ext('flange',2.4,-5.8,box(s,105.3,133.2,40.4,41.7),note='Kołnierz nie pozwala mu wypaść')
    w(f'bumper_{n}',t)
    # ---------------- płytka z elektroniką
    t=f'part "Płytka, {side} uchwyt" {{\n  material "FR4" (density: 1900 kg/m3)\n  color "#2f6f9f"\n  bought\n  // rough: zarys płytki z układami, bez ścieżek\n'
    t+=ext('board',-3.2,-4.4,f'(offset({poly(s,BASE)}, -3 mm) & {box(s,93.2,160,-62,80)}) - {box(s,104,160,38.8,80)}'+''.join(f' - {cir(s,x,z,7.2)}' for x,z in BO)+''.join(f' - {cir(s,x,z,5.4)}' for x,z in EAR[s])+f' - {box(s,sx-9.4,sx+9.4,sz-11.2,sz+11.2)} - {cir(s,sx,sz,23.4)}')
    if R: t+=ext('switches',-4.35,-5.0,*[cir(s,x,z,6) for _,x,z in FOUR],cir(s,96,-19,4),box(s,94.5,98.5,29.5,32.5))
    else: t+=ext('switches',-4.35,-5.0,*[cir(s,DP[0]+dx,DP[1]+dz,5) for dx,dz in((8,0),(-8,0),(0,8),(0,-8))],cir(s,96,-19,4),box(s,94.5,98.5,29.5,32.5))
    t+='  color switches "#c9ced1"\n'
    if R: t+=ext('chip',-2.2,-3.25,box(s,124.5,131.5,-22,-15))+'  color chip "#22292d"\n'+'  // Gniazdo USB-C do ładowania telefonu podczas gry\n  sketch port_plan on xy(-45.2 mm) { a = slot(from: [90.66 mm, -1.57 mm], to: [96.34 mm, -1.57 mm], width: 3.26 mm) }\n  port = extrude(port_plan, 7.4 mm)\n  sketch mouth_plan on xy(-43 mm) { a = slot(from: [90.66 mm, -1.57 mm], to: [96.34 mm, -1.57 mm], width: 2.6 mm) - rect(6.7 mm, 0.7 mm, center: [93.5 mm, -1.57 mm]) }\n  mouth = cut(mouth_plan, depth: 4 mm)\n  color port "#c9ced1"\n'
    else: t+=ext('chip',-2.2,-3.25,box(s,124.5,129.5,-8,-3))+'  color chip "#22292d"\n'
    w(f'pcb_{n}',t)
    # ---------------- drążek
    t=f'part "Moduł drążka, {side}" {{\n  material "Joystick module" (density: 1500 kg/m3)\n  color "#8a949a"\n  bought\n  // rough: gabaryt pełnowymiarowego modułu 17,8 x 21,3 x 11,2 mm z czujnikami magnetycznymi\n'
    t+=ext('base',9,7.8,box(s,sx-9.6,sx+9.6,sz-11,sz+11,1)+f' + slot(from: {pt(s,*EAR[s][0])}, to: {pt(s,*EAR[s][1])}, width: 5 mm)'+''.join(f' - {cir(s,x,z,2)}' for x,z in EAR[s]))+ext('body',7.85,-3.4,box(s,sx-8.9,sx+8.9,sz-10.65,sz+10.65,1.5))+ext('shield',-2.9,-3.45,cir(s,sx,sz,20))+'  color shield "#22292d"\n'+ext('shaft',-3.3,-12,cir(s,sx,sz,4))
    w(f'stick_{n}',t)
    t=f'part "Grzybek drążka, {side}" {{\n  material "TPU 90A" (density: 1200 kg/m3)\n  color "{INK}"\n  made by mold\n  or made by print(process: "SLS"), material "TPU"\n'
    t+=f'  // Kołnierz zasłania otwór, na górze miękki kielich pod kciuk\n  sketch half on xz({P(0)}) {{ a = polygon([[{P(X(s,sx))}, -20 mm], [{P(X(s,sx)+1)}, -20 mm]]) }}\n' if 0 else ''
    # obrót wokół osi Y przez sx,sz: szkic w płaszczyźnie xy na wysokości sz
    c=X(s,sx)
    pr=[(0,-16.6),(6,-17),(7.6,-17.9),(8.6,-17.4),(8.6,-15.6),(5,-13.8),(4.2,-11.4),(7.4,-8.9),(7.4,-7.9),(0,-7.9)]
    t+=f'  // Kołnierz zasłania otwór, na górze płytki kielich pod kciuk\n  sketch half_plan on xy({P(sz)}) {{ a = polygon(['+', '.join(f'[{P(c+x)}, {P(y)}]' for x,y in pr)+'], corner: [0 mm, 0 mm, 0.5 mm, 0.6 mm, 0.8 mm, 1.5 mm, 1.5 mm, 0.5 mm, 0.3 mm, 0 mm]) }\n'
    t+=f'  cap = revolve(half_plan, axis: y, at: {P(c)})\n'
    t+=cut('bore',-14,-6,cir(s,sx,sz,4.1),note='Wcisk na trzpień modułu')
    w(f'cap_{n}',t)
    t=f'part "Małe przyciski, {side}" {{\n  material "PA12"\n  color "{INK}"\n'+PR
    t+=ext('caps',-7,-9.9,box(s,93,100,29.2,32.8,1.8),cir(s,96,-19,6.4),note='Menu i przycisk domowy' if R else 'Widok i zrzut ekranu')
    t+=ext('flanges',-5.1,-7.02,box(s,93.6,99.4,28,34,1),cir(s,96,-19,6.2))
    ic=[box(s,94.6,98.4,z-.25,z+.25) for z in(30.1,31,31.9)]+[f'{cir(s,96,-19,3.6)} - {cir(s,96,-19,2.4)}'] if R else [f'{box(s,94.4,97.2,30.2,32.2)} - {box(s,94.9,96.7,30.7,31.7)}',box(s,96.9,98.6,29.9,30.4),f'{box(s,94.2,97.8,-20.3,-17.7,.4)} - {box(s,94.8,97.2,-19.7,-18.3)}']
    t+=cut('icons',-10,-9.6,*ic)+f'  color icons.floor "#f4ead8"\n'
    w(f'small_{n}',t)
# ---------------- przyciski A B X Y i krzyżak
t=f'part "Przyciski A B X Y" {{\n  material "PA12"\n  color "{INK}"\n'+PR
t+=ext('caps',-7,-11,*[cir(1,x,z,9.3) for _,x,z in FOUR],note='Wystają 1,7 mm ponad obudowę')
t+='  soft = fillet(edges(caps.end, caps.sides), 0.8 mm)\n'
t+=ext('flanges',-5.1,-7.02,*[cir(1,x,z,9.2)+f' + {box(1,x-1.2,x+1.2,z-5.6,z+5.6)}' for _,x,z in FOUR],note='Skrzydełka zatrzymują przycisk pod obudową')
t+=f'  // Neutralne litery bez znaków towarowych\n  sketch letters_plan on xz(12 mm) {{ '+'\n    '.join(f'l{c.lower()} = text("{c}", height: 4 mm, font: bold, at: [{P(x)}, {P(z-2)}], align: center)' for c,x,z in FOUR)+' }\n  letters = cut(letters_plan, depth: 1.35 mm)\n  color letters.floor "#f4ead8"\n'
w('abxy',t)
x,z=DP
t=f'part "Krzyżak" {{\n  material "PA12"\n  color "{INK}"\n'+PR
t+=ext('cross',-7,-11,box(-1,x-11,x+11,z-3.6,z+3.6,.8)+' + '+box(-1,x-3.6,x+3.6,z-11,z+11,.8),note='Cztery kierunki')
t+=f'  // Zagłębienie pośrodku prowadzi kciuk\n  sketch dish_plan on xy({P(z)}) {{ a = polygon([[{P(X(-1,x))}, -10.2 mm], [{P(X(-1,x)+5)}, -11.3 mm], [{P(X(-1,x))}, -11.3 mm]]) }}\n  dish = cut(dish_plan, axis: y, at: {P(X(-1,x))})\n'
t+=ext('foot',-5.1,-7.02,cir(-1,x,z,17),note='Stopka zatrzymuje krzyżak pod obudową')
w('dpad',t)
# ---------------- wtyki USB-C
t='part "Dwa wtyki USB-C" {\n  material "USB connectors" (density: 2500 kg/m3)\n  color "#2b3033"\n  bought\n  // rough: dwa wtyki na jednej małej płytce, płytka pływa 0,6 mm w każdą stronę\n'
t+='  sketch base_plan on yz(88.9 mm) { a = rect(12.4 mm, 27.6 mm, center: [0 mm, 0 mm], corner: 1 mm) }\n  base = extrude(base_plan, 3 mm)\n'
t+='  sketch grip_plan on yz(83.8 mm) { a = rect(6.4 mm, 12 mm, center: [0 mm, 7.5 mm], corner: 1.4 mm)\n    b = rect(6.4 mm, 12 mm, center: [0 mm, -7.5 mm], corner: 1.4 mm) }\n  grips = extrude(grip_plan, 5.2 mm)\n'
t+='  sketch shell_plan on yz(77.2 mm) { a = slot(from: [0 mm, 4.61 mm], to: [0 mm, 10.39 mm], width: 2.56 mm)\n    b = slot(from: [0 mm, -10.39 mm], to: [0 mm, -4.61 mm], width: 2.56 mm) }\n  shells = extrude(shell_plan, 6.65 mm)\n  color shells "#d5d9db"\n'
w('plugs',t)
# ---------------- mostek
t='part "Szyna aluminiowa" {\n  material "6061-T6"\n  color "#c9ced1"\n  made by saw then machine\n  or made by laser, material "6061-T6"\n'
t+=ext('bar',16.8,12.8,box(1,-62,44,BZ-10,BZ+10,1),note='Zwykły płaskownik 20 x 4 mm, niemagnetyczny')+'  // Ścięte krawędzie robią miejsce na zaokrąglenie w prowadnicy\n  soft = chamfer(edges(bar.start + bar.end, bar.sides), 0.7 mm)\n'
t+=cut('slot_cut',5,20,f'slot(from: [-38 mm, {BZ} mm], to: [34 mm, {BZ} mm], width: 3.4 mm)',note='Długość szczeliny ogranicza ruch: 12 mm na zewnątrz, 48 mm do złożenia')
t+=cut('taps',5,20,cir(1,-48.5,BZ,2.5),cir(1,-57,BZ,2.5),cir(1,40,BZ,2.5),note='Gwinty M3')
w('rail',t)
t='part "Sprężyna o stałej sile" {\n  material "301 stainless" (density: 7900 kg/m3)\n  color "#9aa5ab"\n  bought\n  // rough: zwinięta taśma 8 mm, siła około 10 N, grubość taśmy pokazana z zapasem\n'
t+=f'  sketch reel_plan on xy({P(BZ-4)}) {{ a = circle(d: 12 mm, center: [98.6 mm, 6.6 mm]) - circle(d: 7 mm, center: [98.6 mm, 6.6 mm]) }}\n  reel = extrude(reel_plan, 8 mm)\n'
t+=ext('tape',12.6,12.35,box(1,36.6,98.6,BZ-4,BZ+4))
w('spring',t)
t='part "Bębenek sprężyny" {\n  material "PA12"\n  color "#dcd3c2"\n'+PR+f'  // Obraca się na kołku 3 mm\n  sketch plan on xy({P(BZ-4.5)}) {{ a = circle(d: 6.8 mm, center: [98.6 mm, 6.6 mm]) - circle(d: 3.2 mm, center: [98.6 mm, 6.6 mm]) }}\n  drum = extrude(plan, 9 mm)\n'
w('drum',t)
# ---------------- śruby i kołki
for s,n,side in SIDES:
    t=f'part "Wkręty M2,5 i kołki, {side}" {{\n  material "304 stainless"\n  color "#b9c0c4"\n  bought\n'
    t+=ext('heads',9.4,7.55,*[cir(s,x,z,4.6) for x,z in BO])+ext('rods',7.6,-2.4,*[cir(s,x,z,2.1) for x,z in BO])
    a,b=sorted((X(s,105.6),X(s,134.4)))
    t+=f'  // Oś spustu\n  sketch axle_plan on yz({P(a)}) {{ a = circle(d: 2.5 mm, center: [{HY} mm, {HZ} mm]) }}\n  axle = extrude(axle_plan, {P(b-a)})\n'
    if s>0: t+=f'  // Kołek bębenka\n  sketch reel_plan on xy(19.6 mm) {{ a = circle(d: 3 mm, center: [98.6 mm, 6.6 mm]) }}\n  reel_pin = extrude(reel_plan, 12.8 mm)\n'
    w(f'screws_{n}',t)
t='part "Śruby M3 prowadnicy" {\n  material "304 stainless"\n  color "#b9c0c4"\n  bought\n'+ext('heads',23,21.85,cir(1,10,BZ,5.6),cir(1,22,BZ,5.6))+ext('rods',21.9,9,cir(1,10,BZ,2.6),cir(1,22,BZ,2.6))
w('screws_rail',t)
t='part "Śruby M3 szyny" {\n  material "304 stainless"\n  color "#b9c0c4"\n  bought\n'+ext('heads',20.8,19.15,cir(1,-48.5,BZ,5.6),cir(1,-57,BZ,5.6))+ext('rods',19.2,13.2,cir(1,-48.5,BZ,2.5),cir(1,-57,BZ,2.5))
w('screws_arm',t)
# ---------------- miękkie wkładki dla telefonu bez etui: końce tego samego kształtu co etui
case=open(ET+'case.part.txt').read()
for n,ti,keep,drop in(('insert_ports','Wkładka od strony portów','rect(120 mm, 200 mm, center: [0, 108.2 mm])',('top_sound',)),('insert_top','Wkładka od strony aparatów','rect(120 mm, 200 mm, center: [0, 60.8 mm])',('bottom','grooves'))):
    c=case.replace('part "Etui"',f'part "{ti}"')
    lines=c.split('\n'); out=[]; skip=False
    gone=('rim','rim_soft','relief_right','relief_left','power_window','power_thumb','slider_window','slider_thumb','volume_pocket','volume_pads','magnet_seat','grooves')+drop
    # usuwa cechy potrzebne tylko całemu etui, razem z ich szkicami
    txt='\n'.join(lines)
    for g in dict.fromkeys(gone):
        q=re.search(r'\n  '+g+r' = \w+\((?:edges\([^)]*\)|(\w+)_plan)[^\n]*',txt); assert q,g
        pl=q.group(1); txt=txt.replace(q.group(0),'')
        if pl: txt=re.sub(r'\n  sketch '+pl+r'_plan on [^{]*\{.*?\}(?=\n)','',txt,flags=re.S)
    txt=re.sub(r'\n  //[^\n]*','',txt)
    txt=txt.replace('\n  frame home',f'\n  // Zostaje sam koniec długości 10 mm, wsuwa się w uchwyt i trzyma goły telefon\n  sketch keep_plan on xz(-20 mm) {{ a = {keep} }}\n  keep = cut(keep_plan, depth: -40 mm)\n  frame home'.replace('-20 mm) {','20 mm) {').replace('-40 mm','40 mm'))
    open(EXTRA+n+'.part.txt','w').write(txt)
# ---------------- telefon w etui, ekran w poziomie
for p in('case','case_magnets','glass','glass_glue'): shutil.copy(ET+p+'.part.txt',D)
src=open(katalog('dok')+'phone.part.txt').read(); assert 'mass 316 g' in src
open(D+'phone.part.txt','w').write(src.replace('mass 316 g','mass 318 g'))
R0='rect(161.4 mm, 74.4 mm, center: [0, 0], corner: 5.2 mm)'
t=f'''part "Ekran telefonu w poziomie" {{
  material "Glass and OLED" (density: 2500 kg/m3)
  color "#22292d"
  mass 51 g
  bought
  // rough: panel telefonu, obraz to przykładowa biblioteka gier
  sketch plan on xz(4.8 mm) {{ a = rect(164.2 mm, 77.2 mm, center: [0, 0], corner: 6.6 mm) }}
  glass = extrude(plan, 1.4 mm)
'''
def layer(name,h,col,*sh):
    return f'  sketch {name}_plan on xz(6.84 mm) {{ '+'\n    '.join(f'a{i} = {q}' for i,q in enumerate(sh))+f' }}\n  {name} = extrude({name}_plan, {h} mm)\n  color {name}.end "{col}"\n'
cam='circle(d: 4.2 mm, center: [-73.5 mm, 0])'
hero='rect(96 mm, 40 mm, center: [-22 mm, 9 mm], corner: 3 mm)'
w('screen',t)
t='''part "Obraz widoczny przez szkło" {
  material "Glass and OLED" (density: 2500 kg/m3)
  color "#22292d"
  mass 0.01 g
  bought
  // rough: tylko rysunek przykładowej biblioteki gier, w rzeczywistości obraz świeci spod przezroczystego szkła
'''
t+=layer('back',.03,'#16222b',f'{R0} - {cam}')
t+=layer('sky',.04,'#e9a766',hero)+layer('sun',.05,'#f7dfa8','circle(d: 15 mm, center: [-4 mm, 13 mm])')
t+=layer('far',.06,'#a8573f',f'{hero} & polygon([[-80 mm, -20 mm], [-80 mm, 2 mm], [-58 mm, 14 mm], [-44 mm, 4 mm], [-28 mm, 17 mm], [-10 mm, 3 mm], [4 mm, 10 mm], [18 mm, 1 mm], [40 mm, 9 mm], [40 mm, -20 mm]])')
t+=layer('near',.07,'#4b3340',f'{hero} & polygon([[-80 mm, -20 mm], [-80 mm, -4 mm], [-52 mm, 2 mm], [-30 mm, -5 mm], [-6 mm, 0 mm], [14 mm, -6 mm], [40 mm, -1 mm], [40 mm, -20 mm]])')
t+=layer('tiles_a',.04,'#2f6f9f','rect(36 mm, 18.5 mm, center: [50 mm, 19.75 mm], corner: 2.5 mm)')
t+=layer('tiles_b',.04,'#3f8a73','rect(36 mm, 18.5 mm, center: [50 mm, -1.75 mm], corner: 2.5 mm)')
t+=layer('tiles_c',.04,'#7a5a9a','rect(30 mm, 13 mm, center: [-55 mm, -20.5 mm], corner: 2 mm)')
t+=layer('tiles_d',.04,'#b85a4a','rect(30 mm, 13 mm, center: [-22 mm, -20.5 mm], corner: 2 mm)')
t+=layer('tiles_e',.04,'#b88a3a','rect(30 mm, 13 mm, center: [11 mm, -20.5 mm], corner: 2 mm)')
t+=layer('shapes',.06,'#f4ead8','circle(d: 7 mm, center: [50 mm, 19.75 mm]) - circle(d: 3.6 mm, center: [50 mm, 19.75 mm])','polygon([[46.6 mm, -5 mm], [53.4 mm, -5 mm], [50 mm, 1.4 mm]])','rect(5 mm, 5 mm, center: [-55 mm, -20.5 mm], turn: 45 deg)','ngon(6, across: 5.4 mm, center: [-22 mm, -20.5 mm])' if 0 else 'circle(d: 5.4 mm, center: [-22 mm, -20.5 mm])','rect(7 mm, 1.8 mm, center: [11 mm, -20.5 mm]) + rect(1.8 mm, 7 mm, center: [11 mm, -20.5 mm])')
t+=layer('words',.08,'#f4ead8','text("Biblioteka gier", height: 3.2 mm, font: bold, at: [-68 mm, 31.2 mm])','text("08:05", height: 3.2 mm, font: bold, at: [56 mm, 31.2 mm])','text("Kanion", height: 4.4 mm, font: bold, at: [-65 mm, -6.5 mm])','text("A  Graj    B  Wstecz", height: 3 mm, font: bold, at: [27 mm, -34 mm])')
w('screen_image',t)
PARTS=sys.argv[1] if len(sys.argv)>1 else 'case'
left='front_l trigger_l bumper_l pcb_l stick_l cap_l small_l dpad rail screws_arm screws_l'.split()
right='front_r bumper_r pcb_r stick_r cap_r small_r abxy plugs drum screws_rail screws_r'.split()
ph=['phone','case','case_magnets','glass','glass_glue']
allp=['back_r','back_l']+left+right+['trigger_r','spring','screen','screen_image']+ph
a='partdown 3\nassembly "Rozsuwany gamepad do telefonu-PC" {\n'+''.join(f'  use {p} = part("{p}.part")\n' for p in allp)
a+='  joint base = fixed(world, back_r.home, same_way: true)\n  // Lewy uchwyt odsuwa się o 12 mm, żeby wyjąć telefon\n  joint slide = prismatic(back_r.slide, back_l.slide, limit: 0..12 mm, same_way: true)\n'
a+=''.join(f'  joint j_{p} = fixed(back_l.home, {p}.home, same_way: true)\n' for p in left if p!='trigger_l')
a+=''.join(f'  joint j_{p} = fixed(back_r.home, {p}.home, same_way: true)\n' for p in right+['spring','screen','screen_image'])
a+='  // Spusty wchodzą o 16 stopni\n  joint press_r = revolute(back_r.trig, trigger_r.hinge, limit: -16..0 deg, same_way: true)\n  joint press_l = revolute(back_l.trig, trigger_l.hinge, limit: -16..0 deg, same_way: true)\n'
a+=''.join(f'  joint j_{p} = fixed(back_r.seat, {p}.home, same_way: true)\n' for p in ph)
a+='  check no_collisions(sweep: [])\n}\n'
open(D+'main.asm.txt','w').write(a)

