# Pliki trafiają do model-3d/<nazwa>/ w tym repozytorium.
import os,sys
TU=os.path.dirname(os.path.abspath(__file__));MODEL=os.path.dirname(TU);REPO=os.path.dirname(MODEL)
def katalog(n):
    p=os.path.join(MODEL,n);os.makedirs(p,exist_ok=True);return p+os.sep
import lab
D=katalog('etui');T=katalog('telefon')
# Części telefonu bierze z modelu telefonu (najpierw uruchom telefon.py)
import shutil
for p in 'chassis insert display back ring camera camera_wide flash_window power_key finger volume_key privacy_slider'.split(): shutil.copy(T+p+'.part.txt',D)
HF='  frame home = place(origin: [0, 0, 0], z: [0, 0, 1], x: [1, 0, 0])\n}\n'
def w(n,t): open(D+n+'.part.txt','w').write('partdown 3\n'+t+HF)
def rr(a,b,c): return f'rect({a} mm, {b} mm, center: [0, 83.5 mm], corner: {c} mm)'
# Nazwa i kod QR znakowane laserem pod pierścieniem magnesów, plecki zostają gładkie
_t,(_qx,_qy),_,_=lab.words(20,'Case',0,15.5)
_o,_,_=lab.runs(lab.URL,20,_qx,_qy,dark=False,fr=0)
MARK=('  // Nazwa i kod QR, jak na wzorze MSIG\n  frame back_face = place(origin: [0, 7.25 mm, 0], z: [0, 1, 0], x: [-1, 0, 0])\n  sketch mark_plan on back_face { '+'\n    '.join(f'w{i} = {e}' for i,e in enumerate(_t))
 +' }\n  mark = cut(mark_plan, depth: 0.2 mm)\n  color mark.floor "'+lab.LIGHT+'"\n  sketch qr_plan on back_face { '+'\n    '.join(f'q{i} = {e}' for i,e in enumerate(_o))+' }\n  qr = cut(qr_plan, depth: 0.05 mm)\n  color qr.floor "'+lab.LIGHT+'"\n')
w('case','''part "Etui" {
  material "TPU 90A" (density: 1200 kg/m3, modulus: 30 MPa, yield: 30 MPa)
  color "#3f6f8c"
  made by mold
  or made by print(process: "FDM"), material "TPU"
  // Boki i góra 1,5 mm, dół 2,5 mm, rogi bez wystających zderzaków
  sketch plan on xz(-7.25 mm) { outline = rect(83.2 mm, 171.2 mm, center: [0, 83 mm], corner: 6.5 mm) }
  body = extrude(plan, 14.75 mm)
  soft = fillet(edges(body.start + body.end, body.sides), 1 mm)
  // Ranka wokół aparatów wystaje 0,65 mm ponad ich osłonę
  sketch rim_plan on xz(-9.05 mm) { a = slot(from: [-24 mm, 153 mm], to: [-12.25 mm, 153 mm], width: 24.6 mm) }
  rim = extrude(rim_plan, 2.3 mm)
  rim_soft = fillet(edges(rim.start, rim.sides), 0.8 mm)
  // Miejsce na telefon, plecki mają 1 mm
  sketch inner_plan on xz(6.35 mm) { a = '''+rr(80.2,167.2,8.1)+''' }
  inner = cut(inner_plan, depth: 12.6 mm)
  // Ekran odsłonięty, krawędź etui wystaje 1,2 mm przed szybę
  sketch screen_plan on xz(8 mm) { a = '''+rr(77.4,164.4,6.7)+''' }
  screen = cut(screen_plan, depth: 2 mm)
  // Dół osłonięty na całej długości, otwory mieszczą dwie wtyczki USB-C do 12,8 x 6,9 mm naraz
  sketch bottom_plan on xy(0 mm) { right = rect(13.2 mm, 7.4 mm, center: [7.5 mm, 0], corner: 2 mm)
    left = rect(13.2 mm, 7.4 mm, center: [-7.5 mm, 0], corner: 2 mm) + slot(from: [-16.6 mm, 0 mm], to: [-13 mm, 0 mm], width: 2.6 mm)
    sound = slot(from: [17 mm, 0 mm], to: [27.1 mm, 0 mm], width: 3.2 mm) }
  bottom = cut(bottom_plan, depth: 6 mm)
  // Rowki od środka zmiękczają dolną ściankę przy uderzeniu
  sketch groove_plan on xy(0 mm) { a = rect(2 mm, 10.8 mm, center: [-30 mm, 0]) + rect(2 mm, 10.8 mm, center: [-26 mm, 0]) + rect(2 mm, 10.8 mm, center: [-22 mm, 0]) + rect(2 mm, 10.8 mm, center: [-18 mm, 0]) + rect(2 mm, 10.8 mm, center: [-14 mm, 0]) + rect(2 mm, 10.8 mm, center: [-10 mm, 0]) + rect(2 mm, 10.8 mm, center: [-6 mm, 0]) + rect(2 mm, 10.8 mm, center: [-2 mm, 0]) + rect(2 mm, 10.8 mm, center: [2 mm, 0]) + rect(2 mm, 10.8 mm, center: [6 mm, 0]) + rect(2 mm, 10.8 mm, center: [10 mm, 0]) + rect(2 mm, 10.8 mm, center: [14 mm, 0]) + rect(2 mm, 10.8 mm, center: [18 mm, 0]) + rect(2 mm, 10.8 mm, center: [22 mm, 0]) + rect(2 mm, 10.8 mm, center: [26 mm, 0]) + rect(2 mm, 10.8 mm, center: [30 mm, 0]) }
  grooves = cut(groove_plan, depth: 1.35 mm)
  // Ulga 0,5 mm od środka boków: uderzenie płasko w bok idzie przez końce, z dala od przerw antenowych zostają cienkie żeberka
  sketch relief_right_plan on xz(6.35 mm) { a = (rect(4 mm, 69 mm, center: [38.6 mm, 54.5 mm]) + rect(4 mm, 31.5 mm, center: [38.6 mm, 131.25 mm])) - rect(6 mm, 1.2 mm, center: [38.6 mm, 43 mm]) - rect(6 mm, 1.2 mm, center: [38.6 mm, 66 mm]) - rect(6 mm, 1.2 mm, center: [38.6 mm, 142.5 mm]) }
  relief_right = cut(relief_right_plan, depth: 12.6 mm)
  sketch relief_left_plan on xz(6.35 mm) { a = (rect(4 mm, 76.5 mm, center: [-38.6 mm, 58.25 mm]) + rect(4 mm, 25.5 mm, center: [-38.6 mm, 134.25 mm])) - rect(6 mm, 1.2 mm, center: [-38.6 mm, 43 mm]) - rect(6 mm, 1.2 mm, center: [-38.6 mm, 66 mm]) - rect(6 mm, 1.2 mm, center: [-38.6 mm, 90 mm]) - rect(6 mm, 1.2 mm, center: [-38.6 mm, 134 mm]) }
  relief_left = cut(relief_left_plan, depth: 12.6 mm)
  // Głośnik i mikrofon na górze
  sketch top_plan on xy(172 mm) { a = slot(from: [6.5 mm, 0 mm], to: [26 mm, 0 mm], width: 3.6 mm) }
  top_sound = cut(top_plan, depth: 8 mm)
  // Przycisk zasilania z czytnikiem i suwak zostają odsłonięte
  sketch right_plan on yz(44 mm) { a = rect(8 mm, 19.6 mm, center: [0 mm, 103.8 mm], corner: 3 mm) }
  power_window = cut(right_plan, depth: 5 mm)
  sketch right_wide_plan on yz(44 mm) { a = rect(12 mm, 23 mm, center: [0 mm, 102.8 mm], corner: 5 mm) }
  power_thumb = cut(right_wide_plan, depth: 3.1 mm)
  sketch left_plan on yz(-39 mm) { a = rect(8 mm, 16 mm, center: [0 mm, 109 mm], corner: 3 mm) }
  slider_window = cut(left_plan, depth: 5 mm)
  sketch left_wide_plan on yz(-40.9 mm) { a = rect(12 mm, 21 mm, center: [0 mm, 109 mm], corner: 5 mm) }
  slider_thumb = cut(left_wide_plan, depth: 3 mm)
  // Głośność działa przez cienką ściankę
  sketch volume_plan on yz(40.9 mm) { a = rect(4.4 mm, 24.4 mm, center: [0 mm, 128 mm], corner: 2.1 mm) }
  volume_pocket = cut(volume_plan, depth: 2.2 mm)
  sketch volume_pad_plan on yz(41.4 mm) { up = slot(from: [0 mm, 131.6 mm], to: [0 mm, 136 mm], width: 3 mm)
    down = slot(from: [0 mm, 120 mm], to: [0 mm, 124.4 mm], width: 3 mm) }
  volume_pads = extrude(volume_pad_plan, 0.8 mm)
  // Aparaty i lampa
  sketch camera_plan on xz(0 mm) { a = slot(from: [-24 mm, 153 mm], to: [-12.25 mm, 153 mm], width: 20.8 mm)
    b = circle(d: 7 mm, center: [9 mm, 157.5 mm]) }
  camera = cut(camera_plan, depth: 12 mm)
  // Gniazdo na pierścień magnesów Qi2, od środka
  sketch magnet_plan on xz(-6 mm) { a = circle(d: 54.4 mm, center: [0, 57 mm]) - circle(d: 45.6 mm, center: [0, 57 mm]) }
  magnet_seat = cut(magnet_plan, depth: 0.8 mm)
'''+MARK)
w('case_magnets','''part "Magnesy Qi2 w etui" {
  material "Neodymium" (density: 7500 kg/m3)
  color "#c5ccd1"
  bought
  // rough: pierścień segmentów 46-54 mm, grubość 0,5 mm, biegunowość taka jak w telefonie
  sketch plan on xz(-6.78 mm) { a = circle(d: 54 mm, center: [0, 57 mm]) - circle(d: 46 mm, center: [0, 57 mm]) }
  ring = extrude(plan, 0.5 mm)
''')
# Szkło hartowane na ekran: 0,33 mm szkła i 0,25 mm kleju, 0,7 mm luzu do otworu etui z każdej strony
GW,GH,GC=76.0,163.0,6.0
def gr(d,x=0): return f'rect(gw - {2*d} mm, gh - {2*d} mm, center: [0, 83.5 mm], corner: gc - {d} mm)' if d else 'rect(gw, gh, center: [0, 83.5 mm], corner: gc)'
w('glass',f'''part "Szkło hartowane na ekran" {{
  material "Aluminosilicate glass" (density: 2450 kg/m3, modulus: 72 GPa)
  color "#d3e6ea"
  bought
  // rough: szkło wycinane na zamówienie, hartowane chemicznie, twardość 9H w skali ołówkowej
  param gw = {GW} mm in 75..76.4 mm "Szerokość szkła"
  param gh = {GH} mm in 162..163.4 mm "Wysokość szkła"
  param gc = {GC} mm in 5..6.7 mm "Promień rogów"
  param gt = 0.33 mm in 0.2..0.5 mm "Grubość szkła"
  // Zakrywa cały obraz i 0,8 mm ramki, bez otworu i bez nadruku, więc aparat patrzy przez czyste szkło
  sketch plan on xz(6.51 mm) {{ outline = {gr(0)} }}
  glass = extrude(plan, gt)
  // Szlif 2.5D, żeby palec nie zahaczał o krawędź
  soft = fillet(edges(glass.end, glass.sides), 0.2 mm)
''')
w('glass_glue',f'''part "Klej szkła" {{
  material "Silicone adhesive" (density: 1000 kg/m3)
  color "#e9f1f2"
  bought
  // rough: klej na całej powierzchni, 0,25 mm według karty dostawcy szkieł z klejem AB, bez pustki nad ekranem
  sketch plan on xz(6.26 mm) {{ outline = rect({GW-.6:.1f} mm, {GH-.6:.1f} mm, center: [0, 83.5 mm], corner: {GC-.3:.1f} mm) }}
  glue = extrude(plan, 0.25 mm)
''')
# Model nie pokazuje przezroczystości, więc obraz ekranu jest powtórzony na przedniej powierzchni szkła
dt=open(D+'display.part.txt').read(); i=dt.index('  // Tapeta'); j=dt.index('  frame home') if '  frame home' in dt else dt.rindex('}'); 
img=dt[i:j].replace('xz(6.18 mm)','xz(6.84 mm)')
open(D+'screen_image.part.txt','w').write('partdown 3\npart "Obraz widoczny przez szkło" {\n  material "Glass and OLED" (density: 2500 kg/m3)\n  color "#22292d"\n  mass 0.01 g\n  bought\n  // rough: tylko rysunek, w rzeczywistości obraz świeci spod przezroczystego szkła\n  param aw = 74.4 mm in 70..76 mm "Szerokość obrazu"\n  param ah = 161.4 mm in 155..163 mm "Wysokość obrazu"\n'+'  // Obiektyw przedniego aparatu widoczny przez szkło\n  sketch lens_plan on xz(6.84 mm) { a = circle(d: 4.2 mm, center: [0, 157 mm]) }\n  lens = extrude(lens_plan, 0.02 mm)\n  color lens.end "#0d1216"\n'+img[:img.index('  // Wspólny') if '  // Wspólny' in img else None].rstrip()+'\n'+HF)
ps='case case_magnets chassis insert display back ring camera camera_wide flash_window power_key finger volume_key privacy_slider glass glass_glue screen_image'.split()
s='partdown 3\nassembly "Etui do telefonu-PC" {\n'+''.join(f'  use {p} = part("{p}.part")\n' for p in ps)+'  joint base = fixed(world, case.home, same_way: true)\n'+''.join(f'  joint j_{p} = fixed(case.home, {p}.home, same_way: true)\n' for p in ps[1:])+'  check no_collisions(sweep: [])\n}\n'
open(D+'main.asm.txt','w').write(s)

q=D+'chassis.part.txt';t=open(q).read()
if 'niewidocznym wnętrzem' not in t: open(q,'w').write(t.replace('  color "#b7a78f"\n','  color "#b7a78f"\n  // Masa ramy razem z niewidocznym wnętrzem telefonu\n  mass 299 g\n',1))
