# Pliki trafiają do model-3d/<nazwa>/ w tym repozytorium.
import os,sys
TU=os.path.dirname(os.path.abspath(__file__));MODEL=os.path.dirname(TU);REPO=os.path.dirname(MODEL)
def katalog(n):
    p=os.path.join(MODEL,n);os.makedirs(p,exist_ok=True);return p+os.sep
P=katalog('telefon')
H='  // Wspólny punkt odniesienia wszystkich części\n  frame home = place(origin: [0, 0, 0], z: [0, 0, 1], x: [1, 0, 0])\n}\n'
def w(n,s): open(P+n+'.part.txt','w').write('partdown 3\n'+s+H)
w('chassis','''part "Rama" {
  material "7075-T6"
  color "#b7a78f"
  made by machine then coat
  or made by print(process: "SLS"), material "PA12"
  param w = 80 mm in 78..86 mm "Szerokość"
  param h = 167 mm in 165..175 mm "Wysokość"
  param t = 12.5 mm in 12.5..15 mm "Grubość"
  param wall = 2.5 mm in 2..3 mm "Ścianka boczna"
  // Zewnętrzny obrys telefonu
  sketch plan on xz { outline = rect(w, h, center: [0, h / 2], corner: 8 mm) }
  body = extrude(plan, t, both: true)
  // Miękka krawędź dla dłoni
  soft = fillet(edges(body.front + body.back, body.sides), 0.9 mm)
  // Gniazdo na ekran od przodu
  sketch screen_plan on body.front { outline = rect(w - 2.6 mm, h - 2.6 mm, center: [0, h / 2], corner: 6.7 mm) }
  screen_seat = cut(screen_plan, depth: 1.7 mm)
  // Półka na tylną szybę
  sketch glass_plan on body.back { outline = rect(w - 2.6 mm, h - 2.6 mm, center: [0, h / 2], corner: 6.7 mm) }
  glass_seat = cut(glass_plan, depth: 0.8 mm)
  // Komora na elektronikę, zostaje półka 0,8 mm pod ekranem
  sketch bay_plan on glass_seat.floor { outline = rect(w - 2 * wall, h - 2 * wall, center: [0, h / 2], corner: 5.5 mm) }
  bay = cut(bay_plan, depth: t - 3.3 mm)
  // Dwa porty USB-C obok siebie, odstęp mieści dwie wtyczki
  param port_gap = 15 mm in 14..18 mm "Rozstaw portów USB-C"
  sketch usb_plan on body.bottom {
    left_port = slot(from: [-port_gap / 2 - 2.95 mm, 0 mm], to: [-port_gap / 2 + 2.95 mm, 0 mm], width: 3.5 mm)
    right_port = slot(from: [port_gap / 2 - 2.95 mm, 0 mm], to: [port_gap / 2 + 2.95 mm, 0 mm], width: 3.5 mm)
  }
  usb_ports = cut(usb_plan, depth: 4 mm)
  // Otwory głośników i mikrofonów
  sound_low = hole(body.bottom, at: row(from: [15.5 mm, 0 mm], to: [28 mm, 0 mm], count: 6), d: 1.5 mm, depth: 4 mm)
  mic_low = hole(body.bottom, at: row(from: [-16.5 mm, 0 mm], to: [-14.5 mm, 0 mm], count: 2), d: 1.2 mm, depth: 4 mm)
  sound_top = hole(body.top, at: row(from: [13.5 mm, 0 mm], to: [26 mm, 0 mm], count: 6), d: 1.5 mm, depth: 4 mm)
  mic_top = hole(body.top, at: [6.5 mm, 0 mm], d: 1.2 mm, depth: 4 mm)
  // Otwory przycisków zasilania i głośności
  sketch key_plan on body.right {
    power = slot(from: [0 mm, 97 mm], to: [0 mm, 111 mm], width: 3.6 mm)
    volume = slot(from: [0 mm, 118 mm], to: [0 mm, 138 mm], width: 3.6 mm)
  }
  keys = cut(key_plan, depth: 4 mm)
  // Okno przedniego aparatu
  eye = hole(screen_seat.floor, at: [0, 157 mm], d: 4.4 mm, depth: 2 mm)
  // Okienko dla czujnika światła i zbliżenia pod ekranem
  sketch sensor_plan on xz(4.6 mm) { a = rect(5.4 mm, 2.6 mm, center: [7.5 mm, 156.4 mm], corner: 0.4 mm) }
  sensor_window = cut(sensor_plan, depth: 1 mm)
  // Przerwy antenowe na wylot, wypełnia je osobna wstawka z tworzywa
  sketch split_plan on xz {
    top = (rect(75 mm, 162 mm, center: [0, 83.5 mm], corner: 5.5 mm) - rect(72 mm, 159 mm, center: [0, 83.5 mm], corner: 4 mm)) & rect(80 mm, 20 mm, center: [0, 158.25 mm])
    low = (rect(75 mm, 162 mm, center: [0, 83.5 mm], corner: 5.5 mm) - rect(72 mm, 159 mm, center: [0, 83.5 mm], corner: 4 mm)) & rect(80 mm, 20 mm, center: [0, -0.25 mm])
    r1 = rect(4 mm, 1.5 mm, center: [39.4 mm, 149 mm])
    r2 = rect(4 mm, 1.5 mm, center: [39.4 mm, 9 mm])
    l1 = rect(4 mm, 1.5 mm, center: [-39.4 mm, 149 mm])
    l2 = rect(4 mm, 1.5 mm, center: [-39.4 mm, 9 mm])
    // Otwory, przez które tworzywo zakotwicza się w półce
    k1 = circle(d: 2 mm, center: [-20 mm, 5.2 mm])
    k2 = circle(d: 2 mm, center: [-10 mm, 5.2 mm])
    k3 = circle(d: 2 mm, center: [10 mm, 5.2 mm])
    k4 = circle(d: 2 mm, center: [20 mm, 5.2 mm])
    k5 = circle(d: 2 mm, center: [-20 mm, 161.8 mm])
    k6 = circle(d: 2 mm, center: [-10 mm, 161.8 mm])
    k7 = circle(d: 2 mm, center: [10 mm, 161.8 mm])
    k8 = circle(d: 2 mm, center: [20 mm, 161.8 mm])
  }
  // Trzy odcinki ramy łączy wtryśnięte tworzywo; frezuj je jako jedną część, a przerwy wytnij po wtrysku
  splits = cut(split_plan)
  // Metalowe występy po obu stronach dolnych przerw odciążają tworzywo w rogach
  sketch lug_low_plan on xz(-4.7 mm) {
    a = rect(3.5 mm, 4.25 mm, center: [35.95 mm, 6.125 mm]) & rect(75.4 mm, 162.4 mm, center: [0, 83.5 mm], corner: 5.7 mm) - circle(d: 3.5 mm, center: [33.8 mm, 4.8 mm])
    b = rect(3.5 mm, 4.25 mm, center: [-35.95 mm, 6.125 mm]) & rect(75.4 mm, 162.4 mm, center: [0, 83.5 mm], corner: 5.7 mm) - circle(d: 3.5 mm, center: [-33.8 mm, 4.8 mm])
  }
  lug_low = extrude(lug_low_plan, 6.95 mm)
  sketch lug_high_plan on xz(-4.7 mm) { a = rect(3.5 mm, 4.45 mm, center: [35.95 mm, 11.975 mm])
    b = rect(3.5 mm, 4.45 mm, center: [-35.95 mm, 11.975 mm]) }
  lug_high = extrude(lug_high_plan, 1.9 mm)
  // Grubsza ścianka nad przerwą, za taśmą USB4
  sketch thick_plan on xz(-2.9 mm) { a = rect(0.75 mm, 23.25 mm, center: [37.325 mm, 21.375 mm])
    b = rect(0.75 mm, 23.25 mm, center: [-37.325 mm, 21.375 mm]) }
  thick_wall = extrude(thick_plan, 7.1 mm)
  // Ścianka między baterią a płytką dolną trzyma boki ramy, gdy telefon upadnie na długi bok
  sketch low_wall_plan on xz(-1.5 mm) { a = rect(68.4 mm, 0.85 mm, center: [0, 13.875 mm]) }
  low_wall = extrude(low_wall_plan, 5.4 mm)
  // Wyższe końce ścianki łączą półkę z bokiem ramy ponad taśmą USB4
  sketch low_end_plan on xz(-4.7 mm) { a = rect(2 mm, 0.85 mm, center: [33.2 mm, 13.875 mm])
    b = rect(2 mm, 0.85 mm, center: [-33.2 mm, 13.875 mm]) }
  low_end = extrude(low_end_plan, 8.6 mm)
  sketch low_column_plan on xz(-4.7 mm) { a = rect(2 mm, 2.1 mm, center: [33.2 mm, 13.25 mm])
    b = rect(2 mm, 2.1 mm, center: [-33.2 mm, 13.25 mm]) }
  low_column = extrude(low_column_plan, 6.9 mm)
  sketch low_beam_plan on xz(-4.7 mm) { a = rect(5.5 mm, 2.1 mm, center: [34.95 mm, 13.25 mm])
    b = rect(5.5 mm, 2.1 mm, center: [-34.95 mm, 13.25 mm]) }
  low_beam = extrude(low_beam_plan, 1.9 mm)
  // Skosy w narożach zmniejszają naprężenie w metalu
  sketch low_haunch_plan on xy(12.2 mm) { a = polygon([[34.1 mm, 1.8 mm], [35.2 mm, 2.9 mm], [34.1 mm, 2.9 mm]])
    b = polygon([[-34.1 mm, 1.8 mm], [-34.1 mm, 2.9 mm], [-35.2 mm, 2.9 mm]]) }
  low_haunch = extrude(low_haunch_plan, 2.1 mm)
  sketch low_gusset_plan on xy(13.45 mm) { a = polygon([[32.3 mm, 1.4 mm], [32.3 mm, 3.0 mm], [30.7 mm, 1.4 mm]])
    b = polygon([[-32.3 mm, 1.4 mm], [-30.7 mm, 1.4 mm], [-32.3 mm, 3.0 mm]]) }
  low_gusset = extrude(low_gusset_plan, 0.85 mm)
  // Druga ścianka pod dolną krawędzią płyty głównej
  sketch top_wall_plan on xz(-0.85 mm) { a = rect(75.4 mm, 1.75 mm, center: [0, 144.525 mm]) + rect(2.6 mm, 1.6 mm, center: [27 mm, 143.2 mm]) }
  top_wall = extrude(top_wall_plan, 4.75 mm)
  // Niższy odcinek pod dwoma układami na spodzie płyty
  sketch top_dip_plan on xz(0.05 mm) { a = rect(12.4 mm, 1.9 mm, center: [7.7 mm, 144.525 mm]) }
  top_dip = cut(top_dip_plan, depth: 0.95 mm)
  // Metalowe występy po obu stronach górnych przerw
  sketch top_lug_plan on xz(-4.7 mm) { a = rect(5.8 mm, 2.85 mm, center: [34.8 mm, 146.825 mm])
    b = rect(5.8 mm, 2.85 mm, center: [-34.8 mm, 146.825 mm]) }
  top_lug = extrude(top_lug_plan, 8.6 mm)
  // Występy końca ramy nie dotykają półki, bo ten odcinek jest anteną
  sketch top_end_plan on xz(-4.7 mm) { a = rect(3.5 mm, 5.05 mm, center: [35.95 mm, 152.275 mm]) - circle(d: 3.5 mm, center: [34.75 mm, 150.6 mm])
    b = rect(3.5 mm, 5.05 mm, center: [-35.95 mm, 152.275 mm]) - circle(d: 3.5 mm, center: [-35.6 mm, 150.6 mm]) }
  top_end = extrude(top_end_plan, 6.95 mm)
  // Słupki pod śruby M1,4 płyty głównej i dolnej
  sketch post_plan on xz(-1.05 mm) {
    c0 = circle(d: 4.5 mm, center: [27 mm, 141.3 mm])
    c1 = circle(d: 4.5 mm, center: [24.3 mm, 101.1 mm])
    c2 = circle(d: 4.5 mm, center: [31.7 mm, 140.5 mm])
  }
  posts = extrude(post_plan, 5 mm)
  sketch low_post_plan on xz(1.7 mm) { a = circle(d: 4 mm, center: [-31.5 mm, 8 mm])
    b = circle(d: 4 mm, center: [31.5 mm, 8 mm]) }
  low_posts = extrude(low_post_plan, 2.3 mm)
  // Słupek ramienia płyty i uchwytu aparatów
  sketch cam_post_plan on xz(-1.05 mm) { a = circle(d: 3.4 mm, center: [-3.6 mm, 151.9 mm]) }
  cam_post = extrude(cam_post_plan, 5 mm)
  cam_hole = hole(cam_post.back, at: [3.6 mm, 151.9 mm], d: 1.1 mm, depth: 2.6 mm)
  post_holes = hole(posts.back, at: [[-27 mm, 141.3 mm], [-24.3 mm, 101.1 mm], [-31.7 mm, 140.5 mm]], d: 1.1 mm, depth: 2.6 mm)
  low_post_holes = hole(low_posts.back, at: [[31.5 mm, 8 mm], [-31.5 mm, 8 mm]], d: 1.1 mm, depth: 2.2 mm)
  // Boczne śruby klapki: gwint M1,2 prosto w aluminium
  sketch pocket_plan on xz(-4.85 mm) {
    p0 = rect(0.6 mm, 4.7 mm, center: [-37.7 mm, 36 mm])
    p1 = rect(0.6 mm, 4.7 mm, center: [-37.7 mm, 62 mm])
    p2 = rect(0.6 mm, 4.7 mm, center: [-37.7 mm, 90 mm])
    p3 = rect(0.6 mm, 4.7 mm, center: [-37.7 mm, 120 mm])
    p4 = rect(0.6 mm, 4.7 mm, center: [37.7 mm, 36 mm])
    p5 = rect(0.6 mm, 4.7 mm, center: [37.7 mm, 62 mm])
    p6 = rect(0.6 mm, 4.7 mm, center: [37.7 mm, 90 mm])
    p7 = rect(0.6 mm, 4.7 mm, center: [37.7 mm, 120 mm])
  }
  pockets = cut(pocket_plan, depth: 0.8 mm)
  sketch lobe_plan on xz(-4.85 mm) {
    p0 = rect(1.4 mm, 4.7 mm, center: [-37.0 mm, 36 mm])
    p1 = rect(1.4 mm, 4.7 mm, center: [-37.0 mm, 62 mm])
    p2 = rect(1.4 mm, 4.7 mm, center: [-37.0 mm, 90 mm])
    p3 = rect(1.4 mm, 4.7 mm, center: [-37.0 mm, 120 mm])
    p4 = rect(1.4 mm, 4.7 mm, center: [37.0 mm, 36 mm])
    p5 = rect(1.4 mm, 4.7 mm, center: [37.0 mm, 62 mm])
    p6 = rect(1.4 mm, 4.7 mm, center: [37.0 mm, 90 mm])
    p7 = rect(1.4 mm, 4.7 mm, center: [37.0 mm, 120 mm])
  }
  lobes = extrude(lobe_plan, 2.1 mm)
  side_taps = hole(lobes.back, at: [[37.2 mm, 36 mm], [37.2 mm, 62 mm], [37.2 mm, 90 mm], [37.2 mm, 120 mm], [-37.2 mm, 36 mm], [-37.2 mm, 62 mm], [-37.2 mm, 90 mm], [-37.2 mm, 120 mm]], d: 0.95 mm, depth: 1.9 mm)
  // Szczelina na taśmę ekranu
  sketch ribbon_plan on bay.floor { slit = rect(15 mm, 1 mm, center: [-5 mm, 104.5 mm], corner: 0.49 mm) }
  ribbon_slit = cut(ribbon_plan, depth: 1 mm)
  // Wycięcie na paznokieć do podważenia klapki
  sketch nail_plan on xz(-4.7 mm) { a = rect(12 mm, 2.95 mm, center: [-17 mm, 0.475 mm], corner: 0.8 mm) }
  nail = cut(nail_plan, depth: 2 mm)
  // Otwór suwaka mikrofonów i aparatów
  sketch slider_plan on body.left { a = slot(from: [0 mm, 105.9 mm], to: [0 mm, 112.1 mm], width: 2.4 mm) }
  slider_slot = cut(slider_plan, depth: 4 mm)
  // Miejsca śrub
  frame z1 = place(origin: [32.6 mm, 4.4 mm, 157.3 mm], z: [0, 0, 1], x: [1, 0, 0])
  frame z2 = place(origin: [35.6 mm, 4.4 mm, 157.3 mm], z: [0, 0, 1], x: [1, 0, 0])
  frame c1 = place(origin: [34.75 mm, 5.7 mm, 150.6 mm], z: [0, 0, 1], x: [1, 0, 0])
  frame c2 = place(origin: [-35.6 mm, 5.7 mm, 150.6 mm], z: [0, 0, 1], x: [1, 0, 0])
  frame c3 = place(origin: [33.8 mm, 5.7 mm, 4.8 mm], z: [0, 0, 1], x: [1, 0, 0])
  frame c4 = place(origin: [-33.8 mm, 5.7 mm, 4.8 mm], z: [0, 0, 1], x: [1, 0, 0])
  frame c5 = place(origin: [1.5 mm, 5.7 mm, 162.4 mm], z: [0, 0, 1], x: [1, 0, 0])
  frame c6 = place(origin: [0 mm, 5.7 mm, 5.6 mm], z: [0, 0, 1], x: [1, 0, 0])
  frame c7 = place(origin: [-33.5 mm, 5.7 mm, 162 mm], z: [0, 0, 1], x: [1, 0, 0])
  frame c8 = place(origin: [33.5 mm, 5.7 mm, 162 mm], z: [0, 0, 1], x: [1, 0, 0])
  frame c9 = place(origin: [-37.2 mm, 5.7 mm, 36 mm], z: [0, 0, 1], x: [1, 0, 0])
  frame c10 = place(origin: [-37.2 mm, 5.7 mm, 62 mm], z: [0, 0, 1], x: [1, 0, 0])
  frame c11 = place(origin: [-37.2 mm, 5.7 mm, 90 mm], z: [0, 0, 1], x: [1, 0, 0])
  frame c12 = place(origin: [-37.2 mm, 5.7 mm, 120 mm], z: [0, 0, 1], x: [1, 0, 0])
  frame c13 = place(origin: [37.2 mm, 5.7 mm, 36 mm], z: [0, 0, 1], x: [1, 0, 0])
  frame c14 = place(origin: [37.2 mm, 5.7 mm, 62 mm], z: [0, 0, 1], x: [1, 0, 0])
  frame c15 = place(origin: [37.2 mm, 5.7 mm, 90 mm], z: [0, 0, 1], x: [1, 0, 0])
  frame c16 = place(origin: [37.2 mm, 5.7 mm, 120 mm], z: [0, 0, 1], x: [1, 0, 0])
  frame c17 = place(origin: [27 mm, 5.7 mm, 141.3 mm], z: [0, 0, 1], x: [1, 0, 0])
  frame c18 = place(origin: [24.3 mm, 5.7 mm, 101.1 mm], z: [0, 0, 1], x: [1, 0, 0])
  frame n1 = place(origin: [34.75 mm, 4.85 mm, 150.6 mm], z: [0, 0, 1], x: [1, 0, 0])
  frame n2 = place(origin: [-35.6 mm, 4.85 mm, 150.6 mm], z: [0, 0, 1], x: [1, 0, 0])
  frame n3 = place(origin: [33.8 mm, 4.85 mm, 4.8 mm], z: [0, 0, 1], x: [1, 0, 0])
  frame n4 = place(origin: [-33.8 mm, 4.85 mm, 4.8 mm], z: [0, 0, 1], x: [1, 0, 0])
  frame n5 = place(origin: [1.5 mm, 4.85 mm, 162.4 mm], z: [0, 0, 1], x: [1, 0, 0])
  frame n6 = place(origin: [0 mm, 4.85 mm, 5.6 mm], z: [0, 0, 1], x: [1, 0, 0])
  frame n7 = place(origin: [-33.5 mm, 4.85 mm, 162 mm], z: [0, 0, 1], x: [1, 0, 0])
  frame n8 = place(origin: [33.5 mm, 4.85 mm, 162 mm], z: [0, 0, 1], x: [1, 0, 0])
  frame d1 = place(origin: [27 mm, 1.85 mm, 141.3 mm], z: [0, 0, 1], x: [1, 0, 0])
  frame d2 = place(origin: [24.3 mm, 1.85 mm, 101.1 mm], z: [0, 0, 1], x: [1, 0, 0])
  frame s1 = place(origin: [31.7 mm, 1.85 mm, 140.5 mm], z: [0, 0, 1], x: [1, 0, 0])
  frame s2 = place(origin: [-31.5 mm, -0.9 mm, 8 mm], z: [0, 0, 1], x: [1, 0, 0])
  frame s3 = place(origin: [31.5 mm, -0.9 mm, 8 mm], z: [0, 0, 1], x: [1, 0, 0])
  frame s4 = place(origin: [-3.6 mm, 2.15 mm, 151.9 mm], z: [0, 0, 1], x: [1, 0, 0])
''')
w('insert','''part "Wstawka antenowa" {
  material "PPA GF35" (density: 1470 kg/m3, modulus: 12 GPa, yield: 210 MPa)
  color "#e9e1d3"
  made by mold
  or made by print(process: "SLS"), material "PA12"
  param w = 80 mm in 78..86 mm "Szerokość"
  param h = 167 mm in 165..175 mm "Wysokość"
  param t = 12.5 mm in 12.5..15 mm "Grubość"
  param wall = 2.5 mm in 2..3 mm "Ścianka boczna"
  // Zewnętrzny obrys telefonu
  sketch plan on xz { outline = rect(w, h, center: [0, h / 2], corner: 8 mm) }
  body = extrude(plan, t, both: true)
  // Miękka krawędź dla dłoni
  soft = fillet(edges(body.front + body.back, body.sides), 0.9 mm)
  // Gniazdo na ekran od przodu
  sketch screen_plan on body.front { outline = rect(w - 2.6 mm, h - 2.6 mm, center: [0, h / 2], corner: 6.7 mm) }
  screen_seat = cut(screen_plan, depth: 1.7 mm)
  // Półka na tylną szybę
  sketch glass_plan on body.back { outline = rect(w - 2.6 mm, h - 2.6 mm, center: [0, h / 2], corner: 6.7 mm) }
  glass_seat = cut(glass_plan, depth: 0.8 mm)
  // Komora na elektronikę, zostaje półka 0,8 mm pod ekranem
  sketch bay_plan on glass_seat.floor { outline = rect(w - 2 * wall, h - 2 * wall, center: [0, h / 2], corner: 5.5 mm) }
  bay = cut(bay_plan, depth: t - 3.3 mm)
  sketch split_plan on xz {
    top = (rect(75 mm, 162 mm, center: [0, 83.5 mm], corner: 5.5 mm) - rect(72 mm, 159 mm, center: [0, 83.5 mm], corner: 4 mm)) & rect(80 mm, 20 mm, center: [0, 158.25 mm])
    low = (rect(75 mm, 162 mm, center: [0, 83.5 mm], corner: 5.5 mm) - rect(72 mm, 159 mm, center: [0, 83.5 mm], corner: 4 mm)) & rect(80 mm, 20 mm, center: [0, -0.25 mm])
    r1 = rect(4 mm, 1.5 mm, center: [39.4 mm, 149 mm])
    r2 = rect(4 mm, 1.5 mm, center: [39.4 mm, 9 mm])
    l1 = rect(4 mm, 1.5 mm, center: [-39.4 mm, 149 mm])
    l2 = rect(4 mm, 1.5 mm, center: [-39.4 mm, 9 mm])
    // Otwory, przez które tworzywo zakotwicza się w półce
    k1 = circle(d: 2 mm, center: [-20 mm, 5.2 mm])
    k2 = circle(d: 2 mm, center: [-10 mm, 5.2 mm])
    k3 = circle(d: 2 mm, center: [10 mm, 5.2 mm])
    k4 = circle(d: 2 mm, center: [20 mm, 5.2 mm])
    k5 = circle(d: 2 mm, center: [-20 mm, 161.8 mm])
    k6 = circle(d: 2 mm, center: [-10 mm, 161.8 mm])
    k7 = circle(d: 2 mm, center: [10 mm, 161.8 mm])
    k8 = circle(d: 2 mm, center: [20 mm, 161.8 mm])
  }
  only_splits = cut(split_plan, outside: true)
  // Kołnierz z tworzywa wzmacnia końce ramy
  sketch top_rib_plan on xz(3.05 mm) { a = (rect(75 mm, 162 mm, center: [0, 83.5 mm], corner: 5.5 mm) - rect(65 mm, 152 mm, center: [0, 83.5 mm], corner: 3 mm)) & rect(80 mm, 20 mm, center: [0, 162.3 mm]) - rect(7 mm, 10.2 mm, center: [0, 155.1 mm]) }
  top_rib = extrude(top_rib_plan, 0.7 mm)
  sketch low_rib_plan on xz(1.75 mm) { a = (rect(75 mm, 162 mm, center: [0, 83.5 mm], corner: 5.5 mm) - rect(65 mm, 152 mm, center: [0, 83.5 mm], corner: 3 mm)) & rect(80 mm, 20 mm, center: [0, 0 mm]) - rect(6.6 mm, 3 mm, center: [16.2 mm, 7.9 mm]) - rect(6.6 mm, 3 mm, center: [-16.2 mm, 7.9 mm]) - circle(d: 4 mm, center: [-31.5 mm, 8 mm]) - circle(d: 4 mm, center: [31.5 mm, 8 mm]) }
  low_rib = extrude(low_rib_plan, 2 mm)
  // Klocki narożne spinają ramę przy przerwach
  sketch block_a_plan on xz(-4.7 mm) { a = rect(5.5 mm, 6.75 mm, center: [34.75 mm, 151.625 mm]) }
  block_a = extrude(block_a_plan, 8.45 mm)
  sketch block_b_plan on xz(-4.7 mm) { a = rect(5.5 mm, 6.75 mm, center: [-34.75 mm, 151.625 mm]) }
  block_b = extrude(block_b_plan, 8.45 mm)
  sketch block_c_plan on xz(-4.7 mm) { a = rect(3.3 mm, 6.1 mm, center: [35.85 mm, 7.05 mm]) & rect(75 mm, 162 mm, center: [0, 83.5 mm], corner: 5.5 mm)
    b = rect(3.3 mm, 6.1 mm, center: [-35.85 mm, 7.05 mm]) & rect(75 mm, 162 mm, center: [0, 83.5 mm], corner: 5.5 mm) }
  block_c = extrude(block_c_plan, 8.45 mm)
  // Miejsce na metalowe występy ramy
  sketch lug_low_plan on xz(2.25 mm) {
    a = rect(3.6 mm, 4.35 mm, center: [36 mm, 6.075 mm]) & rect(75 mm, 162 mm, center: [0, 83.5 mm], corner: 5.5 mm) - circle(d: 3.5 mm, center: [33.8 mm, 4.8 mm])
    b = rect(3.6 mm, 4.35 mm, center: [-36 mm, 6.075 mm]) & rect(75 mm, 162 mm, center: [0, 83.5 mm], corner: 5.5 mm) - circle(d: 3.5 mm, center: [-33.8 mm, 4.8 mm])
  }
  lug_low = cut(lug_low_plan, depth: 6.95 mm)
  sketch lug_high_plan on xz(-2.8 mm) { a = rect(3.3 mm, 1 mm, center: [35.85 mm, 10.25 mm])
    b = rect(3.3 mm, 1 mm, center: [-35.85 mm, 10.25 mm]) }
  lug_high = cut(lug_high_plan, depth: 1.9 mm)
  sketch thick_plan on xz(3.75 mm) { a = rect(0.55 mm, 1 mm, center: [37.225 mm, 10.25 mm])
    b = rect(0.55 mm, 1 mm, center: [-37.225 mm, 10.25 mm]) }
  thick_wall = cut(thick_plan, depth: 6.65 mm)
  sketch top_end_plan on xz(2.25 mm) { a = rect(3.6 mm, 5.05 mm, center: [36 mm, 152.275 mm]) & rect(75 mm, 162 mm, center: [0, 83.5 mm], corner: 5.5 mm) - circle(d: 3.5 mm, center: [34.75 mm, 150.6 mm])
    b = rect(3.6 mm, 5.05 mm, center: [-36 mm, 152.275 mm]) & rect(75 mm, 162 mm, center: [0, 83.5 mm], corner: 5.5 mm) - circle(d: 3.5 mm, center: [-35.6 mm, 150.6 mm]) }
  top_end = cut(top_end_plan, depth: 6.95 mm)
  // Schowek na dwie zapasowe śruby klapki
  sketch spare_plan on xz(-4.4 mm) { a = rect(6.5 mm, 3.9 mm, center: [34.25 mm, 156.85 mm]) }
  spare = extrude(spare_plan, 3.2 mm)
  spare_holes = hole(spare.back, at: [[-32.6 mm, 157.3 mm], [-35.6 mm, 157.3 mm]], d: 1 mm, depth: 2.8 mm)
  // Sześć słupków z tulejkami na śruby tylnej klapki
  sketch tall_plan on xz(-4.85 mm) {
    c2 = circle(d: 3.4 mm, center: [33.8 mm, 4.8 mm])
    c3 = circle(d: 3.4 mm, center: [-33.8 mm, 4.8 mm])
    c5 = circle(d: 3.4 mm, center: [0 mm, 5.6 mm])
  }
  tall = extrude(tall_plan, 7 mm)
  sketch mid_plan on xz(-4.85 mm) {
    c4 = circle(d: 3.4 mm, center: [1.5 mm, 162.4 mm])
    c5 = circle(d: 3.4 mm, center: [-33.5 mm, 162 mm])
    c6 = circle(d: 3.4 mm, center: [33.5 mm, 162 mm])
  }
  mid = extrude(mid_plan, 8 mm)
  sketch cap_plan on xz(-4.85 mm) {
    c0 = circle(d: 3.4 mm, center: [34.75 mm, 150.6 mm])
    c1 = circle(d: 3.4 mm, center: [-35.6 mm, 150.6 mm])
  }
  cap = extrude(cap_plan, 1 mm)
  nut_a = hole(tall.back, at: [[-33.8 mm, 4.8 mm], [33.8 mm, 4.8 mm], [0 mm, 5.6 mm]], d: 2.2 mm, depth: 2.2 mm)
  nut_b = hole(cap.back, at: [[-34.75 mm, 150.6 mm], [35.6 mm, 150.6 mm]], d: 2.2 mm, depth: 2.2 mm)
  nut_c = hole(mid.back, at: [[-1.5 mm, 162.4 mm], [33.5 mm, 162 mm], [-33.5 mm, 162 mm]], d: 2.2 mm, depth: 2.2 mm)
''')
import shutil;shutil.copy(os.path.join(TU,'ekran.part.txt'),P+'display.part.txt')
w('back','''part "Tylna klapka" {
  material "PC GF20" (density: 1350 kg/m3, modulus: 6 GPa, yield: 80 MPa)
  color "#35564d"
  made by mold then coat
  or made by print(process: "SLS"), material "PA12"
  // Tworzywo, bo cienkie szkło pęka przy otworach na śruby, a metal zasłoni anteny
  sketch plan on xz(-6.2 mm) { outline = rect(77.2 mm, 164.2 mm, center: [0, 83.5 mm], corner: 6.6 mm) - slot(from: [-24 mm, 153 mm], to: [-12.75 mm, 153 mm], width: 15.4 mm) - circle(d: 4 mm, center: [9 mm, 157.5 mm]) }
  plate = extrude(plan, 0.55 mm)
  // Zgrubienia pod śruby od wewnątrz
  sketch pad_plan on xz(-5.7 mm) { a = (circle(d: 4 mm, center: [34.75 mm, 150.6 mm]) + circle(d: 4 mm, center: [-35.6 mm, 150.6 mm]) + circle(d: 4 mm, center: [33.8 mm, 4.8 mm]) + circle(d: 4 mm, center: [-33.8 mm, 4.8 mm]) + circle(d: 4 mm, center: [1.5 mm, 162.4 mm]) + circle(d: 4 mm, center: [0 mm, 5.6 mm]) + circle(d: 4 mm, center: [-33.5 mm, 162 mm]) + circle(d: 4 mm, center: [33.5 mm, 162 mm])) & rect(74.6 mm, 161.6 mm, center: [0, 83.5 mm], corner: 5.3 mm) }
  pads = extrude(pad_plan, 0.8 mm)
  sketch side_pad_plan on xz(-5.7 mm) {
    p0 = rect(1.88 mm, 4.4 mm, center: [-37.0 mm, 36 mm])
    p1 = rect(1.88 mm, 4.4 mm, center: [-37.0 mm, 62 mm])
    p2 = rect(1.88 mm, 4.4 mm, center: [-37.0 mm, 90 mm])
    p3 = rect(1.88 mm, 4.4 mm, center: [-37.0 mm, 120 mm])
    p4 = rect(1.88 mm, 4.4 mm, center: [37.0 mm, 36 mm])
    p5 = rect(1.88 mm, 4.4 mm, center: [37.0 mm, 62 mm])
    p6 = rect(1.88 mm, 4.4 mm, center: [37.0 mm, 90 mm])
    p7 = rect(1.88 mm, 4.4 mm, center: [37.0 mm, 120 mm])
    c0 = circle(d: 4 mm, center: [27 mm, 141.3 mm])
    c1 = circle(d: 4 mm, center: [24.3 mm, 101.1 mm])
  }
  side_pads = extrude(side_pad_plan, 0.8 mm)
  // Grubsze końce nie falują między śrubami, środek usztywnia klejona komora parowa
  sketch end_plan on xz(-5.7 mm) {
    top = rect(74.6 mm, 161.6 mm, center: [0, 83.5 mm], corner: 5.3 mm) & rect(80 mm, 21 mm, center: [0, 154.8 mm]) - slot(from: [-24 mm, 153 mm], to: [-12.75 mm, 153 mm], width: 15.4 mm) - circle(d: 4 mm, center: [9 mm, 157.5 mm])
    low = rect(74.6 mm, 161.6 mm, center: [0, 83.5 mm], corner: 5.3 mm) & rect(80 mm, 12 mm, center: [0, 6.8 mm])
  }
  ends = extrude(end_plan, 0.45 mm)
  // Płaskie łby chowają się w klapce, wszystkie śruby są takie same
  seats = hole(plate.back, at: [[-34.75 mm, 150.6 mm], [35.6 mm, 150.6 mm], [-33.8 mm, 4.8 mm], [33.8 mm, 4.8 mm], [-1.5 mm, 162.4 mm], [0 mm, 5.6 mm], [33.5 mm, 162 mm], [-33.5 mm, 162 mm], [37.2 mm, 36 mm], [37.2 mm, 62 mm], [37.2 mm, 90 mm], [37.2 mm, 120 mm], [-37.2 mm, 36 mm], [-37.2 mm, 62 mm], [-37.2 mm, 90 mm], [-37.2 mm, 120 mm], [-27 mm, 141.3 mm], [-24.3 mm, 101.1 mm]], d: 2.2 mm, depth: 0.5 mm)
  holes = hole(plate.back, at: [[-34.75 mm, 150.6 mm], [35.6 mm, 150.6 mm], [-33.8 mm, 4.8 mm], [33.8 mm, 4.8 mm], [-1.5 mm, 162.4 mm], [0 mm, 5.6 mm], [33.5 mm, 162 mm], [-33.5 mm, 162 mm], [37.2 mm, 36 mm], [37.2 mm, 62 mm], [37.2 mm, 90 mm], [37.2 mm, 120 mm], [-37.2 mm, 36 mm], [-37.2 mm, 62 mm], [-37.2 mm, 90 mm], [-37.2 mm, 120 mm], [-27 mm, 141.3 mm], [-24.3 mm, 101.1 mm]], d: 1.3 mm, depth: 2 mm)
  // Nazwa modelu, znakowana laserem
  sketch name_plan on plate.back { words = text("MSIG PC-PHONE 01", height: 4.5 mm, font: bold, at: [0, 42 mm], align: center) }
  name = cut(name_plan, depth: 0.05 mm)
  color name.floor "#e6dccb"
  // Kod QR z krótką instrukcją naprawy, działa bez internetu
  sketch qr_plan on plate.back {
    q0 = rect(19.62 mm, 0.42 mm, center: [0.00 mm, 32.40 mm])
    q1 = rect(19.62 mm, 0.42 mm, center: [0.00 mm, 32.00 mm])
    q2 = rect(19.62 mm, 0.42 mm, center: [0.00 mm, 31.60 mm])
    q3 = rect(19.62 mm, 0.42 mm, center: [0.00 mm, 31.20 mm])
    q4 = rect(1.62 mm, 0.42 mm, center: [-9.00 mm, 30.80 mm])
    q5 = rect(0.42 mm, 0.42 mm, center: [-5.20 mm, 30.80 mm])
    q6 = rect(1.22 mm, 0.42 mm, center: [-4.00 mm, 30.80 mm])
    q7 = rect(0.42 mm, 0.42 mm, center: [-2.80 mm, 30.80 mm])
    q8 = rect(1.62 mm, 0.42 mm, center: [-1.40 mm, 30.80 mm])
    q9 = rect(0.82 mm, 0.42 mm, center: [1.80 mm, 30.80 mm])
    q10 = rect(0.42 mm, 0.42 mm, center: [2.80 mm, 30.80 mm])
    q11 = rect(0.42 mm, 0.42 mm, center: [3.60 mm, 30.80 mm])
    q12 = rect(0.82 mm, 0.42 mm, center: [5.00 mm, 30.80 mm])
    q13 = rect(1.62 mm, 0.42 mm, center: [9.00 mm, 30.80 mm])
    q14 = rect(1.62 mm, 0.42 mm, center: [-9.00 mm, 30.40 mm])
    q15 = rect(2.02 mm, 0.42 mm, center: [-6.80 mm, 30.40 mm])
    q16 = rect(0.42 mm, 0.42 mm, center: [-5.20 mm, 30.40 mm])
    q17 = rect(0.42 mm, 0.42 mm, center: [-4.40 mm, 30.40 mm])
    q18 = rect(0.82 mm, 0.42 mm, center: [-3.40 mm, 30.40 mm])
    q19 = rect(1.62 mm, 0.42 mm, center: [0.20 mm, 30.40 mm])
    q20 = rect(0.42 mm, 0.42 mm, center: [2.00 mm, 30.40 mm])
    q21 = rect(0.82 mm, 0.42 mm, center: [3.00 mm, 30.40 mm])
    q22 = rect(1.22 mm, 0.42 mm, center: [4.80 mm, 30.40 mm])
    q23 = rect(2.02 mm, 0.42 mm, center: [6.80 mm, 30.40 mm])
    q24 = rect(1.62 mm, 0.42 mm, center: [9.00 mm, 30.40 mm])
    q25 = rect(1.62 mm, 0.42 mm, center: [-9.00 mm, 30.00 mm])
    q26 = rect(0.42 mm, 0.42 mm, center: [-7.60 mm, 30.00 mm])
    q27 = rect(0.42 mm, 0.42 mm, center: [-6.00 mm, 30.00 mm])
    q28 = rect(0.82 mm, 0.42 mm, center: [-5.00 mm, 30.00 mm])
    q29 = rect(0.42 mm, 0.42 mm, center: [-4.00 mm, 30.00 mm])
    q30 = rect(0.82 mm, 0.42 mm, center: [-2.60 mm, 30.00 mm])
    q31 = rect(0.82 mm, 0.42 mm, center: [-1.40 mm, 30.00 mm])
    q32 = rect(2.02 mm, 0.42 mm, center: [0.80 mm, 30.00 mm])
    q33 = rect(0.42 mm, 0.42 mm, center: [2.80 mm, 30.00 mm])
    q34 = rect(0.82 mm, 0.42 mm, center: [3.80 mm, 30.00 mm])
    q35 = rect(0.82 mm, 0.42 mm, center: [5.00 mm, 30.00 mm])
    q36 = rect(0.42 mm, 0.42 mm, center: [6.00 mm, 30.00 mm])
    q37 = rect(0.42 mm, 0.42 mm, center: [7.60 mm, 30.00 mm])
    q38 = rect(1.62 mm, 0.42 mm, center: [9.00 mm, 30.00 mm])
    q39 = rect(1.62 mm, 0.42 mm, center: [-9.00 mm, 29.60 mm])
    q40 = rect(0.42 mm, 0.42 mm, center: [-7.60 mm, 29.60 mm])
    q41 = rect(0.42 mm, 0.42 mm, center: [-6.00 mm, 29.60 mm])
    q42 = rect(0.42 mm, 0.42 mm, center: [-5.20 mm, 29.60 mm])
    q43 = rect(1.22 mm, 0.42 mm, center: [-4.00 mm, 29.60 mm])
    q44 = rect(1.22 mm, 0.42 mm, center: [-1.60 mm, 29.60 mm])
    q45 = rect(1.22 mm, 0.42 mm, center: [0.00 mm, 29.60 mm])
    q46 = rect(0.42 mm, 0.42 mm, center: [1.20 mm, 29.60 mm])
    q47 = rect(0.42 mm, 0.42 mm, center: [3.20 mm, 29.60 mm])
    q48 = rect(0.42 mm, 0.42 mm, center: [4.40 mm, 29.60 mm])
    q49 = rect(0.42 mm, 0.42 mm, center: [5.20 mm, 29.60 mm])
    q50 = rect(0.42 mm, 0.42 mm, center: [6.00 mm, 29.60 mm])
    q51 = rect(0.42 mm, 0.42 mm, center: [7.60 mm, 29.60 mm])
    q52 = rect(1.62 mm, 0.42 mm, center: [9.00 mm, 29.60 mm])
    q53 = rect(1.62 mm, 0.42 mm, center: [-9.00 mm, 29.20 mm])
    q54 = rect(0.42 mm, 0.42 mm, center: [-7.60 mm, 29.20 mm])
    q55 = rect(0.42 mm, 0.42 mm, center: [-6.00 mm, 29.20 mm])
    q56 = rect(0.82 mm, 0.42 mm, center: [-5.00 mm, 29.20 mm])
    q57 = rect(0.42 mm, 0.42 mm, center: [-4.00 mm, 29.20 mm])
    q58 = rect(2.02 mm, 0.42 mm, center: [-2.40 mm, 29.20 mm])
    q59 = rect(0.42 mm, 0.42 mm, center: [-0.80 mm, 29.20 mm])
    q60 = rect(0.82 mm, 0.42 mm, center: [0.20 mm, 29.20 mm])
    q61 = rect(0.42 mm, 0.42 mm, center: [1.20 mm, 29.20 mm])
    q62 = rect(0.42 mm, 0.42 mm, center: [2.00 mm, 29.20 mm])
    q63 = rect(0.42 mm, 0.42 mm, center: [4.00 mm, 29.20 mm])
    q64 = rect(0.82 mm, 0.42 mm, center: [5.00 mm, 29.20 mm])
    q65 = rect(0.42 mm, 0.42 mm, center: [6.00 mm, 29.20 mm])
    q66 = rect(0.42 mm, 0.42 mm, center: [7.60 mm, 29.20 mm])
    q67 = rect(1.62 mm, 0.42 mm, center: [9.00 mm, 29.20 mm])
    q68 = rect(1.62 mm, 0.42 mm, center: [-9.00 mm, 28.80 mm])
    q69 = rect(2.02 mm, 0.42 mm, center: [-6.80 mm, 28.80 mm])
    q70 = rect(0.82 mm, 0.42 mm, center: [-5.00 mm, 28.80 mm])
    q71 = rect(2.02 mm, 0.42 mm, center: [-3.20 mm, 28.80 mm])
    q72 = rect(0.82 mm, 0.42 mm, center: [-1.00 mm, 28.80 mm])
    q73 = rect(0.42 mm, 0.42 mm, center: [0.40 mm, 28.80 mm])
    q74 = rect(0.82 mm, 0.42 mm, center: [1.40 mm, 28.80 mm])
    q75 = rect(0.82 mm, 0.42 mm, center: [2.60 mm, 28.80 mm])
    q76 = rect(0.82 mm, 0.42 mm, center: [3.80 mm, 28.80 mm])
    q77 = rect(0.82 mm, 0.42 mm, center: [5.00 mm, 28.80 mm])
    q78 = rect(2.02 mm, 0.42 mm, center: [6.80 mm, 28.80 mm])
    q79 = rect(1.62 mm, 0.42 mm, center: [9.00 mm, 28.80 mm])
    q80 = rect(1.62 mm, 0.42 mm, center: [-9.00 mm, 28.40 mm])
    q81 = rect(0.42 mm, 0.42 mm, center: [-5.20 mm, 28.40 mm])
    q82 = rect(0.42 mm, 0.42 mm, center: [-4.40 mm, 28.40 mm])
    q83 = rect(0.42 mm, 0.42 mm, center: [-3.60 mm, 28.40 mm])
    q84 = rect(0.42 mm, 0.42 mm, center: [-2.80 mm, 28.40 mm])
    q85 = rect(0.42 mm, 0.42 mm, center: [-2.00 mm, 28.40 mm])
    q86 = rect(0.42 mm, 0.42 mm, center: [-1.20 mm, 28.40 mm])
    q87 = rect(0.42 mm, 0.42 mm, center: [-0.40 mm, 28.40 mm])
    q88 = rect(0.42 mm, 0.42 mm, center: [0.40 mm, 28.40 mm])
    q89 = rect(0.42 mm, 0.42 mm, center: [1.20 mm, 28.40 mm])
    q90 = rect(0.42 mm, 0.42 mm, center: [2.00 mm, 28.40 mm])
    q91 = rect(0.42 mm, 0.42 mm, center: [2.80 mm, 28.40 mm])
    q92 = rect(0.42 mm, 0.42 mm, center: [3.60 mm, 28.40 mm])
    q93 = rect(0.42 mm, 0.42 mm, center: [4.40 mm, 28.40 mm])
    q94 = rect(0.42 mm, 0.42 mm, center: [5.20 mm, 28.40 mm])
    q95 = rect(1.62 mm, 0.42 mm, center: [9.00 mm, 28.40 mm])
    q96 = rect(4.82 mm, 0.42 mm, center: [-7.40 mm, 28.00 mm])
    q97 = rect(1.62 mm, 0.42 mm, center: [-3.00 mm, 28.00 mm])
    q98 = rect(1.22 mm, 0.42 mm, center: [0.00 mm, 28.00 mm])
    q99 = rect(0.82 mm, 0.42 mm, center: [1.80 mm, 28.00 mm])
    q100 = rect(0.82 mm, 0.42 mm, center: [4.20 mm, 28.00 mm])
    q101 = rect(4.82 mm, 0.42 mm, center: [7.40 mm, 28.00 mm])
    q102 = rect(1.62 mm, 0.42 mm, center: [-9.00 mm, 27.60 mm])
    q103 = rect(0.42 mm, 0.42 mm, center: [-7.60 mm, 27.60 mm])
    q104 = rect(0.42 mm, 0.42 mm, center: [-6.40 mm, 27.60 mm])
    q105 = rect(1.22 mm, 0.42 mm, center: [-4.40 mm, 27.60 mm])
    q106 = rect(2.02 mm, 0.42 mm, center: [-2.40 mm, 27.60 mm])
    q107 = rect(0.42 mm, 0.42 mm, center: [-0.80 mm, 27.60 mm])
    q108 = rect(0.42 mm, 0.42 mm, center: [0.00 mm, 27.60 mm])
    q109 = rect(2.42 mm, 0.42 mm, center: [1.80 mm, 27.60 mm])
    q110 = rect(0.42 mm, 0.42 mm, center: [3.60 mm, 27.60 mm])
    q111 = rect(0.42 mm, 0.42 mm, center: [5.20 mm, 27.60 mm])
    q112 = rect(0.82 mm, 0.42 mm, center: [6.20 mm, 27.60 mm])
    q113 = rect(0.42 mm, 0.42 mm, center: [7.20 mm, 27.60 mm])
    q114 = rect(1.62 mm, 0.42 mm, center: [9.00 mm, 27.60 mm])
    q115 = rect(1.62 mm, 0.42 mm, center: [-9.00 mm, 27.20 mm])
    q116 = rect(1.22 mm, 0.42 mm, center: [-6.00 mm, 27.20 mm])
    q117 = rect(0.82 mm, 0.42 mm, center: [-4.60 mm, 27.20 mm])
    q118 = rect(0.82 mm, 0.42 mm, center: [-3.40 mm, 27.20 mm])
    q119 = rect(0.82 mm, 0.42 mm, center: [-2.20 mm, 27.20 mm])
    q120 = rect(0.82 mm, 0.42 mm, center: [-1.00 mm, 27.20 mm])
    q121 = rect(0.42 mm, 0.42 mm, center: [0.40 mm, 27.20 mm])
    q122 = rect(0.42 mm, 0.42 mm, center: [1.60 mm, 27.20 mm])
    q123 = rect(1.22 mm, 0.42 mm, center: [3.20 mm, 27.20 mm])
    q124 = rect(0.42 mm, 0.42 mm, center: [4.40 mm, 27.20 mm])
    q125 = rect(0.42 mm, 0.42 mm, center: [7.60 mm, 27.20 mm])
    q126 = rect(1.62 mm, 0.42 mm, center: [9.00 mm, 27.20 mm])
    q127 = rect(1.62 mm, 0.42 mm, center: [-9.00 mm, 26.80 mm])
    q128 = rect(0.42 mm, 0.42 mm, center: [-7.60 mm, 26.80 mm])
    q129 = rect(0.42 mm, 0.42 mm, center: [-6.80 mm, 26.80 mm])
    q130 = rect(0.82 mm, 0.42 mm, center: [-4.60 mm, 26.80 mm])
    q131 = rect(1.22 mm, 0.42 mm, center: [-2.80 mm, 26.80 mm])
    q132 = rect(2.02 mm, 0.42 mm, center: [-0.80 mm, 26.80 mm])
    q133 = rect(0.42 mm, 0.42 mm, center: [1.60 mm, 26.80 mm])
    q134 = rect(0.82 mm, 0.42 mm, center: [2.60 mm, 26.80 mm])
    q135 = rect(0.82 mm, 0.42 mm, center: [4.60 mm, 26.80 mm])
    q136 = rect(0.82 mm, 0.42 mm, center: [6.20 mm, 26.80 mm])
    q137 = rect(2.02 mm, 0.42 mm, center: [8.80 mm, 26.80 mm])
    q138 = rect(1.62 mm, 0.42 mm, center: [-9.00 mm, 26.40 mm])
    q139 = rect(1.22 mm, 0.42 mm, center: [-5.20 mm, 26.40 mm])
    q140 = rect(0.42 mm, 0.42 mm, center: [-3.60 mm, 26.40 mm])
    q141 = rect(0.82 mm, 0.42 mm, center: [-2.60 mm, 26.40 mm])
    q142 = rect(0.82 mm, 0.42 mm, center: [-1.40 mm, 26.40 mm])
    q143 = rect(0.42 mm, 0.42 mm, center: [-0.40 mm, 26.40 mm])
    q144 = rect(0.82 mm, 0.42 mm, center: [0.60 mm, 26.40 mm])
    q145 = rect(1.62 mm, 0.42 mm, center: [3.40 mm, 26.40 mm])
    q146 = rect(0.42 mm, 0.42 mm, center: [5.60 mm, 26.40 mm])
    q147 = rect(1.62 mm, 0.42 mm, center: [7.00 mm, 26.40 mm])
    q148 = rect(1.62 mm, 0.42 mm, center: [9.00 mm, 26.40 mm])
    q149 = rect(1.62 mm, 0.42 mm, center: [-9.00 mm, 26.00 mm])
    q150 = rect(1.22 mm, 0.42 mm, center: [-6.80 mm, 26.00 mm])
    q151 = rect(0.42 mm, 0.42 mm, center: [-5.20 mm, 26.00 mm])
    q152 = rect(0.42 mm, 0.42 mm, center: [-4.00 mm, 26.00 mm])
    q153 = rect(0.42 mm, 0.42 mm, center: [-2.40 mm, 26.00 mm])
    q154 = rect(0.42 mm, 0.42 mm, center: [-1.60 mm, 26.00 mm])
    q155 = rect(1.22 mm, 0.42 mm, center: [0.00 mm, 26.00 mm])
    q156 = rect(0.42 mm, 0.42 mm, center: [3.20 mm, 26.00 mm])
    q157 = rect(0.42 mm, 0.42 mm, center: [4.00 mm, 26.00 mm])
    q158 = rect(1.62 mm, 0.42 mm, center: [5.80 mm, 26.00 mm])
    q159 = rect(0.42 mm, 0.42 mm, center: [7.20 mm, 26.00 mm])
    q160 = rect(2.02 mm, 0.42 mm, center: [8.80 mm, 26.00 mm])
    q161 = rect(1.62 mm, 0.42 mm, center: [-9.00 mm, 25.60 mm])
    q162 = rect(0.82 mm, 0.42 mm, center: [-6.60 mm, 25.60 mm])
    q163 = rect(0.42 mm, 0.42 mm, center: [-5.60 mm, 25.60 mm])
    q164 = rect(2.02 mm, 0.42 mm, center: [-4.00 mm, 25.60 mm])
    q165 = rect(0.42 mm, 0.42 mm, center: [-1.60 mm, 25.60 mm])
    q166 = rect(0.42 mm, 0.42 mm, center: [-0.80 mm, 25.60 mm])
    q167 = rect(0.42 mm, 0.42 mm, center: [0.00 mm, 25.60 mm])
    q168 = rect(0.82 mm, 0.42 mm, center: [1.00 mm, 25.60 mm])
    q169 = rect(0.42 mm, 0.42 mm, center: [2.00 mm, 25.60 mm])
    q170 = rect(0.82 mm, 0.42 mm, center: [3.80 mm, 25.60 mm])
    q171 = rect(0.42 mm, 0.42 mm, center: [5.20 mm, 25.60 mm])
    q172 = rect(1.22 mm, 0.42 mm, center: [6.40 mm, 25.60 mm])
    q173 = rect(0.42 mm, 0.42 mm, center: [7.60 mm, 25.60 mm])
    q174 = rect(1.62 mm, 0.42 mm, center: [9.00 mm, 25.60 mm])
    q175 = rect(2.02 mm, 0.42 mm, center: [-8.80 mm, 25.20 mm])
    q176 = rect(1.22 mm, 0.42 mm, center: [-6.40 mm, 25.20 mm])
    q177 = rect(0.82 mm, 0.42 mm, center: [-4.60 mm, 25.20 mm])
    q178 = rect(0.82 mm, 0.42 mm, center: [-3.40 mm, 25.20 mm])
    q179 = rect(0.42 mm, 0.42 mm, center: [-2.40 mm, 25.20 mm])
    q180 = rect(0.82 mm, 0.42 mm, center: [-1.00 mm, 25.20 mm])
    q181 = rect(0.82 mm, 0.42 mm, center: [1.40 mm, 25.20 mm])
    q182 = rect(0.82 mm, 0.42 mm, center: [2.60 mm, 25.20 mm])
    q183 = rect(0.42 mm, 0.42 mm, center: [3.60 mm, 25.20 mm])
    q184 = rect(0.82 mm, 0.42 mm, center: [5.00 mm, 25.20 mm])
    q185 = rect(0.82 mm, 0.42 mm, center: [6.20 mm, 25.20 mm])
    q186 = rect(0.82 mm, 0.42 mm, center: [7.40 mm, 25.20 mm])
    q187 = rect(1.62 mm, 0.42 mm, center: [9.00 mm, 25.20 mm])
    q188 = rect(1.62 mm, 0.42 mm, center: [-9.00 mm, 24.80 mm])
    q189 = rect(0.82 mm, 0.42 mm, center: [-6.60 mm, 24.80 mm])
    q190 = rect(0.42 mm, 0.42 mm, center: [-5.60 mm, 24.80 mm])
    q191 = rect(0.42 mm, 0.42 mm, center: [-4.80 mm, 24.80 mm])
    q192 = rect(0.42 mm, 0.42 mm, center: [-3.60 mm, 24.80 mm])
    q193 = rect(0.42 mm, 0.42 mm, center: [-1.20 mm, 24.80 mm])
    q194 = rect(0.82 mm, 0.42 mm, center: [-0.20 mm, 24.80 mm])
    q195 = rect(0.42 mm, 0.42 mm, center: [0.80 mm, 24.80 mm])
    q196 = rect(0.82 mm, 0.42 mm, center: [2.20 mm, 24.80 mm])
    q197 = rect(0.42 mm, 0.42 mm, center: [3.60 mm, 24.80 mm])
    q198 = rect(0.82 mm, 0.42 mm, center: [4.60 mm, 24.80 mm])
    q199 = rect(0.42 mm, 0.42 mm, center: [5.60 mm, 24.80 mm])
    q200 = rect(0.42 mm, 0.42 mm, center: [6.40 mm, 24.80 mm])
    q201 = rect(0.42 mm, 0.42 mm, center: [7.20 mm, 24.80 mm])
    q202 = rect(2.02 mm, 0.42 mm, center: [8.80 mm, 24.80 mm])
    q203 = rect(1.62 mm, 0.42 mm, center: [-9.00 mm, 24.40 mm])
    q204 = rect(0.82 mm, 0.42 mm, center: [-6.60 mm, 24.40 mm])
    q205 = rect(0.42 mm, 0.42 mm, center: [-4.80 mm, 24.40 mm])
    q206 = rect(2.02 mm, 0.42 mm, center: [-2.00 mm, 24.40 mm])
    q207 = rect(0.42 mm, 0.42 mm, center: [0.80 mm, 24.40 mm])
    q208 = rect(0.42 mm, 0.42 mm, center: [1.60 mm, 24.40 mm])
    q209 = rect(0.42 mm, 0.42 mm, center: [2.40 mm, 24.40 mm])
    q210 = rect(2.02 mm, 0.42 mm, center: [4.00 mm, 24.40 mm])
    q211 = rect(0.42 mm, 0.42 mm, center: [5.60 mm, 24.40 mm])
    q212 = rect(0.82 mm, 0.42 mm, center: [7.40 mm, 24.40 mm])
    q213 = rect(1.62 mm, 0.42 mm, center: [9.00 mm, 24.40 mm])
    q214 = rect(2.02 mm, 0.42 mm, center: [-8.80 mm, 24.00 mm])
    q215 = rect(0.42 mm, 0.42 mm, center: [-5.60 mm, 24.00 mm])
    q216 = rect(0.42 mm, 0.42 mm, center: [-4.80 mm, 24.00 mm])
    q217 = rect(1.62 mm, 0.42 mm, center: [-3.40 mm, 24.00 mm])
    q218 = rect(2.02 mm, 0.42 mm, center: [-1.20 mm, 24.00 mm])
    q219 = rect(0.42 mm, 0.42 mm, center: [0.40 mm, 24.00 mm])
    q220 = rect(0.42 mm, 0.42 mm, center: [2.40 mm, 24.00 mm])
    q221 = rect(0.42 mm, 0.42 mm, center: [3.60 mm, 24.00 mm])
    q222 = rect(0.82 mm, 0.42 mm, center: [4.60 mm, 24.00 mm])
    q223 = rect(0.82 mm, 0.42 mm, center: [6.20 mm, 24.00 mm])
    q224 = rect(2.82 mm, 0.42 mm, center: [8.40 mm, 24.00 mm])
    q225 = rect(2.02 mm, 0.42 mm, center: [-8.80 mm, 23.60 mm])
    q226 = rect(0.42 mm, 0.42 mm, center: [-7.20 mm, 23.60 mm])
    q227 = rect(0.42 mm, 0.42 mm, center: [-6.40 mm, 23.60 mm])
    q228 = rect(0.42 mm, 0.42 mm, center: [-4.80 mm, 23.60 mm])
    q229 = rect(0.82 mm, 0.42 mm, center: [-3.80 mm, 23.60 mm])
    q230 = rect(1.62 mm, 0.42 mm, center: [-1.80 mm, 23.60 mm])
    q231 = rect(0.82 mm, 0.42 mm, center: [-0.20 mm, 23.60 mm])
    q232 = rect(0.82 mm, 0.42 mm, center: [1.40 mm, 23.60 mm])
    q233 = rect(0.42 mm, 0.42 mm, center: [2.40 mm, 23.60 mm])
    q234 = rect(0.42 mm, 0.42 mm, center: [3.60 mm, 23.60 mm])
    q235 = rect(0.42 mm, 0.42 mm, center: [4.40 mm, 23.60 mm])
    q236 = rect(0.42 mm, 0.42 mm, center: [5.60 mm, 23.60 mm])
    q237 = rect(1.22 mm, 0.42 mm, center: [6.80 mm, 23.60 mm])
    q238 = rect(2.02 mm, 0.42 mm, center: [8.80 mm, 23.60 mm])
    q239 = rect(2.02 mm, 0.42 mm, center: [-8.80 mm, 23.20 mm])
    q240 = rect(0.42 mm, 0.42 mm, center: [-6.80 mm, 23.20 mm])
    q241 = rect(1.22 mm, 0.42 mm, center: [-5.20 mm, 23.20 mm])
    q242 = rect(0.82 mm, 0.42 mm, center: [-3.80 mm, 23.20 mm])
    q243 = rect(0.42 mm, 0.42 mm, center: [-1.60 mm, 23.20 mm])
    q244 = rect(2.42 mm, 0.42 mm, center: [0.20 mm, 23.20 mm])
    q245 = rect(0.82 mm, 0.42 mm, center: [2.20 mm, 23.20 mm])
    q246 = rect(0.42 mm, 0.42 mm, center: [3.20 mm, 23.20 mm])
    q247 = rect(1.22 mm, 0.42 mm, center: [4.40 mm, 23.20 mm])
    q248 = rect(1.22 mm, 0.42 mm, center: [6.00 mm, 23.20 mm])
    q249 = rect(2.02 mm, 0.42 mm, center: [8.80 mm, 23.20 mm])
    q250 = rect(1.62 mm, 0.42 mm, center: [-9.00 mm, 22.80 mm])
    q251 = rect(1.62 mm, 0.42 mm, center: [-6.60 mm, 22.80 mm])
    q252 = rect(0.42 mm, 0.42 mm, center: [-4.00 mm, 22.80 mm])
    q253 = rect(0.42 mm, 0.42 mm, center: [-3.20 mm, 22.80 mm])
    q254 = rect(2.02 mm, 0.42 mm, center: [-0.80 mm, 22.80 mm])
    q255 = rect(1.62 mm, 0.42 mm, center: [1.40 mm, 22.80 mm])
    q256 = rect(0.42 mm, 0.42 mm, center: [2.80 mm, 22.80 mm])
    q257 = rect(0.82 mm, 0.42 mm, center: [4.60 mm, 22.80 mm])
    q258 = rect(0.42 mm, 0.42 mm, center: [6.00 mm, 22.80 mm])
    q259 = rect(0.42 mm, 0.42 mm, center: [6.80 mm, 22.80 mm])
    q260 = rect(0.42 mm, 0.42 mm, center: [7.60 mm, 22.80 mm])
    q261 = rect(1.62 mm, 0.42 mm, center: [9.00 mm, 22.80 mm])
    q262 = rect(1.62 mm, 0.42 mm, center: [-9.00 mm, 22.40 mm])
    q263 = rect(0.42 mm, 0.42 mm, center: [-7.60 mm, 22.40 mm])
    q264 = rect(0.42 mm, 0.42 mm, center: [-6.80 mm, 22.40 mm])
    q265 = rect(0.82 mm, 0.42 mm, center: [-5.80 mm, 22.40 mm])
    q266 = rect(0.42 mm, 0.42 mm, center: [-4.80 mm, 22.40 mm])
    q267 = rect(0.42 mm, 0.42 mm, center: [-4.00 mm, 22.40 mm])
    q268 = rect(0.42 mm, 0.42 mm, center: [-3.20 mm, 22.40 mm])
    q269 = rect(0.42 mm, 0.42 mm, center: [0.80 mm, 22.40 mm])
    q270 = rect(0.42 mm, 0.42 mm, center: [2.00 mm, 22.40 mm])
    q271 = rect(0.42 mm, 0.42 mm, center: [2.80 mm, 22.40 mm])
    q272 = rect(0.42 mm, 0.42 mm, center: [4.80 mm, 22.40 mm])
    q273 = rect(0.42 mm, 0.42 mm, center: [7.20 mm, 22.40 mm])
    q274 = rect(2.02 mm, 0.42 mm, center: [8.80 mm, 22.40 mm])
    q275 = rect(1.62 mm, 0.42 mm, center: [-9.00 mm, 22.00 mm])
    q276 = rect(0.82 mm, 0.42 mm, center: [-7.00 mm, 22.00 mm])
    q277 = rect(0.42 mm, 0.42 mm, center: [-6.00 mm, 22.00 mm])
    q278 = rect(0.82 mm, 0.42 mm, center: [-4.60 mm, 22.00 mm])
    q279 = rect(1.62 mm, 0.42 mm, center: [-3.00 mm, 22.00 mm])
    q280 = rect(1.62 mm, 0.42 mm, center: [-1.00 mm, 22.00 mm])
    q281 = rect(0.82 mm, 0.42 mm, center: [0.60 mm, 22.00 mm])
    q282 = rect(0.82 mm, 0.42 mm, center: [1.80 mm, 22.00 mm])
    q283 = rect(0.42 mm, 0.42 mm, center: [2.80 mm, 22.00 mm])
    q284 = rect(0.82 mm, 0.42 mm, center: [4.20 mm, 22.00 mm])
    q285 = rect(0.82 mm, 0.42 mm, center: [5.40 mm, 22.00 mm])
    q286 = rect(0.42 mm, 0.42 mm, center: [6.40 mm, 22.00 mm])
    q287 = rect(2.02 mm, 0.42 mm, center: [8.80 mm, 22.00 mm])
    q288 = rect(2.82 mm, 0.42 mm, center: [-8.40 mm, 21.60 mm])
    q289 = rect(0.82 mm, 0.42 mm, center: [-5.40 mm, 21.60 mm])
    q290 = rect(0.82 mm, 0.42 mm, center: [-4.20 mm, 21.60 mm])
    q291 = rect(2.82 mm, 0.42 mm, center: [-0.80 mm, 21.60 mm])
    q292 = rect(0.42 mm, 0.42 mm, center: [1.60 mm, 21.60 mm])
    q293 = rect(3.62 mm, 0.42 mm, center: [4.00 mm, 21.60 mm])
    q294 = rect(0.42 mm, 0.42 mm, center: [6.40 mm, 21.60 mm])
    q295 = rect(0.82 mm, 0.42 mm, center: [7.40 mm, 21.60 mm])
    q296 = rect(1.62 mm, 0.42 mm, center: [9.00 mm, 21.60 mm])
    q297 = rect(1.62 mm, 0.42 mm, center: [-9.00 mm, 21.20 mm])
    q298 = rect(0.82 mm, 0.42 mm, center: [-6.60 mm, 21.20 mm])
    q299 = rect(0.42 mm, 0.42 mm, center: [-5.20 mm, 21.20 mm])
    q300 = rect(0.42 mm, 0.42 mm, center: [-4.00 mm, 21.20 mm])
    q301 = rect(0.82 mm, 0.42 mm, center: [-3.00 mm, 21.20 mm])
    q302 = rect(0.42 mm, 0.42 mm, center: [-2.00 mm, 21.20 mm])
    q303 = rect(0.42 mm, 0.42 mm, center: [-0.40 mm, 21.20 mm])
    q304 = rect(0.42 mm, 0.42 mm, center: [0.40 mm, 21.20 mm])
    q305 = rect(0.42 mm, 0.42 mm, center: [1.20 mm, 21.20 mm])
    q306 = rect(0.42 mm, 0.42 mm, center: [2.40 mm, 21.20 mm])
    q307 = rect(1.22 mm, 0.42 mm, center: [3.60 mm, 21.20 mm])
    q308 = rect(0.42 mm, 0.42 mm, center: [4.80 mm, 21.20 mm])
    q309 = rect(0.42 mm, 0.42 mm, center: [5.60 mm, 21.20 mm])
    q310 = rect(0.82 mm, 0.42 mm, center: [6.60 mm, 21.20 mm])
    q311 = rect(1.62 mm, 0.42 mm, center: [9.00 mm, 21.20 mm])
    q312 = rect(5.22 mm, 0.42 mm, center: [-7.20 mm, 20.80 mm])
    q313 = rect(0.42 mm, 0.42 mm, center: [-4.00 mm, 20.80 mm])
    q314 = rect(0.42 mm, 0.42 mm, center: [-2.80 mm, 20.80 mm])
    q315 = rect(0.42 mm, 0.42 mm, center: [-0.80 mm, 20.80 mm])
    q316 = rect(0.82 mm, 0.42 mm, center: [0.20 mm, 20.80 mm])
    q317 = rect(0.42 mm, 0.42 mm, center: [1.20 mm, 20.80 mm])
    q318 = rect(0.82 mm, 0.42 mm, center: [2.60 mm, 20.80 mm])
    q319 = rect(0.42 mm, 0.42 mm, center: [4.00 mm, 20.80 mm])
    q320 = rect(0.42 mm, 0.42 mm, center: [5.20 mm, 20.80 mm])
    q321 = rect(1.22 mm, 0.42 mm, center: [6.40 mm, 20.80 mm])
    q322 = rect(0.42 mm, 0.42 mm, center: [7.60 mm, 20.80 mm])
    q323 = rect(1.62 mm, 0.42 mm, center: [9.00 mm, 20.80 mm])
    q324 = rect(2.02 mm, 0.42 mm, center: [-8.80 mm, 20.40 mm])
    q325 = rect(0.82 mm, 0.42 mm, center: [-6.20 mm, 20.40 mm])
    q326 = rect(0.82 mm, 0.42 mm, center: [-4.60 mm, 20.40 mm])
    q327 = rect(1.22 mm, 0.42 mm, center: [-3.20 mm, 20.40 mm])
    q328 = rect(0.42 mm, 0.42 mm, center: [-2.00 mm, 20.40 mm])
    q329 = rect(0.82 mm, 0.42 mm, center: [-1.00 mm, 20.40 mm])
    q330 = rect(2.02 mm, 0.42 mm, center: [1.20 mm, 20.40 mm])
    q331 = rect(0.42 mm, 0.42 mm, center: [2.80 mm, 20.40 mm])
    q332 = rect(0.42 mm, 0.42 mm, center: [3.60 mm, 20.40 mm])
    q333 = rect(0.82 mm, 0.42 mm, center: [5.80 mm, 20.40 mm])
    q334 = rect(0.42 mm, 0.42 mm, center: [6.80 mm, 20.40 mm])
    q335 = rect(0.42 mm, 0.42 mm, center: [7.60 mm, 20.40 mm])
    q336 = rect(1.62 mm, 0.42 mm, center: [9.00 mm, 20.40 mm])
    q337 = rect(3.22 mm, 0.42 mm, center: [-8.20 mm, 20.00 mm])
    q338 = rect(0.42 mm, 0.42 mm, center: [-5.60 mm, 20.00 mm])
    q339 = rect(1.22 mm, 0.42 mm, center: [-4.40 mm, 20.00 mm])
    q340 = rect(0.42 mm, 0.42 mm, center: [-2.00 mm, 20.00 mm])
    q341 = rect(0.42 mm, 0.42 mm, center: [-1.20 mm, 20.00 mm])
    q342 = rect(0.82 mm, 0.42 mm, center: [-0.20 mm, 20.00 mm])
    q343 = rect(0.82 mm, 0.42 mm, center: [1.00 mm, 20.00 mm])
    q344 = rect(1.22 mm, 0.42 mm, center: [2.40 mm, 20.00 mm])
    q345 = rect(0.82 mm, 0.42 mm, center: [3.80 mm, 20.00 mm])
    q346 = rect(0.42 mm, 0.42 mm, center: [4.80 mm, 20.00 mm])
    q347 = rect(0.82 mm, 0.42 mm, center: [5.80 mm, 20.00 mm])
    q348 = rect(2.82 mm, 0.42 mm, center: [8.40 mm, 20.00 mm])
    q349 = rect(1.62 mm, 0.42 mm, center: [-9.00 mm, 19.60 mm])
    q350 = rect(2.02 mm, 0.42 mm, center: [-6.80 mm, 19.60 mm])
    q351 = rect(0.82 mm, 0.42 mm, center: [-5.00 mm, 19.60 mm])
    q352 = rect(0.82 mm, 0.42 mm, center: [-3.00 mm, 19.60 mm])
    q353 = rect(1.22 mm, 0.42 mm, center: [-0.80 mm, 19.60 mm])
    q354 = rect(0.42 mm, 0.42 mm, center: [1.60 mm, 19.60 mm])
    q355 = rect(0.82 mm, 0.42 mm, center: [3.40 mm, 19.60 mm])
    q356 = rect(0.42 mm, 0.42 mm, center: [4.40 mm, 19.60 mm])
    q357 = rect(0.42 mm, 0.42 mm, center: [5.60 mm, 19.60 mm])
    q358 = rect(0.42 mm, 0.42 mm, center: [6.80 mm, 19.60 mm])
    q359 = rect(2.02 mm, 0.42 mm, center: [8.80 mm, 19.60 mm])
    q360 = rect(2.02 mm, 0.42 mm, center: [-8.80 mm, 19.20 mm])
    q361 = rect(2.42 mm, 0.42 mm, center: [-5.40 mm, 19.20 mm])
    q362 = rect(1.22 mm, 0.42 mm, center: [-2.00 mm, 19.20 mm])
    q363 = rect(0.42 mm, 0.42 mm, center: [-0.40 mm, 19.20 mm])
    q364 = rect(0.42 mm, 0.42 mm, center: [0.40 mm, 19.20 mm])
    q365 = rect(0.82 mm, 0.42 mm, center: [2.20 mm, 19.20 mm])
    q366 = rect(2.02 mm, 0.42 mm, center: [4.00 mm, 19.20 mm])
    q367 = rect(0.42 mm, 0.42 mm, center: [5.60 mm, 19.20 mm])
    q368 = rect(1.22 mm, 0.42 mm, center: [6.80 mm, 19.20 mm])
    q369 = rect(2.02 mm, 0.42 mm, center: [8.80 mm, 19.20 mm])
    q370 = rect(1.62 mm, 0.42 mm, center: [-9.00 mm, 18.80 mm])
    q371 = rect(0.42 mm, 0.42 mm, center: [-7.60 mm, 18.80 mm])
    q372 = rect(0.42 mm, 0.42 mm, center: [-6.40 mm, 18.80 mm])
    q373 = rect(0.42 mm, 0.42 mm, center: [-4.80 mm, 18.80 mm])
    q374 = rect(0.82 mm, 0.42 mm, center: [-3.40 mm, 18.80 mm])
    q375 = rect(0.42 mm, 0.42 mm, center: [-1.60 mm, 18.80 mm])
    q376 = rect(0.82 mm, 0.42 mm, center: [-0.20 mm, 18.80 mm])
    q377 = rect(0.82 mm, 0.42 mm, center: [1.00 mm, 18.80 mm])
    q378 = rect(0.42 mm, 0.42 mm, center: [3.20 mm, 18.80 mm])
    q379 = rect(0.42 mm, 0.42 mm, center: [4.40 mm, 18.80 mm])
    q380 = rect(0.42 mm, 0.42 mm, center: [5.60 mm, 18.80 mm])
    q381 = rect(2.02 mm, 0.42 mm, center: [8.80 mm, 18.80 mm])
    q382 = rect(2.42 mm, 0.42 mm, center: [-8.60 mm, 18.40 mm])
    q383 = rect(0.42 mm, 0.42 mm, center: [-6.80 mm, 18.40 mm])
    q384 = rect(1.62 mm, 0.42 mm, center: [-5.40 mm, 18.40 mm])
    q385 = rect(0.42 mm, 0.42 mm, center: [-4.00 mm, 18.40 mm])
    q386 = rect(0.42 mm, 0.42 mm, center: [-2.80 mm, 18.40 mm])
    q387 = rect(0.82 mm, 0.42 mm, center: [0.60 mm, 18.40 mm])
    q388 = rect(1.62 mm, 0.42 mm, center: [2.20 mm, 18.40 mm])
    q389 = rect(2.02 mm, 0.42 mm, center: [4.80 mm, 18.40 mm])
    q390 = rect(2.02 mm, 0.42 mm, center: [8.80 mm, 18.40 mm])
    q391 = rect(2.02 mm, 0.42 mm, center: [-8.80 mm, 18.00 mm])
    q392 = rect(0.82 mm, 0.42 mm, center: [-7.00 mm, 18.00 mm])
    q393 = rect(0.42 mm, 0.42 mm, center: [-4.80 mm, 18.00 mm])
    q394 = rect(0.42 mm, 0.42 mm, center: [-4.00 mm, 18.00 mm])
    q395 = rect(1.22 mm, 0.42 mm, center: [-2.80 mm, 18.00 mm])
    q396 = rect(0.42 mm, 0.42 mm, center: [0.00 mm, 18.00 mm])
    q397 = rect(0.82 mm, 0.42 mm, center: [1.00 mm, 18.00 mm])
    q398 = rect(0.42 mm, 0.42 mm, center: [2.00 mm, 18.00 mm])
    q399 = rect(0.82 mm, 0.42 mm, center: [3.00 mm, 18.00 mm])
    q400 = rect(0.42 mm, 0.42 mm, center: [4.00 mm, 18.00 mm])
    q401 = rect(0.42 mm, 0.42 mm, center: [6.80 mm, 18.00 mm])
    q402 = rect(0.42 mm, 0.42 mm, center: [7.60 mm, 18.00 mm])
    q403 = rect(1.62 mm, 0.42 mm, center: [9.00 mm, 18.00 mm])
    q404 = rect(4.82 mm, 0.42 mm, center: [-7.40 mm, 17.60 mm])
    q405 = rect(1.22 mm, 0.42 mm, center: [-4.00 mm, 17.60 mm])
    q406 = rect(0.42 mm, 0.42 mm, center: [-2.80 mm, 17.60 mm])
    q407 = rect(0.82 mm, 0.42 mm, center: [-1.80 mm, 17.60 mm])
    q408 = rect(0.42 mm, 0.42 mm, center: [0.80 mm, 17.60 mm])
    q409 = rect(0.42 mm, 0.42 mm, center: [1.60 mm, 17.60 mm])
    q410 = rect(1.22 mm, 0.42 mm, center: [2.80 mm, 17.60 mm])
    q411 = rect(0.42 mm, 0.42 mm, center: [4.40 mm, 17.60 mm])
    q412 = rect(1.22 mm, 0.42 mm, center: [5.60 mm, 17.60 mm])
    q413 = rect(1.22 mm, 0.42 mm, center: [7.20 mm, 17.60 mm])
    q414 = rect(1.62 mm, 0.42 mm, center: [9.00 mm, 17.60 mm])
    q415 = rect(1.62 mm, 0.42 mm, center: [-9.00 mm, 17.20 mm])
    q416 = rect(0.42 mm, 0.42 mm, center: [-5.20 mm, 17.20 mm])
    q417 = rect(0.42 mm, 0.42 mm, center: [-4.40 mm, 17.20 mm])
    q418 = rect(0.42 mm, 0.42 mm, center: [-3.60 mm, 17.20 mm])
    q419 = rect(2.02 mm, 0.42 mm, center: [-2.00 mm, 17.20 mm])
    q420 = rect(1.22 mm, 0.42 mm, center: [0.00 mm, 17.20 mm])
    q421 = rect(0.42 mm, 0.42 mm, center: [1.60 mm, 17.20 mm])
    q422 = rect(1.22 mm, 0.42 mm, center: [3.20 mm, 17.20 mm])
    q423 = rect(0.42 mm, 0.42 mm, center: [4.40 mm, 17.20 mm])
    q424 = rect(0.42 mm, 0.42 mm, center: [5.20 mm, 17.20 mm])
    q425 = rect(0.42 mm, 0.42 mm, center: [6.00 mm, 17.20 mm])
    q426 = rect(2.82 mm, 0.42 mm, center: [8.40 mm, 17.20 mm])
    q427 = rect(1.62 mm, 0.42 mm, center: [-9.00 mm, 16.80 mm])
    q428 = rect(2.02 mm, 0.42 mm, center: [-6.80 mm, 16.80 mm])
    q429 = rect(0.42 mm, 0.42 mm, center: [-5.20 mm, 16.80 mm])
    q430 = rect(0.82 mm, 0.42 mm, center: [-4.20 mm, 16.80 mm])
    q431 = rect(0.82 mm, 0.42 mm, center: [-3.00 mm, 16.80 mm])
    q432 = rect(2.42 mm, 0.42 mm, center: [0.20 mm, 16.80 mm])
    q433 = rect(0.82 mm, 0.42 mm, center: [2.60 mm, 16.80 mm])
    q434 = rect(0.42 mm, 0.42 mm, center: [3.60 mm, 16.80 mm])
    q435 = rect(0.42 mm, 0.42 mm, center: [4.40 mm, 16.80 mm])
    q436 = rect(1.22 mm, 0.42 mm, center: [5.60 mm, 16.80 mm])
    q437 = rect(1.22 mm, 0.42 mm, center: [7.20 mm, 16.80 mm])
    q438 = rect(1.62 mm, 0.42 mm, center: [9.00 mm, 16.80 mm])
    q439 = rect(1.62 mm, 0.42 mm, center: [-9.00 mm, 16.40 mm])
    q440 = rect(0.42 mm, 0.42 mm, center: [-7.60 mm, 16.40 mm])
    q441 = rect(0.42 mm, 0.42 mm, center: [-6.00 mm, 16.40 mm])
    q442 = rect(0.82 mm, 0.42 mm, center: [-5.00 mm, 16.40 mm])
    q443 = rect(0.82 mm, 0.42 mm, center: [-3.80 mm, 16.40 mm])
    q444 = rect(0.42 mm, 0.42 mm, center: [-2.40 mm, 16.40 mm])
    q445 = rect(1.22 mm, 0.42 mm, center: [-1.20 mm, 16.40 mm])
    q446 = rect(0.42 mm, 0.42 mm, center: [0.40 mm, 16.40 mm])
    q447 = rect(0.82 mm, 0.42 mm, center: [1.40 mm, 16.40 mm])
    q448 = rect(0.42 mm, 0.42 mm, center: [2.40 mm, 16.40 mm])
    q449 = rect(0.42 mm, 0.42 mm, center: [3.20 mm, 16.40 mm])
    q450 = rect(0.82 mm, 0.42 mm, center: [4.20 mm, 16.40 mm])
    q451 = rect(2.02 mm, 0.42 mm, center: [8.80 mm, 16.40 mm])
    q452 = rect(1.62 mm, 0.42 mm, center: [-9.00 mm, 16.00 mm])
    q453 = rect(0.42 mm, 0.42 mm, center: [-7.60 mm, 16.00 mm])
    q454 = rect(0.42 mm, 0.42 mm, center: [-6.00 mm, 16.00 mm])
    q455 = rect(0.42 mm, 0.42 mm, center: [-5.20 mm, 16.00 mm])
    q456 = rect(1.22 mm, 0.42 mm, center: [-4.00 mm, 16.00 mm])
    q457 = rect(1.22 mm, 0.42 mm, center: [-2.40 mm, 16.00 mm])
    q458 = rect(0.82 mm, 0.42 mm, center: [-1.00 mm, 16.00 mm])
    q459 = rect(0.82 mm, 0.42 mm, center: [0.20 mm, 16.00 mm])
    q460 = rect(1.22 mm, 0.42 mm, center: [1.60 mm, 16.00 mm])
    q461 = rect(1.22 mm, 0.42 mm, center: [4.00 mm, 16.00 mm])
    q462 = rect(0.42 mm, 0.42 mm, center: [5.60 mm, 16.00 mm])
    q463 = rect(0.82 mm, 0.42 mm, center: [6.60 mm, 16.00 mm])
    q464 = rect(0.42 mm, 0.42 mm, center: [7.60 mm, 16.00 mm])
    q465 = rect(1.62 mm, 0.42 mm, center: [9.00 mm, 16.00 mm])
    q466 = rect(1.62 mm, 0.42 mm, center: [-9.00 mm, 15.60 mm])
    q467 = rect(0.42 mm, 0.42 mm, center: [-7.60 mm, 15.60 mm])
    q468 = rect(0.42 mm, 0.42 mm, center: [-6.00 mm, 15.60 mm])
    q469 = rect(0.42 mm, 0.42 mm, center: [-5.20 mm, 15.60 mm])
    q470 = rect(0.82 mm, 0.42 mm, center: [-4.20 mm, 15.60 mm])
    q471 = rect(0.42 mm, 0.42 mm, center: [-2.80 mm, 15.60 mm])
    q472 = rect(1.22 mm, 0.42 mm, center: [-1.60 mm, 15.60 mm])
    q473 = rect(0.82 mm, 0.42 mm, center: [1.40 mm, 15.60 mm])
    q474 = rect(0.82 mm, 0.42 mm, center: [2.60 mm, 15.60 mm])
    q475 = rect(0.82 mm, 0.42 mm, center: [5.00 mm, 15.60 mm])
    q476 = rect(0.42 mm, 0.42 mm, center: [6.40 mm, 15.60 mm])
    q477 = rect(0.42 mm, 0.42 mm, center: [7.20 mm, 15.60 mm])
    q478 = rect(1.62 mm, 0.42 mm, center: [9.00 mm, 15.60 mm])
    q479 = rect(1.62 mm, 0.42 mm, center: [-9.00 mm, 15.20 mm])
    q480 = rect(2.02 mm, 0.42 mm, center: [-6.80 mm, 15.20 mm])
    q481 = rect(1.22 mm, 0.42 mm, center: [-4.80 mm, 15.20 mm])
    q482 = rect(1.22 mm, 0.42 mm, center: [-1.60 mm, 15.20 mm])
    q483 = rect(0.42 mm, 0.42 mm, center: [0.00 mm, 15.20 mm])
    q484 = rect(0.82 mm, 0.42 mm, center: [1.00 mm, 15.20 mm])
    q485 = rect(0.42 mm, 0.42 mm, center: [2.00 mm, 15.20 mm])
    q486 = rect(0.82 mm, 0.42 mm, center: [3.80 mm, 15.20 mm])
    q487 = rect(0.42 mm, 0.42 mm, center: [5.60 mm, 15.20 mm])
    q488 = rect(0.42 mm, 0.42 mm, center: [7.20 mm, 15.20 mm])
    q489 = rect(2.02 mm, 0.42 mm, center: [8.80 mm, 15.20 mm])
    q490 = rect(1.62 mm, 0.42 mm, center: [-9.00 mm, 14.80 mm])
    q491 = rect(0.42 mm, 0.42 mm, center: [-5.20 mm, 14.80 mm])
    q492 = rect(0.42 mm, 0.42 mm, center: [-4.40 mm, 14.80 mm])
    q493 = rect(0.82 mm, 0.42 mm, center: [-3.40 mm, 14.80 mm])
    q494 = rect(0.42 mm, 0.42 mm, center: [-2.00 mm, 14.80 mm])
    q495 = rect(0.42 mm, 0.42 mm, center: [1.60 mm, 14.80 mm])
    q496 = rect(0.42 mm, 0.42 mm, center: [3.20 mm, 14.80 mm])
    q497 = rect(0.82 mm, 0.42 mm, center: [7.00 mm, 14.80 mm])
    q498 = rect(2.02 mm, 0.42 mm, center: [8.80 mm, 14.80 mm])
    q499 = rect(19.62 mm, 0.42 mm, center: [0.00 mm, 14.40 mm])
    q500 = rect(19.62 mm, 0.42 mm, center: [0.00 mm, 14.00 mm])
    q501 = rect(19.62 mm, 0.42 mm, center: [0.00 mm, 13.60 mm])
    q502 = rect(19.62 mm, 0.42 mm, center: [0.00 mm, 13.20 mm])
  }
  qr = cut(qr_plan, depth: 0.05 mm)
  color qr.floor "#e6dccb"
  // Koniec kodu QR
''')
w('camera','''part "Aparat 50 MP" {
  material "Camera module" (density: 2400 kg/m3)
  color "#3b4246"
  bought
  // rough: typowy gabaryt modułu 50 MP
  // Obudowa modułu
  sketch plan on xz(-4.9 mm) { box = rect(14 mm, 14 mm, center: [-24 mm, 153 mm], corner: 1 mm) }
  box = extrude(plan, 6.4 mm)
  // Tubus obiektywu
  sketch barrel_plan on xz(-7.6 mm) { barrel = circle(d: 11 mm, center: [-24 mm, 153 mm]) }
  barrel = extrude(barrel_plan, 3 mm)
  sketch lens_plan on barrel.back { lens = circle(d: 7 mm, center: [24 mm, 153 mm]) }
  lens = cut(lens_plan, depth: 0.6 mm)
  color lens.floor "#4d7fa8"
''')
w('ring','''part "Osłona dwóch aparatów" {
  material "7075-T6"
  color "#c96f3b"
  made by turn then coat
  or made by print(process: "SLS"), material "PA12"
  // Osłona obiektywu wystaje ponad szybę
  sketch plan on xz(-8.4 mm) { outline = slot(from: [-24 mm, 153 mm], to: [-12.25 mm, 153 mm], width: 20 mm) - circle(d: 12 mm, center: [-24 mm, 153 mm]) - circle(d: 10 mm, center: [-11.25 mm, 153 mm]) }
  ring = extrude(plan, 2.05 mm)
  soft = fillet(edges(ring.back, ring.side(outline)), 0.7 mm)
''')
w('camera_wide','''part "Aparat szerokokątny 50 MP" {
  material "Camera module" (density: 2400 kg/m3)
  color "#3b4246"
  bought
  // rough: gabaryt modułu S5KJN1 9,9 x 9,9 x 5,57 mm, obiektyw szerokokątny do dobrania
  sketch plan on xz(-4.85 mm) { box = rect(9.9 mm, 9.9 mm, center: [-11.25 mm, 153 mm], corner: 0.6 mm) }
  box = extrude(plan, 3.07 mm)
  sketch barrel_plan on xz(-7.35 mm) { barrel = circle(d: 8 mm, center: [-11.25 mm, 153 mm]) }
  barrel = extrude(barrel_plan, 3 mm)
  sketch lens_plan on barrel.back { lens = circle(d: 6 mm, center: [11.25 mm, 153 mm]) }
  lens = cut(lens_plan, depth: 0.3 mm)
  color lens.floor "#4d7fa8"
''')
w('camera_holder','''part "Uchwyt aparatów" {
  material "304 stainless"
  color "#aeb6ba"
  made by stamp then weld
  or made by print(process: "SLS"), material "PA12"
  // Podstawa oddziela aparaty od taśmy, która biegnie po dnie ramy
  sketch base_plan on xz(1.6 mm) { a = rect(15.2 mm, 15.2 mm, center: [-24 mm, 153 mm], corner: 1.4 mm) }
  base = extrude(base_plan, 0.4 mm)
  // Gniazdo aparatu głównego
  sketch main_plan on xz(-3 mm) { a = rect(15.2 mm, 15.2 mm, center: [-24 mm, 153 mm], corner: 1.4 mm) - rect(14.4 mm, 14.4 mm, center: [-24 mm, 153 mm], corner: 1.1 mm) }
  main = extrude(main_plan, 5 mm)
  // Wspornik i gniazdo aparatu szerokokątnego, wyżej niż aparat przedni
  sketch leg_plan on xz(-2.15 mm) { a = rect(4 mm, 3.6 mm, center: [-3.9 mm, 151.9 mm], corner: 0.4 mm) }
  leg = extrude(leg_plan, 0.3 mm)
  sketch shelf_plan on xz(-1.7 mm) { a = rect(11.1 mm, 11.1 mm, center: [-11.25 mm, 153 mm], corner: 0.9 mm) }
  shelf = extrude(shelf_plan, 0.4 mm)
  sketch wide_plan on xz(-4.35 mm) { a = rect(11.1 mm, 11.1 mm, center: [-11.25 mm, 153 mm], corner: 0.9 mm) - rect(10.3 mm, 10.3 mm, center: [-11.25 mm, 153 mm], corner: 0.6 mm) }
  wide = extrude(wide_plan, 3.05 mm)
  // Przejścia złączy taśmy i śruby M1,4
  sketch pass_plan on xz(-2 mm) { a = rect(8.8 mm, 3.8 mm, center: [-24 mm, 149.5 mm])
    b = rect(6.6 mm, 4.2 mm, center: [-11.25 mm, 150.3 mm])
    c = circle(d: 1.6 mm, center: [-3.6 mm, 151.9 mm]) }
  passes = cut(pass_plan)
''')
w('front_camera','''part "Aparat przedni" {
  material "Camera module" (density: 2400 kg/m3)
  color "#3b4246"
  bought
  sketch plan on xz(1.05 mm) { box = rect(6 mm, 6 mm, center: [0, 157 mm]) }
  box = extrude(plan, 2.6 mm)
  sketch lens_plan on box.front { lens = circle(d: 3.6 mm, center: [0, 157 mm]) }
  lens = extrude(lens_plan, 0.8 mm)
  color lens.front "#4d7fa8"
''')
def chip(n,t,x0,x1,z0,z1,y0,y1,col,rough,mass,label='',lx=0,lz=0,lh=3,c=0.3,side='back'):
    s=f'''part "{t}" {{
  material "Electronics" (density: 2200 kg/m3)
  color "{col}"
  mass {mass} g
  bought
  // rough: {rough}
  // Bryła podzespołu
  sketch plan on xz({-y1} mm) {{ outline = rect({x1-x0:.2f} mm, {z1-z0:.2f} mm, center: [{(x0+x1)/2:.2f} mm, {(z0+z1)/2:.2f} mm], corner: {c} mm) }}
  body = extrude(plan, {y1-y0:.2f} mm)
'''
    if label:
        X=(x0+x1)/2; X=-X if side=='back' else X
        s+=f'''  // Opis widoczny po zdjęciu obudowy
  sketch label_plan on body.{side} {{ words = text("{label}", height: {lh} mm, font: bold, at: [{X:.2f} mm, {(z0+z1)/2-lh/2:.2f} mm], align: center) }}
  words = cut(label_plan, depth: 0.05 mm)
  color words.floor "#f0ebe0"
'''
    w(n,s)
w('battery','''part "Bateria 2 x 4800 mAh" {
  material "Electronics" (density: 2200 kg/m3)
  color "#7d8a92"
  mass 130 g
  bought
  // rough: dwa dobrane ogniwa krzemowo-węglowe połączone szeregowo w jednym pakiecie na zamówienie, gęstość energii założona jak wcześniej
  // Dwa ogniwa obok siebie, 1 mm przerwy
  sketch plan on xz(-4.25 mm) { a = rect(35.5 mm, 78.4 mm, center: [-18.25 mm, 53.7 mm], corner: 2 mm)
    b = rect(35.5 mm, 78.4 mm, center: [18.25 mm, 53.7 mm], corner: 2 mm) }
  body = extrude(plan, 7.85 mm)
  // Końcówki ogniw w ramce pod płytką zabezpieczenia
  sketch end_plan on xz(-1.9 mm) { a = rect(35 mm, 4 mm, center: [-18.25 mm, 94.9 mm])
    b = rect(35 mm, 4 mm, center: [18.25 mm, 94.9 mm]) }
  ends = extrude(end_plan, 5.4 mm)
  // Opis widoczny po zdjęciu obudowy
  sketch label_plan on body.back {
    a = text("4800", height: 7 mm, font: bold, at: [-18.25 mm, 53.5 mm], align: center)
    a_unit = text("mAh", height: 5 mm, font: bold, at: [-18.25 mm, 45.5 mm], align: center)
    b = text("4800", height: 7 mm, font: bold, at: [18.25 mm, 53.5 mm], align: center)
    b_unit = text("mAh", height: 5 mm, font: bold, at: [18.25 mm, 45.5 mm], align: center)
  }
  words = cut(label_plan, depth: 0.05 mm)
  color words.floor "#f0ebe0"
''')
Z0,Z1,ZT=98.0,145.2,160.3
OUT=[(-36.5,Z0),(36.5,Z0),(36.5,117.35),(35.95,117.35),(35.95,122.65),(36.5,122.65),(36.5,Z1),(11.5,Z1),(11.5,ZT),(-5.3,ZT),(-5.3,Z1),(-36.5,Z1),(-36.5,122.65),(-35.95,122.65),(-35.95,117.35),(-36.5,117.35)]
w('board','''part "Płyta główna w kształcie L" {
  material "Electronics" (density: 2200 kg/m3)
  color "#2b4fa3"
  mass 20 g
  bought
  // rough: obrys płyty bez ścieżek i drobnych elementów
  // Ramię wypełnia miejsce obok aparatów, wcięcia omijają boczne śruby klapki
  sketch plan on xz(-1.85 mm) { outline = polygon(['''+', '.join(f'[{x} mm, {z} mm]' for x,z in OUT)+''']) }
  body = extrude(plan, 0.8 mm)
  // Otwory na śruby M1,4
  screw_holes = hole(body.back, at: [[-27 mm, 141.3 mm], [-24.3 mm, 101.1 mm], [-31.7 mm, 140.5 mm], [3.6 mm, 151.9 mm]], d: 1.6 mm, depth: 2 mm)
''')
chip('soc','Intel Core Ultra 5 226V z 16 GB RAM',-8,19.5,106,133,1.85,3.2,'#8e979c','obudowa 27,5 x 27 mm z karty Intela, RAM w środku',3,'Core Ultra 5',lh=2.8)
w('soc_plate','''part "Miedziana płytka na procesorze" {
  material "C11000 copper" (density: 8900 kg/m3)
  color "#c98a5e"
  made by laser
  // Wypełnia miejsce między cienkim procesorem a komorą parową
  sketch plan on xz(-4.85 mm) { outline = rect(26.5 mm, 26 mm, center: [5.75 mm, 119.5 mm], corner: 1 mm) }
  plate = extrude(plan, 1.6 mm)
  sketch label_plan on plate.back { a = text("Core Ultra 5", height: 2.7 mm, font: bold, at: [-5.75 mm, 120 mm], align: center)
    b = text("+ 16 GB RAM", height: 2.2 mm, font: bold, at: [-5.75 mm, 115.5 mm], align: center) }
  words = cut(label_plan, depth: 0.05 mm)
  color words.floor "#1b1f22"
''')
w('ssd','''part "Dysk SSD M.2 2230" {
  material "Electronics" (density: 2200 kg/m3)
  color "#2f6b4f"
  mass 3 g
  bought
  // rough: jednostronny dysk NVMe 22 x 30 mm, bez zębatej krawędzi i wcięcia na śrubę
  sketch card_plan on xz(-3.25 mm) { a = rect(22 mm, 30 mm, center: [-23.9 mm, 118 mm]) }
  card = extrude(card_plan, 0.8 mm)
  sketch chip_plan on xz(-4.6 mm) { a = rect(20 mm, 24.5 mm, center: [-23.9 mm, 116 mm], corner: 0.5 mm) }
  chips = extrude(chip_plan, 1.35 mm)
  color chips "#c96f3b"
  sketch label_plan on chips.back { words = text("SSD", height: 5 mm, font: bold, at: [23.9 mm, 113.5 mm], align: center) }
  words = cut(label_plan, depth: 0.05 mm)
  color words.floor "#f0ebe0"
  // Łeb śruby trzymającej dysk
  sketch head_plan on xz(-3.75 mm) { a = circle(d: 3.6 mm, center: [-24 mm, 131.1 mm]) }
  head = extrude(head_plan, 0.5 mm)
''')



chip('modem','Modem 5G M.2',-33,19,113.4,143.4,-3,-0.7,'#4f7f9c','karta M.2 3052, wysokość z karty katalogowej',8.7,'5G',lh=8,side='front')
chip('esim','eSIM (eUICC MFF2)',4.9,10.9,147,152,1.85,2.75,'#d9b24a','obudowa MFF2 6 x 5 mm',0.1,'eSIM',lh=1.4,c=0.2)
chip('sub_board','Płytka dolna',-34,34,3.3,13,-1.7,-0.9,'#2b4fa3','obrys bez elementów',4,c=4.7)
def speaker(n,t,x0,x1,z0,z1,y0,y1,mass,mz,mh,lz,lh,extra=''):
    X=(x0+x1)/2; W=x1-x0
    w(n,f'''part "{t}" {{
  material "Electronics" (density: 2200 kg/m3)
  color "#c3ccd1"
  mass {mass} g
  bought
  // rough: typowy gabaryt modułu
  sketch plan on xz({-y1} mm) {{ outline = rect({W} mm, {z1-z0:.2f} mm, center: [{X} mm, {(z0+z1)/2:.2f} mm], corner: 1 mm) }}
  body = extrude(plan, {y1-y0:.2f} mm)
{extra}  // Membrana i podpis widoczne po zdjęciu klapki
  sketch cone_plan on body.back {{ a = slot(from: [{-X-W/2+1.2+mh/2:.2f} mm, {mz} mm], to: [{-X+W/2-1.2-mh/2:.2f} mm, {mz} mm], width: {mh} mm) }}
  cone = cut(cone_plan, depth: 0.4 mm)
  color cone.floor "#15191b"
  sketch label_plan on body.back {{ words = text("GŁOŚNIK", height: {lh} mm, font: bold, at: [{-X:.2f} mm, {lz} mm], align: center) }}
  words = cut(label_plan, depth: 0.05 mm)
  color words.floor "#15191b"
''')
speaker('speaker_low','Głośnik dolny',14,30,3.6,12.6,-0.9,3.6,3,6.7,3.4,9.6,1.9)
chip('haptic','Silnik wibracji',-28,-19,3.6,12.6,-0.9,3.1,'#9aa3a8','typowy gabaryt modułu',3,c=1)
speaker('speaker_top','Głośnik górny i do rozmów',12,30,147,162,-3,3.6,5.5,156.4,7,149.2,2.2,'  // Styk do płyty głównej\n  sketch tab_plan on xz(-0.85 mm) { a = rect(4.3 mm, 2 mm, center: [10.35 mm, 153 mm]) }\n  tab = extrude(tab_plan, 0.25 mm)\n')
chip('flash','Lampa LED',7.3,10.7,155.8,159.2,4.2,6.1,'#f4e6b8','typowy gabaryt modułu',0.1,c=1.6)
w('chamber','''part "Komora parowa" {
  material "C11000 copper" (density: 8900 kg/m3)
  color "#c98a5e"
  mass 14 g
  made by stamp then braze
  or made by laser, material "C11000 copper"
  // Rozprowadza ciepło z procesora po całym tyle
  sketch plan on xz(-5.3 mm) { outline = rect(71 mm, 124 mm, center: [0, 82 mm], corner: 4 mm) - rect(61 mm, 77.2 mm, center: [0, 48.6 mm]) - rect(9 mm, 4.6 mm, center: [-8.9 mm, 100.5 mm], corner: 1 mm) }
  plate = extrude(plan, 0.4 mm)
''')
for n,t,x in (('usb_left','USB4 lewy',-7.5),('usb_right','USB4 prawy',7.5)):
    w(n,f'''part "{t}" {{
  material "304 stainless"
  color "#c9ced1"
  bought
  // Metalowa osłona gniazda
  param x = {x} mm in -9..9 mm "Położenie w poziomie"
  sketch plan on xy(0.4 mm) {{ shell = slot(from: [x - 2.87 mm, 0 mm], to: [x + 2.87 mm, 0 mm], width: 3.2 mm) }}
  shell = extrude(plan, 7.5 mm)
  // Wejście wtyczki
  sketch mouth_plan on shell.bottom {{ mouth = slot(from: [x - 2.87 mm, 0 mm], to: [x + 2.87 mm, 0 mm], width: 2.6 mm) - rect(6.7 mm, 0.7 mm, center: [x, 0 mm]) }}
  mouth = cut(mouth_plan, depth: 6 mm)
''')
w('volume_key','''part "Głośność" {
  material "7075-T6"
  color "#b7a78f"
  made by machine then coat
  or made by print(process: "SLS"), material "PA12"
  // Przycisk wystaje 0,5 mm z ramy
  sketch plan on yz(38 mm) { key = slot(from: [0 mm, 118 mm], to: [0 mm, 138 mm], width: 3.2 mm) }
  key = extrude(plan, 2.5 mm)
  soft = fillet(edges(key.right), 0.3 mm)
''')
w('power_key','''part "Zasilanie z czytnikiem palca" {
  material "7075-T6"
  color "#c96f3b"
  made by machine then coat
  or made by print(process: "SLS"), material "PA12"
  // Spód przycisku z przejściem na taśmę czytnika
  sketch plan on yz(38 mm) { key = slot(from: [0 mm, 97 mm], to: [0 mm, 111 mm], width: 3.2 mm) - rect(0.7 mm, 3.2 mm, center: [0 mm, 104 mm]) }
  key = extrude(plan, 1.2 mm)
  // Ramka wokół czytnika linii papilarnych
  sketch rim_plan on yz(39.2 mm) { rim = slot(from: [0 mm, 97 mm], to: [0 mm, 111 mm], width: 3.2 mm) - rect(2.4 mm, 14.3 mm, center: [0 mm, 104 mm]) }
  rim = extrude(rim_plan, 1.3 mm)
''')


s=open(P+'sub_board.part.txt').read(); s=s.replace('  // Wspólny','  // Otwory na śruby M1,4\n  screw_holes = hole(body.back, at: [[31.5 mm, 8 mm], [-31.5 mm, 8 mm]], d: 1.6 mm, depth: 2 mm)\n  sketch notch_plan on body.back { notch = rect(3.8 mm, 5 mm, center: [0, 5.2 mm])\n    // Porty osadzone w płytce trafiają na środek grubości telefonu\n    port_a = rect(9.3 mm, 5.2 mm, center: [7.5 mm, 5.6 mm])\n    port_b = rect(9.3 mm, 5.2 mm, center: [-7.5 mm, 5.6 mm])\n    // Miejsce na narożne śruby klapki\n    corner_a = circle(d: 4.2 mm, center: [33.8 mm, 4.8 mm])\n    corner_b = circle(d: 4.2 mm, center: [-33.8 mm, 4.8 mm]) }\n  notch = cut(notch_plan, depth: 2 mm)\n  // Wspólny'); open(P+'sub_board.part.txt','w').write(s)
def boxes(n,t,mat,col,note,bs,mass=None):
    s=f'''part "{t}" {{\n  material {mat}\n  color "{col}"\n'''+(f'  mass {mass} g\n' if mass else '')+f'  bought\n  // rough: {note}\n'
    for nm,x0,x1,z0,z1,y0,y1 in bs:
        s+=f'  sketch {nm}_plan on xz({-y1:.3f} mm) {{ a = rect({x1-x0:.3f} mm, {z1-z0:.3f} mm, center: [{(x0+x1)/2:.3f} mm, {(z0+z1)/2:.3f} mm]) }}\n  {nm} = extrude({nm}_plan, {y1-y0:.3f} mm)\n'
    w(n,s)
EL='"Electronics" (density: 2200 kg/m3)'; FL='"Polyimide flex" (density: 1900 kg/m3)'; fc='#d08a2e'
boxes('modem_socket','Złącze modemu M.2',EL,'#2b3033','gniazdo M.2 klucz B, gabaryt typowy',[('body',19.1,24.6,117.4,139.4,-2.8,1.05)],1.5)
boxes('wifi','Wi-Fi 7 i Bluetooth',EL,'#4f7f9c','moduł Intel BE201 do wlutowania, 12 x 16 x 1,7 mm',[('body',-26.7,-10.7,99.4,111.4,-0.65,1.05)],1)
boxes('bridge','Mostek eDP na MIPI',EL,'#6f5f8c','układ klasy LT7911EXC, gabaryt założony 8 x 8 mm',[('body',-10.4,-2.4,99.4,107.4,0.05,1.05)],0.2)
boxes('display_flex','Taśma ekranu',FL,fc,'liczba żył i złącze zależą od panelu',[('socket',-2,12,106.4,109.4,0.05,1.05),('run',-2,12,104.4,109.4,-0.15,0.05),('drop',-2,12,104.4,104.6,-4.79,0)])
UF=[]
for n,k in(('a',-1),('b',1)):
    for nm,x0,x1,z0,z1,y0,y1 in(('side',36.45,36.7,10.3,97.7,-3.4,2.55),('up',36.45,36.7,97.7,102.1,-3.4,0.9),('high',27,36.7,98.6,102.1,0,0.15),('plug_high',27,35.5,98.6,102,0.15,1.05),('low',20,36.7,10.3,13.4,-2.75,-2.6),('plug_low',20,29,9.7,12.9,-2.6,-1.7)):
        UF.append((f'{nm}_{n}',)+((x0,x1) if k>0 else (-x1,-x0))+(z0,z1,y0,y1))
boxes('usb_flex','Taśmy USB4 i zasilania',FL,fc,'dwie taśmy na sztorc po bokach baterii, każda z jednym portem, wymagają symulacji sygnału 40 Gb/s',UF)
boxes('battery_tab','Dwie taśmy i złącza baterii',FL,fc,'dwie taśmy równolegle, dostępne od tyłu po zdjęciu klapki, każde złącze klasy 15 A, dobór po stronie elektronika',[('run',27,35.3,93.6,103.7,2.9,3.1),('socket',27,35.3,98.7,103.7,1.85,2.9),('run_b',13.2,21.5,93.6,103.7,2.9,3.1),('socket_b',13.2,21.5,98.7,103.7,1.85,2.9)])
boxes('battery_pcm','Płytka zabezpieczenia ogniw',EL,'#2b4fa3','układ klasy BQ28Z610-R1 pilnuje obu ogniw i wyrównuje je, gabaryty założone',[('board',-35.2,35.2,93.1,96.7,1.9,2.9),('gauge',-20,-16,93.6,96.1,2.9,3.9),('fet_a',-14.5,-11.2,93.3,96.5,2.9,3.7),('fet_b',-10.7,-7.4,93.3,96.5,2.9,3.7)],1.5)
boxes('camera_flex','Taśma aparatów',FL,fc,'krótka taśma prosto na ramię płyty',[('top',-31,8,146.4,149.9,-3.4,-3.2),('rear',-28,-20,148,149.9,-3.2,-1.5),('front',-1.7,2.5,149.9,154,-3.4,-3.2),('wide',-14.25,-8.25,148.6,149.2,-3.2,1.75),('wide_end',-14.25,-8.25,148.6,152,1.55,1.75),('up',-1.6,8,149.6,149.8,-3.2,0.35),('tail',-1.6,8,147,149.8,0.15,0.35),('led',8.5,9.5,157,158,1.85,4.2),('czujnik',5.6,7.8,149.9,153.8,-3.4,-3.2),('czujnik_pole',3.6,11.4,153.8,159.0,-3.4,-3.2)])
boxes('ssd_socket','Gniazdo dysku SSD',EL,'#2b3033','gniazdo M.2 klucz M, niski profil, wysokość założona',[('body',-35.2,-12.8,98.5,102.9,1.85,4.75)],0.8)
boxes('ssd_post','Słupek dysku SSD','"304 stainless"','#c9ced1','nakrętka lutowana pod dysk',[('body',-26,-22,131.8,135.8,1.85,2.45)])
boxes('camera_socket','Złącze taśmy aparatów',EL,'#2b3033','gabaryt założony, około 50 styków co 0,35 mm',[('body',-1.6,8,147,149.4,0.35,1.05)])
boxes('key_flex','Taśma przycisków',FL,fc,'przełączniki i czytnik palca jako proste bryły',[('side',36.75,37,99,139,-1.25,1.25),('tail',33,37,133.5,136.5,0.9,1.05),('power',37,37.95,101,107,-0.85,0.85),('up',37,37.95,130,135,-0.85,0.85),('down',37,37.95,121,126,-0.85,0.85)])
A='#e2b93b'
for n,t,b in (('ant_top','Zasilanie górnego segmentu ramy',(-27,-4,162.4,164.5,2.2,5.2)),('ant_feed_low','Zasilanie dolnego segmentu ramy',(-10,10,2.5,3.2,3.4,5.2)),('ant_corner','Antena 5G trzecia',(4.5,11,146.5,153,4.9,5.2)),('ant_wifi_r','Antena Wi-Fi dolna',(-28,-12,3.8,12.6,4.9,5.2))):
    boxes(n,t,FL,A,'tylko rezerwacja miejsca, strojenie po stronie inżyniera RF',[('body',)+b])
for n,t,x0,x1,z0,z1,up in (('ant_low','Antena 5G czwarta',14,30,3.6,12.6,1),('ant_wifi_l','Antena Wi-Fi górna',12.5,30,147,162,0)):
    boxes(n,t,FL,A,'tylko rezerwacja miejsca w kształcie wąskiej pętli wokół głośnika, strojenie po stronie inżyniera RF',[('left',x0,x0+.8,z0,z1,4.9,5.2),('right',x1-.8,x1,z0,z1,4.9,5.2),('low',x0,x1,z0,z0+.8,4.9,5.2),('high',x0,x1,z1-.8,z1,4.9,5.2)])
def ringpart(n,t,note,y1,h,ow,oh,oc,iw,ih,ic):
    w(n,f'''part "{t}" {{
  material "Foam tape" (density: 700 kg/m3)
  color "#1b1f22"
  bought
  // rough: {note}
  sketch plan on xz({-y1} mm) {{ outline = rect({ow} mm, {oh} mm, center: [0, 83.5 mm], corner: {oc} mm) - rect({iw} mm, {ih} mm, center: [0, 83.5 mm], corner: {ic} mm) }}
  tape = extrude(plan, {h} mm)
''')
ringpart('seal_front','Uszczelka ekranu','taśma piankowa 0,25 mm, szerokość 1,8 mm',-4.55,0.25,77,164,6.5,73.4,160.4,4.7)
ringpart('seal_back','Uszczelka klapki','miękka, silikonowa, wielorazowa, 0,2 mm po ściśnięciu, 1 mm, przy bocznych śrubach 0,5 mm',5.65,0.2,77,164,6.5,75.1,162.1,5.55)
w('seal_ring','''part "Uszczelka aparatów" {
  material "Foam tape" (density: 700 kg/m3)
  color "#1b1f22"
  bought
  sketch plan on xz(-6.35 mm) { outline = slot(from: [-24 mm, 153 mm], to: [-12.25 mm, 153 mm], width: 19 mm) - slot(from: [-24 mm, 153 mm], to: [-12.25 mm, 153 mm], width: 15.8 mm) }
  tape = extrude(plan, 0.15 mm)
''')
w('flash_window','''part "Szybka lampy" {
  material "Glass" (density: 2480 kg/m3)
  color "#efe7c8"
  bought
  // rough: wklejana na obwodzie
  sketch plan on xz(-6.2 mm) { window = circle(d: 3.9 mm, center: [9 mm, 157.5 mm]) }
  window = extrude(plan, 0.09 mm)
''')
boxes('cover_tape','Klej komory do klapki','"Thermal adhesive" (density: 1800 kg/m3)','#a9c4d6','komora schodzi razem z klapką i odsłania baterię',[('body',-30,30,88,140,5.42,5.65),('leg_a',-35,-31,40,88,5.42,5.65),('leg_b',31,35,40,88,5.42,5.65)])
w('cover_screw','''part "Śruba klapki M1,2 x 2,5" {
  material "304 stainless"
  color "#d5d9db"
  bought
  // Płaski łeb 2,0 x 0,35 mm z gniazdem krzyżowym
  sketch head_plan on xz(-0.35 mm) { head = circle(d: 2 mm) }
  head = extrude(head_plan, 0.35 mm)
  sketch shank_plan on xz { shank = circle(d: 0.95 mm) }
  shank = extrude(shank_plan, 2.5 mm)
  sketch slot_plan on head.back { a = rect(1.1 mm, 0.28 mm) + rect(0.28 mm, 1.1 mm) }
  drive = cut(slot_plan, depth: 0.2 mm)
''')
w('nut','''part "Tulejka mosiężna M1,2" {
  material "360 brass"
  color "#c9a94a"
  bought
  sketch plan on xz { ring = circle(d: 2.2 mm) - circle(d: 0.95 mm) }
  ring = extrude(plan, 2.2 mm)
''')
boxes('mesh_low','Membrana głośnika dolnego','"ePTFE" (density: 700 kg/m3)','#1b1f22','membrana akustyczna, przepuszcza dźwięk i zatrzymuje wodę',[('body',14.5,29,2.5,2.8,-1.25,1.25)])
boxes('mesh_top','Membrana głośnika górnego','"ePTFE" (density: 700 kg/m3)','#1b1f22','membrana akustyczna, przepuszcza dźwięk i zatrzymuje wodę',[('body',12.5,27,164.2,164.5,-1.25,1.25)])
boxes('rail','Zaczep lewej krawędzi płyty','"304 stainless"','#b9c0c4','osobna szyna wklejana lub zgrzewana z ramą, bo przy krawędzi nie ma miejsca na śrubę',[('web',-37.5,-36.6,123,141,0.5,2.35),('under',-37.5,-35.8,123,141,0.5,1.0),('lip',-37.5,-36.1,123,141,1.9,2.35)])
boxes('mic_low','Mikrofon dolny',EL,'#2b3033','mikrofon MEMS z gumowym kanałem',[('body',-17,-14,2.6,5.4,-0.9,1.75)])
boxes('mic_top','Mikrofon górny',EL,'#2b3033','mikrofon MEMS z gumowym kanałem',[('body',5,8,161.8,164.4,-1.0,1.05)])
boxes('tape','Klej baterii z zakładkami','"Adhesive tape" (density: 1100 kg/m3)','#e8f0f0','taśma odklejana przez pociągnięcie, dwa paski',[('left',-28,-10,17.5,93.9,-3.75,-3.6)])
boxes('tape_b','Klej baterii, drugi pasek','"Adhesive tape" (density: 1100 kg/m3)','#e8f0f0','taśma odklejana przez pociągnięcie',[('right',10,28,17.5,93.9,-3.75,-3.6)])
boxes('gap_pad','Kit termiczny na dysku SSD','"Silicone" (density: 2800 kg/m3)','#a9c4d6','kit nietwardniejący, co najmniej 6 W/mK',[('pad',-33,-14.8,104.5,127.5,4.6,4.9)])
boxes('graphite','Folia grafitowa','"Graphite" (density: 1900 kg/m3)','#33383b','grubość 0,1 mm',[('sheet',-36,36,87.2,144,5.32,5.42),('leg_a',-36,-30.5,13,87.2,5.32,5.42),('leg_b',30.5,36,13,87.2,5.32,5.42)])
w('screw','''part "Śruba M1,4 x 2,5" {
  material "304 stainless"
  color "#d5d9db"
  bought
  // Łeb i trzpień, gwint pominięty
  sketch head_plan on xz(-0.6 mm) { head = circle(d: 2.5 mm) }
  head = extrude(head_plan, 0.6 mm)
  sketch shank_plan on xz { shank = circle(d: 1.1 mm) }
  shank = extrude(shank_plan, 2.5 mm)
  color shank.sides "#d5d9db"
''')

q=open(P+'chamber.part.txt').read(); q=q.replace('  // Wspólny','  // Przejścia dwóch śrub przy procesorze\n  passes = hole(plate.back, at: [[-27 mm, 141.3 mm], [-24.3 mm, 101.1 mm]], d: 4.6 mm, depth: 2 mm)\n  // Wspólny'); open(P+'chamber.part.txt','w').write(q)

q=open(P+'graphite.part.txt').read(); q=q.replace('  // Wspólny','  // Przejścia dwóch śrub przy procesorze\n  passes = hole(sheet.back, at: [[-27 mm, 141.3 mm], [-24.3 mm, 101.1 mm]], d: 4.6 mm, depth: 2 mm)\n  // Wspólny'); q=q.replace('  passes =','  sketch tail_plan on sheet.back { a = rect(9 mm, 15.8 mm, center: [8.9 mm, 95 mm]) }\n  tail = cut(tail_plan, depth: 0.1 mm)\n  passes =',1); open(P+'graphite.part.txt','w').write(q)

q=open(P+'cover_tape.part.txt').read(); q=q.replace('  // Wspólny','  passes = hole(body.back, at: [[-27 mm, 141.3 mm], [-24.3 mm, 101.1 mm]], d: 4.6 mm, depth: 2 mm)\n  // Wspólny'); q=q.replace('  passes =','  sketch tail_plan on body.back { a = rect(9 mm, 15.3 mm, center: [8.9 mm, 95.35 mm]) }\n  tail = cut(tail_plan, depth: 0.23 mm)\n  passes =',1); open(P+'cover_tape.part.txt','w').write(q)
q=open(P+'seal_back.part.txt').read(); q=q.replace('  // Wspólny','''  // Uszczelka omija boczne śruby od zewnątrz
  sketch bypass_plan on tape.back {
    p0 = rect(1.52 mm, 4.9 mm, center: [37.26 mm, 36 mm])
    p1 = rect(1.52 mm, 4.9 mm, center: [37.26 mm, 62 mm])
    p2 = rect(1.52 mm, 4.9 mm, center: [37.26 mm, 90 mm])
    p3 = rect(1.52 mm, 4.9 mm, center: [37.26 mm, 120 mm])
    p4 = rect(1.52 mm, 4.9 mm, center: [-37.26 mm, 36 mm])
    p5 = rect(1.52 mm, 4.9 mm, center: [-37.26 mm, 62 mm])
    p6 = rect(1.52 mm, 4.9 mm, center: [-37.26 mm, 90 mm])
    p7 = rect(1.52 mm, 4.9 mm, center: [-37.26 mm, 120 mm])
    nail = rect(12.4 mm, 1.5 mm, center: [17 mm, 1.25 mm])
  }
  bypass = cut(bypass_plan, depth: 1 mm)
  // Wspólny'''); open(P+'seal_back.part.txt','w').write(q)
w('standoff','''part "Słupek dystansowy" {
  material "304 stainless"
  color "#d5d9db"
  bought
  // rough: gwint zewnętrzny M1,4, wewnętrzny M1,2, długość 3 mm
  sketch plan on xz(-3 mm) { body = circle(d: 3 mm) }
  body = extrude(plan, 3 mm)
  sketch stud_plan on xz { stud = circle(d: 1.1 mm) }
  stud = extrude(stud_plan, 2.5 mm)
  tap = hole(body.back, at: [0, 0], d: 0.95 mm, depth: 2.4 mm)
''')
boxes('privacy_switch','Wyłącznik mikrofonów i aparatów',EL,'#2b3033','dwutorowy przełącznik suwakowy pod płytą, odcina zasilanie mikrofonów i aparatów, dobór po stronie elektronika',[('body',-36.9,-33.5,103,115,-2.1,0.95)],0.4)
w('privacy_slider','''part "Suwak mikrofonów i aparatów" {
  material "7075-T6"
  color "#b7a78f"
  made by machine then coat
  // Płytka zasłania otwór od środka i nie pozwala suwakowi wypaść
  sketch plate_plan on yz(-37.4 mm) { a = rect(3.8 mm, 12.8 mm, center: [0 mm, 111 mm]) }
  plate = extrude(plate_plan, 0.4 mm)
  sketch knob_plan on yz(-40.4 mm) { a = slot(from: [0 mm, 109.9 mm], to: [0 mm, 112.1 mm], width: 2.2 mm) }
  knob = extrude(knob_plan, 3 mm)
  // Pomarańczowe pole widać tylko po wyłączeniu
  sketch mark_plan on plate.left { a = rect(2.6 mm, 3.8 mm, center: [0 mm, 115.3 mm]) }
  mark = cut(mark_plan, depth: 0.05 mm)
  color mark.floor "#e0662f"
''')
import sys;sys.path.insert(0,os.path.join(REPO,'plytka-drukowana','zrodlo'))
from parts import C as PC
def grp(n,t,col,note,refs):
    bs=[]
    for c in PC:
        if c['ref'] in refs:
            y0=((-1.7-c['h'],-1.7) if c['b']=='dolna' else (1.05-c['h'],1.05)) if c['s']=='F' else ((-0.9,-0.9+c['h']) if c['b']=='dolna' else (1.85,1.85+c['h']))
            bs.append((c['ref'].lower(),c['x0'],c['x1'],c['z0'],c['z1'])+y0)
    assert len(bs)==len(refs),(n,refs); boxes(n,t,EL,col,note,bs)
A0='gabaryty części założone, poza układami z kart producentów'
grp('power_ics','Układy zasilania i ładowania','#2b3033',A0,'U10 U13 U14 U15 Q15 Q16 C15 U18 U20 U21 U22 Q1 U33 U42 U43 U16 Q2 U19'.split())
grp('fast_charger','Szybkie ładowanie do ok. 60 W','#b0492f','BQ25980 z karty TI, kondensatory założone','U25 C25 C26 C27'.split())
boxes('fast_slug','Miedziana podkładka szybkiego ładowania','"C11000 copper" (density: 8900 kg/m3)','#c98a5e','odprowadza ciepło układu BQ25980 do komory parowej, cienka warstwa kitu po obu stronach pominięta',[('body',21.0,25.08,105.6,108.8,2.475,4.6)])
boxes('fast_pad','Kit termiczny szybkiego ładowania','"Silicone" (density: 2800 kg/m3)','#a9c4d6','kit nietwardniejący, co najmniej 6 W/mK, bez nacisku na układ',[('pad',21.0,25.08,105.6,108.8,4.6,4.9)])
grp('usb5','Zasilanie 5 V dla urządzeń USB','#c8553d','przetwornica 5 V 6 A i podwójny klucz, żeby pendrive i klawiatura działały na obu portach',['U23','C23','U24'])
grp('sensors','Czujniki temperatury i zbliżenia dłoni','#7d5a8a','temperatura procesora, ładowarki i portów oraz czujnik SAR dla modemu',['RT1','RT2','RT3','U57'])
grp('rf_contacts','Złącza dolnych anten','#d9b24a','gniazda koncentryczne przy modemie i styki na płytce dolnej, sygnał idzie taśmami bocznymi',['J18','J19'])
grp('coils','Cewki przetwornic','#6d6a62','liczba i wielkość założone',[c['ref'] for c in PC if c['ref'][0]=='L' and c['ref']!='LS1'])
grp('retimers','Retimery Thunderbolt 4 JHL9040R','#3f6f55','obudowa BGA 6 x 6 mm z karty produktu',['U30','U31'])
grp('tpm','TPM 2.0 Infineon SLB 9672','#8a3f5c','zapasowy układ zabezpieczeń dla Windows 11, 5 x 5 x 0,6 mm z karty producenta',['U58'])
grp('logic_ics','EC, pamięć UEFI, wzmacniacze i czujniki','#3b4246','gabaryty typowe',['U50','U51','U52','U53','U54','U55','Y1','J7'])
grp('modem_post','Słupek mocowania modemu','#c9ced1','nakrętka lutowana pod kartę M.2',['H9'])
grp('port_ics','Ochrona portów i sterownik wibracji','#3f6f55','gabaryty założone',['U60','U61','U62','J11','J12','D60','D61'])
boxes('soc_caps','Kondensatory procesora',EL,'#c9b48a','pole pod procesorem, liczba i układ umowne',[(f'c{i}{j}',-4.5+3.3*i,-3.3+3.3*i,114.4+3.4*j,115+3.4*j,0.45,1.05) for i in range(7) for j in range(5)])

ZC=57
def flat(n,t,mat,col,note,sk,y0,h,mass=None,ex=''):
    w(n,f'''part "{t}" {{
  material {mat}
  color "{col}"
'''+(f'  mass {mass} g\n' if mass else '')+f'''  bought
  // rough: {note}
  sketch plan on xz({-(y0+h):.3f} mm) {{ outline = {sk} }}
  body = extrude(plan, {h} mm)
{ex}''')
flat('coil_ferrite','Ekran ferrytowy cewki','"Ferrite sheet" (density: 4600 kg/m3)','#4a4f55','elastyczny ferryt 0,25 mm, zatrzymuje pole cewki przed baterią',f'circle(d: 45 mm, center: [0, {ZC} mm])',4.95,0.25)
flat('qi_coil','Cewka ładowania indukcyjnego','"C11000 copper" (density: 5000 kg/m3)','#d9772b','cewka 15 W, liczba zwojów i indukcyjność do dobrania',f'circle(d: 44 mm, center: [0, {ZC} mm]) - circle(d: 22 mm, center: [0, {ZC} mm])',5.2,0.3)
flat('qi_magnets','Magnesy Qi2','"Neodymium" (density: 7500 kg/m3)','#c5ccd1','pierścień z segmentów 46-54 mm, wymiary do potwierdzenia ze specyfikacją Qi2',f'circle(d: 54 mm, center: [0, {ZC} mm]) - circle(d: 46 mm, center: [0, {ZC} mm]) - rect(9 mm, 12 mm, center: [-8.9 mm, {ZC+25} mm])',4.95,0.55)
flat('nfc_antenna','Antena NFC','"Polyimide flex" (density: 2500 kg/m3)','#e2b93b','pętla wokół magnesów na własnym ferrycie, strojenie po stronie inżyniera RF',f'rect(59.4 mm, 59 mm, center: [0, {ZC} mm], corner: 4 mm) - rect(56 mm, 56 mm, center: [0, {ZC} mm], corner: 3 mm)',5.25,0.25)
boxes('coil_tail','Taśma cewki i anteny',FL,fc,'dotyka styków płyty, więc klapkę można zdjąć bez wypinania',[('run',-12.4,-5.4,86.8,102.2,5.32,5.42),('out',-12.4,-5.4,79,86.8,5.5,5.6)])
boxes('coil_contacts','Styki sprężyste cewki',EL,'#d9b24a','sprężynki na płycie głównej, wysokość pracy 3,47 mm',[(f'p{i}',-12.3+1.85*i,-11.1+1.85*i,99,102,1.85,5.32) for i in range(4)],0.2)
flat('coil_foam','Pianka pod cewką','"PU foam" (density: 200 kg/m3)','#8d8f86','miękka pianka, podpiera klapkę i zostawia baterii miejsce na puchnięcie',f'rect(59 mm, 59 mm, center: [0, {ZC} mm], corner: 3 mm)',4.25,0.7)
boxes('finger','Czytnik linii papilarnych',EL,'#15191b','gabaryt Goodix GF3956: 14,3 x 2,4 x 1,3 mm, zgodność z Windows i Linux do potwierdzenia u dostawcy',[('body',39.2,40.5,96.85,111.15,-1.2,1.2),('tail',37.95,39.2,102.5,105.5,-0.3,0.3)],0.2)
grp('wireless_ics','Układy ładowania indukcyjnego','#8a5a2b','odbiornik i kondensatory',['U70','C70','C71'])
grp('nfc_ics','Kontroler NFC','#5a7d3a','PN7160 6 x 6 mm i filtr anteny',['U71','FL71'])
w('front_sensor','''part "Czujnik światła i zbliżenia" {
  material "Electronics" (density: 2200 kg/m3)
  color "#2b3033"
  mass 0.02 g
  bought
  // rough: gabaryt TMD3721 z karty producenta 4,65 x 1,86 x 0,9 mm, patrzy przez ekran OLED, rozmieszczenie okienek umowne
  sketch plan on xz(3.4 mm) { a = rect(4.65 mm, 1.86 mm, center: [7.5 mm, 156.4 mm], corner: 0.15 mm) }
  body = extrude(plan, 0.88 mm)
  // Nadajnik podczerwieni i odbiornik
  sketch emitter_plan on xz(4.28 mm) { a = circle(d: 0.8 mm, center: [5.9 mm, 156.4 mm]) }
  emitter = extrude(emitter_plan, 0.02 mm)
  sketch detector_plan on xz(4.28 mm) { a = rect(1.4 mm, 1 mm, center: [8.7 mm, 156.4 mm], corner: 0.2 mm) }
  detector = extrude(detector_plan, 0.02 mm)
  color emitter.end "#7a3f8c"
  color detector.end "#4d7fa8"
''')
w('sensor_seal','''part "Uszczelka czujnika" {
  material "PU foam" (density: 300 kg/m3)
  color "#3b3f42"
  bought
  // rough: czarna miękka pianka z klejem, nie wpuszcza światła z wnętrza i nie uciska panelu
  sketch back_plan on xz(3.4 mm) { a = rect(7.6 mm, 4.8 mm, center: [7.5 mm, 156.4 mm], corner: 0.8 mm) - rect(5.4 mm, 2.6 mm, center: [7.5 mm, 156.4 mm], corner: 0.4 mm) }
  back = extrude(back_plan, 0.35 mm)
''')
w('sensor_seal_front','''part "Uszczelka czujnika od strony ekranu" {
  material "PU foam" (density: 300 kg/m3)
  color "#3b3f42"
  bought
  // rough: cienka czarna pianka 0,25 mm, zamyka szczelinę między ekranem a półką
  sketch front_plan on xz(4.55 mm) { a = rect(7.4 mm, 4.6 mm, center: [7.5 mm, 156.4 mm], corner: 0.8 mm) - rect(5.4 mm, 2.6 mm, center: [7.5 mm, 156.4 mm], corner: 0.4 mm) }
  front = extrude(front_plan, 0.25 mm)
''')
ps='chassis display back camera ring front_camera flash battery battery_pcm board soc soc_plate ssd ssd_socket ssd_post modem esim sub_board speaker_low haptic speaker_top chamber usb_left usb_right power_key volume_key modem_socket wifi bridge display_flex usb_flex battery_tab camera_flex key_flex insert ant_top ant_feed_low ant_corner ant_low ant_wifi_l ant_wifi_r seal_front seal_back seal_ring flash_window cover_tape mesh_low mesh_top mic_low mic_top tape tape_b rail gap_pad graphite privacy_switch privacy_slider power_ics fast_charger fast_slug fast_pad coils retimers logic_ics modem_post port_ics soc_caps camera_wide camera_socket camera_holder coil_ferrite qi_coil qi_magnets nfc_antenna coil_tail coil_contacts coil_foam finger wireless_ics nfc_ics usb5 sensors rf_contacts tpm front_sensor sensor_seal sensor_seal_front'.split()
s='partdown 3\nassembly "Telefon-PC 7 cali" {\n'
for p in ps: s+=f'  use {p} = part("{p}.part")\n'
s+='  joint base = fixed(world, chassis.home, same_way: true)\n'
for p in ps[1:]: s+=f'  joint j_{p} = fixed(chassis.home, {p}.home, same_way: true)\n'
s+='  // Trzy śruby i dwa słupki dystansowe trzymają obie płyty, czwarta śruba trzyma ramię płyty razem z uchwytem aparatów\n'
for i,(x,y,z) in enumerate([(31.7,1.85,140.5),(-31.5,-0.9,8),(31.5,-0.9,8),(-3.6,2.15,151.9)],1):
    s+=f'  use screw_{i} = part("screw.part")\n  joint j_screw_{i} = fixed(chassis.s{i}, screw_{i}.home, same_way: true)\n'
s+='  // Osiemnaście jednakowych płaskich śrub klapki\n'
for i in range(1,19): s+=f'  use cover_screw_{i} = part("cover_screw.part")\n  joint j_cover_screw_{i} = fixed(chassis.c{i}, cover_screw_{i}.home, same_way: true)\n'
for i in range(1,9): s+=f'  use nut_{i} = part("nut.part")\n  joint j_nut_{i} = fixed(chassis.n{i}, nut_{i}.home, same_way: true)\n'
for i in(1,2): s+=f'  use spare_screw_{i} = part("cover_screw.part")\n  joint j_spare_{i} = fixed(chassis.z{i}, spare_screw_{i}.home, same_way: true)\n'
for i in(1,2): s+=f'  use standoff_{i} = part("standoff.part")\n  joint j_standoff_{i} = fixed(chassis.d{i}, standoff_{i}.home, same_way: true)\n'
s+='  check no_collisions(sweep: [])\n}\n'
open(P+'main.asm.txt','w').write(s)
