# Próby wytrzymałości podstawki v5: python3 proby.py FOLDER, zapisuje opisy prób do narzędzia 3D Builds. Nacisk 30 N (ok. 3 kg), cel 2.
import json,sys,math
P=sys.argv[1]
from sily import run
HZ,E,PY,PZ,L,FZ,D=5.7,5.6,30,7.8,32,5.1,3.3
mm=lambda *a:[f'{round(x,3)} mm' for x in a]; N=lambda *a:[0 if x==0 else f'{round(x,1)} N' for x in a]
T=math.tan(math.radians(20)); zt=lambda y:8.0+(-5.5-y)*math.tan(math.radians(30))
r=run(HZ,E,PY,PZ,L,FZ,20,30); c,s=math.cos(math.radians(20)),math.sin(math.radians(20))
Pz=HZ+PY*c+(PZ-HZ)*s; dz=Pz-FZ; dy=math.sqrt(L*L-dz*dz); n=r['N']; print(r,dy,dz)
yf=PY*s-(PZ-HZ)*c+dy
def w(n_,body,**k): json.dump({**dict(format='5.163',target=2,body=body,inputs=['30 N','4.2 N'],down=[0,0,-1],loadDuration='60 s',temperature='35 °C'),**k},open(f'{P}/{n_}.test.txt','w'),ensure_ascii=False,indent=1)
w('rynna_30n','base',title='Nacisk na przód, 30 N',clamps=[dict(name='Tył w dłoni',faces=[mm(0,58,0)],between=dict(y=mm(12,68)))],forces=[dict(name='Nacisk pod telefonem',spot=mm(0,-12,zt(-12)),force=N(0,0,-30),supports=False)])
w('rynna_gora','base',title='Podnoszenie za przód, 30 N',clamps=[dict(name='Tył w dłoni',faces=[mm(0,58,0)],between=dict(y=mm(12,68)))],forces=[dict(name='Pociągnięcie w górę',spot=mm(0,-14,0),force=N(0,0,30),supports=False)])
w('przod_30n','base',title='Nacisk na przednią krawędź, 30 N',clamps=[dict(name='Tył w dłoni',faces=[mm(0,58,0)],between=dict(y=mm(12,68)))],forces=[dict(name='Nacisk z boku na krawędź',spot=mm(33,-18,zt(-18)),force=N(0,0,-30),supports=False)])
w('base_30n','base',title='Podstawa trzymana z tyłu, 30 N',clamps=[dict(name='Spód w dłoni',faces=[mm(0,58,0)],between=dict(y=mm(48,68))),dict(name='Wierzch w dłoni',faces=[mm(-38,55,11.3),mm(38,55,11.3)],between=dict(y=mm(48,68)))],
  forces=[dict(name='Oś',faces=[mm(-38,0,HZ),mm(38,0,HZ)],force=N(0,-r['hinge'][0],-r['hinge'][1]),supports=False),
          dict(name='Rozpórka w dół',faces=[mm(0,yf,FZ-2.2)],force=N(0,0,-n*dz/L),supports=False),
          dict(name='Rozpórka w tył',faces=[mm(0,yf+2.4,FZ-1.0)],force=N(0,n*dy/L,0),supports=False)])
dn=[0,-round(math.cos(math.radians(20)),3),-round(math.sin(math.radians(20)),3)]
hole=[dict(name='Oś',faces=[mm(0,0,HZ)])]
w('rest_30n','rest',title='Oparcie, nacisk 30 N',down=dn,clamps=hole,forces=[
  dict(name='Telefon',faces=[mm(-20,60,7.8),mm(20,60,7.8)],through=mm(0,78,HZ),force=N(0,0,-30),supports=False),
  dict(name='Rozpórka',faces=[mm(-20,PY,PZ),mm(20,PY,PZ)],force=N(0,r['prop_loc'][0],-r['prop_loc'][1]),supports=True)])
w('nozki_50n','base',title='Nacisk 50 N, na nóżkach',inputs=['50 N'],clamps=[dict(name=f'Nóżka {i+1}',rests=True,faces=[mm(x,y,.8)]) for i,(x,y) in enumerate(((-38.5,-15.3),(38.5,-15.3),(-38.5,61.5),(38.5,61.5)))],forces=[dict(name='Nacisk pod telefonem',spot=mm(0,-12,zt(-12)),force=N(0,0,-50),supports=False)])
w('dno_50n','base',title='Nacisk 50 N na dno, na nóżkach',inputs=['50 N'],clamps=[dict(name=f'Nóżka {i+1}',rests=True,faces=[mm(x,y,.8)]) for i,(x,y) in enumerate(((-38.5,-15.3),(38.5,-15.3),(-38.5,61.5),(38.5,61.5)))],forces=[dict(name='Nacisk na dno',spot=mm(0,28.5,3.9),force=N(0,0,-50),supports=False)])
