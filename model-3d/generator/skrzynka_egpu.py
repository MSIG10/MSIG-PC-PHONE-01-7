# Generator: osobna skrzynka eGPU, wersja 2. Karta stoi z lewej, zasilacz SFX obok niej z tyłu po prawej, podniesiony o 12 mm. Pod nim leży płytka eGPU z wejściem USB-C.
# X w prawo (patrząc od przodu), przód w stronę -Y, Z w górę. Początek układu pośrodku podstawy, na jej spodzie.
# Pliki trafiają do model-3d/<nazwa>/ w tym repozytorium.
import os,sys
TU=os.path.dirname(os.path.abspath(__file__));MODEL=os.path.dirname(TU);REPO=os.path.dirname(MODEL)
def katalog(n):
    p=os.path.join(MODEL,n);os.makedirs(p,exist_ok=True);return p+os.sep
import math,os,sys
import lab
from gniazda import F,MET,GOLD,BLK
O=katalog('skrzynka-egpu')
OX,OY=-65,90.5
HF=f'  frame home = place(origin: [{OX} mm, {OY} mm, 0], z: [0, 0, 1], x: [1, 0, 0])\n}}\n'
def w(n,t): open(O+n+'.part.txt','w').write('partdown 3\n'+t+HF)
g=lambda v:f'{round(v,3):g} mm'
def R(a,b,c,d,r=0): return f'rect({g(b-a)}, {g(d-c)}, center: [{g((a+b)/2)}, {g((c+d)/2)}]'+(f', corner: {g(r)}' if r else '')+')'
def C(x,y,d): return f'circle(d: {g(d)}, center: [{g(x)}, {g(y)}])'
def S(x0,y0,x1,y1,wd): return f'slot(from: [{g(x0)}, {g(y0)}], to: [{g(x1)}, {g(y1)}], width: {g(wd)})'
def sk(n,pl,*sh): return f'  sketch {n}_plan on {pl} {{ '+'\n    '.join(f'a{i} = {q}' for i,q in enumerate(sh))+' }\n'
def ext(n,pl,h,*sh,note=''): return (f'  // {note}\n' if note else '')+sk(n,pl,*sh)+f'  {n} = extrude({n}_plan, {g(h)})\n'
def cut(n,pl,h,*sh,note=''): return (f'  // {note}\n' if note else '')+sk(n,pl,*sh)+f'  {n} = cut({n}_plan, depth: {g(h)})\n'
XY=lambda z:f'xy({g(z)})'; YZ=lambda x:f'yz({g(x)})'; XZ=lambda y:f'xz({g(-y)})'
X0,X1,Y0,Y1,H,B,T=-130,0,-56,237,174,3,3      # obrys, wysokość, grubość stalowej podstawy i ścianki
CREAM,DARK,ACC='#d8cfbd','#3a444a','#d9662f'   # pomarańczowy z podstawy stacji mini PC
REAR='  frame rear_face = place(origin: [0 mm, 237 mm, 0 mm], z: [0, 1, 0], x: [-1, 0, 0])\n'
BOS=[(X0+6,-43),(-70,-50),(-6,-43),(X0+5.5,75),(-5.5,75),(X0+5.5,205),(-5.5,126),(-5.5,228)]    # śruby M3 od spodu
def box(e): return f'polygon([[{X0+e} mm, {Y0+e} mm], [{X1-e} mm, {Y0+e} mm], [{X1-e} mm, {Y1-e} mm], [{X0+e} mm, {Y1-e} mm]], corner: [{10-e} mm, {10-e} mm, {4-e} mm, {4-e} mm])'   # z przodu łagodne rogi, z tyłu ciaśniejsze, bo zasilacz stoi w rogu
# ---------------- podstawa
t=f'part "Stalowa podstawa 3 mm" {{\n  material "Mild steel" (density: 7850 kg/m3)\n  color "{ACC}"\n  made by laser\n'
t+=ext('plate',XY(0),B,box(0),note='Malowana proszkowo, w kolorze podstawy stacji mini PC. Dno, obciążenie i masa elektryczna w jednym')
t+=f'  screws = hole(plate.bottom, at: [{", ".join(f"[{g(x)}, {g(-y)}]" for x,y in BOS)}], d: 3.4 mm, depth: 3 mm, countersink_d: 6.4 mm)\n'
BP=[(-75.5,20),(-19.5,20),(-75.5,228),(-19.5,228)]
RS=[(-9.25,150),(-9.25,208)]   # dwie śruby listwy pod zasilaczem
t+=cut('board_taps',XY(4),5,*[C(x,y,2.5) for x,y in BP],note='Gwinty M3 pod słupki płytki eGPU')
t+=f'  rail_screws = hole(plate.bottom, at: [{", ".join(f"[{g(x)}, {g(-y)}]" for x,y in RS)}], d: 3.4 mm, depth: 3 mm, countersink_d: 6.4 mm)\n'
w('base',t)
w('standoffs','part "Słupki M3 x 5 pod płytkę eGPU" {\n  material "Brass"\n  color "#c9a85a"\n  bought\n'+ext('posts',XY(B),5,*[C(x,y,5.5) for x,y in BP]))
FT=[(X0+12,Y0+15),(X1-12,Y0+15),(X0+12,Y1-15),(X1-12,Y1-15)]
w('feet','part "Gumowe nóżki" {\n  material "Silicone" (density: 1100 kg/m3)\n  color "#2b3033"\n  bought\n'+ext('feet',XY(-4),4,*[C(x,y,14) for x,y in FT]))
UP,UX=12,-35.75   # o tyle wyżej stoi zasilacz; środek wejścia USB-C, dokładnie pod nim
# ---------------- obudowa
t=f'part "Obudowa skrzynki eGPU" {{\n  material "PC"\n  color "{CREAM}"\n  made by print(process: "FDM")\n  or made by laser then bend, material "5052-H32"\n'
t+=ext('shell',XY(B),H-B,box(0),note='Jeden kremowy klosz na kartę i zasilacz')+'  soft = fillet(edges(shell.top, shell.sides), 3 mm)\n'
t+=cut('room',XY(H-T),H-T-B+1,box(T),note='Miejsce na kartę do ok. 285 x 125 x 50 mm i ok. 5 mm powietrza przed wentylatorami')
t+=cut('panel_window',YZ(X0+10),20,R(-34,215,16,160,4),note='Lewy bok otwarty, zakrywa go zdejmowana kratka')+cut('panel_seat',YZ(X0+1.6),5,R(-43,224,9,165,6))
PS=[(-38.5,12.5),(219.5,12.5),(-38.5,161.5),(219.5,161.5)]
t+=ext('panel_posts',YZ(X0+1.6),6,*[C(y,z,8) for y,z in PS])+cut('panel_taps',YZ(X0+9),12,*[C(y,z,2.6) for y,z in PS])
t+=ext('bosses',XY(B),13,*[C(x,y,8) for x,y in BOS],note='Słupki na śruby M3 podstawy')+cut('taps',XY(B+12),13,*[C(x,y,2.6) for x,y in BOS])
t+=cut('roof',XY(H+1),6,*[S(-120,y,-80,y,5) for y in range(-36,224,8)],note='Ciepłe powietrze z karty wychodzi górą')
t+=cut('side_vents',YZ(5),12,*[S(y,z0,y,z1,5) for z0,z1 in((38,70),(82,114)) for y in range(143,230,8)],note='Własny wlot powietrza zasilacza, z dala od karty')
t+=cut('bracket_window',XZ(230),10,R(-118,-71.4,13,136,1.5),note='Tył karty z wyjściami na monitory')+cut('rear_vents',XZ(230),10,*[S(x,148,x,162,5) for x in range(-120,-75,8)])
t+=cut('usb_in',XZ(230),10,R(UX-4.9,UX+4.9,9.2,13.2,1.9),note='Jedno wejście pod zasilaczem: przewód z doku albo ze stacji mini PC')+cut('usb_pocket',XZ(Y1-2.2),6,R(UX-7.2,UX+7.2,7.1,15.3,2.4),note='Zagłębienie 2,2 mm na obudowę wtyczki. Gniazdo gotowej płytki nie sięga przez całą ściankę, a wtyczka musi wejść do końca')
t+=cut('psu_window',XZ(230),10,R(-63.5,-8,14+UP,119+UP,2),*[C(x,z+UP,3.6) for x,z in((-61.5,8.2),(-10,8.2),(-61.5,125),(-10,125))],note='Zasilacz ma własne gniazdo sieciowe i sam wychodzi na tył')
t+=cut('button_hole',XZ(Y0-8),12,C(-16,20,8.8),C(-16,12,2.2),note='Włącznik i dioda, jak w stacji mini PC')
t+=f'  sketch power_plan on xz({g(-Y0)}) {{ a = text("POWER", height: 3 mm, font: bold, at: [-16 mm, 27.5 mm], align: center) }}\n  power_name = cut(power_plan, depth: 0.4 mm)\n  color power_name.floor "{lab.INK}"\n'
t+=lab.logo(f'xz({g(-Y0)})','eGPU Dock',X0+13,8,lab.INK,h=4)
t+=REAR+f'  // Podpisy, czyta się je od tyłu\n  sketch names_plan on rear_face {{ a = text("MONITOR", height: 3 mm, font: bold, at: [94.7 mm, 139 mm], align: center)\n    b = text("eGPU", height: 3 mm, font: bold, at: [{-UX} mm, 16.6 mm], align: center) }}\n  names = cut(names_plan, depth: 0.4 mm)\n  color names.floor "{lab.INK}"\n'
t+=lab.block('rear_face',19,'eGPU Dock',36,153.5,lab.INK,(0,237,0),(0,1,0),(-1,0,0),(0,0,1))
lab.sticker(O+'qr_label.part.txt',19)
w('body',t)
t=f'part "Kratka boczna" {{\n  material "Mild steel" (density: 7850 kg/m3)\n  color "{DARK}"\n  made by laser\n'+ext('sheet',YZ(X0),1.5,R(-42.5,223.5,9.5,164.5,5.5),note='Blacha 1,5 mm, cztery śruby. Po zdjęciu wymienia się kartę')
t+=cut('slots',YZ(X0+2),3,*[S(y,z0,y,z1,4.6) for z0,z1 in((24,62),(70,108),(116,150)) for y in range(-28,212,8)],note='Ok. 45 procent powierzchni jest otwarte')
t+=cut('holes',YZ(X0+2),3,*[C(y,z,3.2) for y,z in PS])
w('panel',t)
# ---------------- karta, płytka eGPU, zasilacz
cx0,cx1=-118,-73; cy0,cy1=-48,232; cz0,cz1=22,137
t=f'part "Karta graficzna, gabaryt Arc B580" {{\n  material "Electronics" (density: 540 kg/m3)\n  color "#23292d"\n  mass 786 g\n  bought\n  // rough: 280 x 115 x 45 mm, dwa sloty, jedno zasilanie 8-pin. Położenie wtyków założone\n'
t+=ext('cooler',YZ(cx0),42,R(cy0,cy1-1,cz0+2,cz1,6))+'  soft = fillet(edges(cooler.start, cooler.sides), 2 mm)\n'+ext('back',YZ(cx1-3.1),3.1,R(cy0+4,cy1-1,cz0,cz1-1,3))+'  color back "#3a444a"\n'
FY=(20,128)
t+=cut('fan_wells',YZ(cx0+9),12,*[C(y,80,94) for y in FY])+ext('hubs',YZ(cx0+3),7,*[C(y,80,34) for y in FY])
bl=[]
for y in FY:
    for k in range(9):
        a=math.radians(k*40); b=a+.5
        p=[(y+16*math.cos(a),80+16*math.sin(a)),(y+45*math.cos(b),80+45*math.sin(b)),(y+45*math.cos(b+.33),80+45*math.sin(b+.33)),(y+16*math.cos(a+.45),80+16*math.sin(a+.45))]
        bl.append('polygon(['+', '.join(f'[{u:.2f} mm, {v:.2f} mm]' for u,v in p)+'])')
t+=ext('blades',YZ(cx0+4.5),5,*bl)+'  color blades "#5c6870"\n  color hubs "#5c6870"\n'
t+=ext('fingers',YZ(-75.8),1.6,R(92,173,13,24))+'  color fingers "#e8cf7a"\n'+ext('power',YZ(-92),16,R(24,46,cz1-1,cz1+7))+'  color power "#0f1214"\n'
t+=ext('bracket',XZ(233.4),2.6,R(-116,-73.2,14,134,1),note='Blaszka z wyjściami obrazu')+f'  color bracket "{MET}"\n'
t+=cut('bracket_vents',XZ(231),4,*[S(-110,z,-97,z,3.4) for z in range(24,128,6)],note='Otwory wylotowe w drugim slocie')+''.join(f'  color bracket_vents.{q} "{BLK}"\n' for q in('start','walls'))
Gp=F('+Y',234.6)
for k,z in enumerate((42,64,86)): t+=Gp.dp(f'dp{k+1}',-84.5,z)
t+=Gp.hdmi('hdmi',-84.5,108,up=True)
w('gpu',t)
t='part "Płytka eGPU, klasa ADT-Link UT3G" {\n  material "Electronics" (density: 2200 kg/m3)\n  color "#2f6f9f"\n  mass 120 g\n  bought\n  // rough: 220 x 65 mm, ASM2464PD, wejście USB4 40 Gb/s, gniazdo x16 pracuje jako PCIe 4.0 x4. Położenie złączy i otworów założone, do sprawdzenia na prawdziwej płytce\n'
t+=ext('board',XY(8),1.6,R(-80,-15,13.5,233.5)+''.join(f' - {C(x,y,3.2)}' for x,y in BP))
t+=ext('slot',XY(9.5),11,R(-79,-71.6,88,177)+' - '+R(-76.2,-73.8,91,174))+'  color slot "#22292d"\n'+F('+Y',234.6).usb_c('usb',UX,11.2)+ext('chip',XY(9.5),1.2,R(UX-6,UX+6,196,208))+ext('sink',XY(10.7),2.8,R(UX-10,UX+10,192,212))+ext('power',XY(9.5),12,R(-31,-21,40,92),note='Gniazdo ATX 24 pin w wolnym miejscu przed zasilaczem')+'  color power "#f4ead8"\n  color chip "#22292d"\n  color sink "#8a949a"\n'
w('egpu_board',t)
w('rail','part "Listwa pod zasilacz" {\n  material "PETG"\n  color "#b7a78f"\n  made by print(process: "FDM")\n'+ext('bar',XY(B),13.2,R(-13.5,-5,138,220,1.5),note='Podpiera zasilacz 12 mm wyżej, obok płytki eGPU. Dwie śruby M3 od spodu, resztę trzymają cztery śruby z tyłu')+cut('taps',XY(B+11),12,*[C(x,y,2.6) for x,y in RS]))
PX0,PX1,PZ0,PZ1=-67.5,-4,4.2+UP,129.2+UP
t='part "Gotowy zasilacz SFX 450 W" {\n  material "Power supply" (density: 1500 kg/m3)\n  color "#2b3033"\n  mass 1200 g\n  bought\n  // rough: standard SFX 125 x 100 x 63,5 mm postawiony na boku, z certyfikatem i własnym gniazdem sieciowym\n'
t+=ext('box',YZ(PX0),63.5,R(133.6,233.6,PZ0,PZ1,2))+cut('fan_well',YZ(PX1+2),8,C(183.6,66.7+UP,92))+ext('grille',YZ(PX1-4.5),4.4,*[f'{C(183.6,66.7+UP,d)} - {C(183.6,66.7+UP,d-3)}' for d in(88,66,44,22)],R(137.6,229.6,65.3+UP,68.1+UP),R(182.2,185,20.7+UP,112.7+UP))+'  color grille "#8a949a"\n'
Ps=F('+Y',236.4); t+=Ps.c14('socket',-46.5,98+UP)+Ps.rocker('switch',-19,98+UP)
t+=ext('exhaust',XZ(234.4),1,*[S(-58,z+UP,-14,z+UP,3.4) for z in range(20,80,7)])+'  color exhaust "#0f1214"\n'
w('psu',t)
w('button',f'part "Włącznik i dioda" {{\n  material "PC"\n  color "{ACC}"\n  bought\n'+ext('cap',XZ(Y0+6),8,C(-16,20,8.2))+ext('led',XZ(Y0+6),6.4,C(-16,12,2))+'  color led "#f4ead8"\n')
P=['base','body','panel','gpu','egpu_board','psu','rail','standoffs','button','feet']
a='partdown 3\nassembly "Osobna skrzynka eGPU" {\n'+''.join(f'  use {p} = part("{p}.part")\n' for p in P+['qr_label'])+'  joint start = fixed(world, base.home, same_way: true)\n'+''.join(f'  joint j_{p} = fixed(base.home, {p}.home, same_way: true)\n' for p in P[1:])+'  joint j_qr = fixed(body.qr_seat, qr_label.home, same_way: true)\n  check no_collisions(sweep: [])\n}\n'
open(O+'main.asm.txt','w').write(a)
