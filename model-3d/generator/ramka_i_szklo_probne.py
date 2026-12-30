# Pliki trafiają do model-3d/<nazwa>/ w tym repozytorium.
import os,sys
TU=os.path.dirname(os.path.abspath(__file__));MODEL=os.path.dirname(TU);REPO=os.path.dirname(MODEL)
def katalog(n):
    p=os.path.join(MODEL,n);os.makedirs(p,exist_ok=True);return p+os.sep
# Ramka do równego naklejenia szkła i próbne szkło do druku
import shutil
HF='  frame home = place(origin: [0, 0, 0], z: [0, 0, 1], x: [1, 0, 0])\n}\n'
def r(a,b,c): return f'rect({a} mm, {b} mm, center: [0, 83.5 mm], corner: {c} mm)'
open(katalog('ramka-do-szkla')+'main.part.txt','w').write('''partdown 3
part "Ramka do naklejania szkła" {
  material "PLA"
  color "#e0a43c"
  made by print(process: "FDM")
  // Zakładana na goły telefon, opiera się o krawędzie obudowy
  sketch plate_plan on xz(6.3 mm) { a = '''+r(83.9,170.9,9.95)+' - '+r(76.3,163.3,6.15)+''' }
  plate = extrude(plate_plan, 1.5 mm)
  // Kołnierz obejmuje boki telefonu z luzem 0,15 mm, kończy się przed przyciskami
  sketch skirt_plan on xz(3.3 mm) { a = '''+r(83.9,170.9,9.95)+' - '+r(80.3,167.3,8.15)+''' }
  skirt = extrude(skirt_plan, 3 mm)
  // Wcięcia na palce i na listek folii
  sketch grip_plan on xz(7.8 mm) { left = rect(5 mm, 22 mm, center: [-37.6 mm, 83.5 mm], corner: 2 mm)
    right = rect(5 mm, 22 mm, center: [37.6 mm, 83.5 mm], corner: 2 mm)
    top = rect(22 mm, 5 mm, center: [0, 164.6 mm], corner: 2 mm)
    bottom = rect(22 mm, 5 mm, center: [0, 2.4 mm], corner: 2 mm) }
  grips = cut(grip_plan, depth: 1.5 mm)
'''+HF)
open(katalog('szklo-probne')+'main.part.txt','w').write('''partdown 3
part "Próbne szkło do druku" {
  material "PETG"
  color "#d3e6ea"
  made by print(process: "FDM")
  // Obrys szkła, grubość szkła z klejem zaokrąglona do trzech warstw 0,2 mm
  sketch plan on xz(0 mm) { a = '''+r(76.0,163.0,6.0)+''' }
  sheet = extrude(plan, 0.6 mm)
'''+HF)
