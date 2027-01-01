# Wymaga narzędzia 3D Builds (polecenie cad)
# Czy dok da się złożyć: płytka portów na dnie, korpus nasuwany prosto z góry. Szuka zderzeń na całej drodze
import trimesh,numpy as np,subprocess,json,os
def ex(p):
    f=f'/tmp/m_{p}.stl'; subprocess.run(['cad','model.export','dok',json.dumps({'file':f,'only':p+'.part'})],cwd=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..','model-3d'),capture_output=True); return trimesh.load(f)
B,L,P,W=(ex(p) for p in('body','lid','ports_board','weight'))
def hits(a,b,d):   # punkty a przesunięte o d w z, ile wpada w głąb b (ponad 0,05 mm)
    q=a+[0,0,d]; bb=b.bounds; k=((q>bb[0])&(q<bb[1])).all(1); q=q[k]
    if not len(q): return 0,None
    r=0
    x=np.concatenate([b.contains(c) for c in np.array_split(q,max(1,len(q)//400))]); q=q[x]
    if not len(q): return 0,None
    s=trimesh.proximity.closest_point(b,q)[1]; m=s>.05; return int(m.sum()),(q[m].min(0).round(1),q[m].max(0).round(1)) if m.any() else None
S={n:trimesh.sample.sample_surface(m,n_)[0] for n,m,n_ in(('plytka',P,3000),('dno',L,2500),('stal',W,400),('korpus',B,9000))}
for d in(0,1,2,4,7,12): print(f'korpus {d} mm wyżej:',{n:hits(S[n],B,-d) for n in('plytka','dno','stal')},'korpus w płytkę',hits(S['korpus'],P,d),'w dno',hits(S['korpus'],L,d))
for d in(0,1,3,6): print(f'płytka {d} mm nad dnem:',hits(S['plytka'],L,d),hits(S['dno'],P,-d))
