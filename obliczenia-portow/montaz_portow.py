# Czy płytkę dolną z gniazdami da się włożyć do ramy: najpierw nosy gniazd pod kątem, potem obrót w dół.
# Pudełka z wymiarów modelu, test rozłączności w płaszczyźnie y-z dla części, które zachodzą na siebie w x.
import numpy as np,sys
new=sys.argv[1:]!=['old']
# x0,x1,y0,y1,z0,z1
W=12.15
mv=[(-31.5,-W,-1.7,-.9,3.3,13),(W,31.5,-1.7,-.9,3.3,13),(31.5,32.2,-1.7,-.9,6.95,12.45),(-32.2,-31.5,-1.7,-.9,6.95,12.45),(32.2,34,-1.7,-.9,6.95,12.0),(-34,-32.2,-1.7,-.9,6.95,12.0),(-12.1,12.1,-1.7,-.9,8.2,9.95)]
mv.append((-12.1,12.1,-1.7,-.9,8.2,13))
mv+=[(-11.97,-3.03,-1.6,1.6,.4,7.9),(3.03,11.97,-1.6,1.6,.4,7.9),(-29,-20,-2.6,-1.7,9.7,12.9),(20,29,-2.6,-1.7,9.7,12.9),(-19.2,-13.2,-2.7,-1.7,6.7,12.7),(13.2,19.2,-2.7,-1.7,6.7,12.7),(-9.6,-5.4,-2.2,-1.7,8.9,10.1),(5.4,9.6,-2.2,-1.7,8.9,10.1)]
L=1.0 if new else 2.5
fx=[(-40,40,1.75,6,0,L),(-40,40,-6,-1.75,0,L),(-40,40,-4.8,-4,0,20),(-34.2,34.2,-4,1.5,13.45,14.3),(-40,-19.5,-3.75,-1.75,2.5,7.5),(19.5,40,-3.75,-1.75,2.5,7.5),(-12.9,12.9,-3.75,-1.75,2.5,7.5),(32.2,34.2,-2.2,4.7,12.2,14.3),(-34.2,-32.2,-2.2,4.7,12.2,14.3),(32.1,35.5,-3.7,4.85,3.1,6.5),(-35.5,-32.1,-3.7,4.85,3.1,6.5),(-33.5,-29.5,-4,-1.7,6,10),(29.5,33.5,-4,-1.7,6,10)]
if new: fx+=[(-40,40,2.45,6,1,2.5),(-40,40,-6,-2.45,1,2.5),(-11,-4,-4,-1.6,4.2,7.9),(4,11,-4,-1.6,4.2,7.9)]+[(x-1.3,x+1.3,-4,-1.7,10.3,13.45) for x in(-11.4,0,11.4)]
P=[(m,f) for m in mv for f in fx if min(m[1],f[1])-max(m[0],f[0])>.02]
def hit(t,dy,dz,tol=.02):
    c,s=np.cos(t),np.sin(t);w=0
    for m,f in P:
        q=np.array([[y,z-1] for y in m[2:4] for z in m[4:6]]);q=np.c_[c*q[:,0]+s*q[:,1]+dy,-s*q[:,0]+c*q[:,1]+1+dz]
        r=np.array([[y,z] for y in f[2:4] for z in f[4:6]]);g=-9
        for ax in((1,0),(0,1),(c,-s),(s,c)):
            a,b=q@ax,r@ax;g=max(g,a.min()-b.max(),b.min()-a.max())
        w=max(w,-g)
        if w>tol: return True
    return False
G=.1;free=None;ok=0
Y=np.arange(-.3,4.01,G);Z=np.arange(-.3,3.01,G);S={(round(0/G),round(0/G))}
for deg in range(0,46):
    F={(round(y/G),round(z/G)) for y in Y for z in Z if not hit(np.radians(deg),y,z)}
    # przejście ciągłe: położenia sąsiednie z poprzednim kątem
    if deg==0: R={p for p in F if p in {(0,0)}}
    else: R={p for p in F if any((p[0]+i,p[1]+j) in R for i in(-2,-1,0,1,2) for j in(-2,-1,0,1,2))}
    st=list(R)
    while st:
        p=st.pop()
        for d in((1,0),(-1,0),(0,1),(0,-1)):
            q=(p[0]+d[0],p[1]+d[1])
            if q in F and q not in R: R.add(q);st.append(q)
    if deg%5==0 or not R: print(deg,'°, wolnych położeń',len(R))
    if not R: print('zablokowane przy',deg); break
    # wyjęcie: najniższy punkt części jest powyżej dolnej ścianki
    if any(1+p[1]*G-.6*np.cos(np.radians(deg))-1.6*np.sin(np.radians(deg))>2.55 for p in R): print('płytka wychodzi z otworów ramy przy',deg,'°'); break
