import re,os
# Uruchom po model-3d/generator/telefon.py
P=os.path.dirname(os.path.abspath(__file__))+os.sep
S=os.path.join(P,'..','..','model-3d','telefon')+os.sep
def R(s,*prs):
    for a,b in prs: assert a in s,a; s=s.replace(a,b)
    return s
c=open(S+'chassis.part.txt').read(); i=open(S+'insert.part.txt').read()
c=re.sub(r'  splits = cut\(split_plan\)\n','',c); a=c.index('  sketch split_plan'); b=c.index('  }\n',a)+4; c=c[:a]+c[b:]
ex=i[i.index('  // Kołnierz z tworzywa'):i.index('  // Wspólny')]
a_=ex.index('  // Miejsce na metalowe występy ramy');b_=ex.index('  // Schowek na dwie');ex=ex[:a_]+ex[b_:]
sla='  // Słupki przy procesorze wydrukowane razem z ramą\n  sketch inner_plan on xz(-4.85 mm) { a = circle(d: 4 mm, center: [27 mm, 141.3 mm])\n    b = circle(d: 4 mm, center: [24.3 mm, 101.1 mm]) }\n  inner = extrude(inner_plan, 8.7 mm)\n  inner_taps = hole(inner.back, at: [[-27 mm, 141.3 mm], [-24.3 mm, 101.1 mm]], d: 1 mm, depth: 3 mm)\n'
f=R(c,('part "Rama"','part "Rama do wydruku"'),('material "7075-T6"','material "PA12"'),('  made by machine then coat\n  or made by print(process: "SLS"), material "PA12"\n','  made by print(process: "SLS")\n'),('  // Miejsca śrub',ex+sla+'  // Miejsca śrub'),('d: 2.2 mm, depth: 2.2 mm','d: 1 mm, depth: 2.6 mm'),('  // Słupek między portami trzyma przód mostka\n  sketch port_post_plan on xz(-1.5 mm)','  // Słupek między portami, w próbie od razu na pełną wysokość pod środkową śrubę klapki\n  sketch port_post_plan on xz(-4.85 mm)'),('extrude(port_post_plan, 5.5 mm)','extrude(port_post_plan, 8.85 mm)'),('d: 1.25 mm, depth: 3.2 mm','d: 1 mm, depth: 2.6 mm'),('d: 0.95 mm, depth: 1.9 mm','d: 1 mm, depth: 1.9 mm'),('rect(1.4 mm, 4.7 mm, center: [37.0 mm','rect(1.6 mm, 4.7 mm, center: [36.8 mm'),('rect(1.4 mm, 4.7 mm, center: [-37.0 mm','rect(1.6 mm, 4.7 mm, center: [-36.8 mm'),('rect(12 mm, 2.95 mm, center: [-17 mm, 0.475 mm]','rect(12 mm, 3.3 mm, center: [-17 mm, 0.65 mm]'),('cut(screen_plan, depth: 1.7 mm)','cut(screen_plan, depth: 1.4 mm)'),('sketch sensor_plan on xz(4.6 mm)','sketch sensor_plan on xz(5 mm)'),('cut(sensor_plan, depth: 1 mm)','cut(sensor_plan, depth: 1.4 mm)'))
open(P+'rama_druk.part.txt','w').write(f)
k=re.sub(r'material "PC GF20"[^\n]*','material "PA12"',open(S+'back.part.txt').read())
k=R(k,('part "Tylna klapka"','part "Klapka do wydruku"'),('origin: [0, 6.2 mm, 0], z: [0, 1, 0]','origin: [0, 6.65 mm, 0], z: [0, 1, 0]'),('  made by mold then coat\n  or made by print(process: "SLS"), material "PA12"\n','  made by print(process: "SLS")\n'),
('rect(77.2 mm, 164.2 mm, center: [0, 83.5 mm], corner: 6.6 mm)','rect(76.6 mm, 163.6 mm, center: [0, 83.5 mm], corner: 6.3 mm)'),('rect(74.6 mm, 161.6 mm, center: [0, 83.5 mm], corner: 5.3 mm)','rect(74.4 mm, 161.4 mm, center: [0, 83.5 mm], corner: 5.2 mm)'),
('rect(1.88 mm','rect(1.7 mm'),('  sketch plan on xz(-6.2 mm)','  // Do próby grubsza o 0,45 mm na zewnątrz, bo cieńszej drukarnie zwykle nie przyjmą\n  sketch plan on xz(-6.65 mm)'),('extrude(plan, 0.55 mm)','extrude(plan, 1 mm)'),
('d: 2.2 mm, depth: 0.5 mm','d: 2.3 mm, depth: 0.9 mm'),('d: 1.3 mm, depth: 2 mm','d: 1.5 mm, depth: 3 mm'),('cut(name_plan, depth: 0.05 mm)','cut(name_plan, depth: 0.3 mm)'))
a=k.index('  sketch qr_plan'); b=k.index('  // Koniec kodu QR\n')+len('  // Koniec kodu QR\n'); k=k[:a]+k[b:]
a=k.index('  // Grubsze końce'); b=k.index('  // Płaskie łby'); k=k[:a]+k[b:]
open(P+'klapka_druk.part.txt','w').write(k)
