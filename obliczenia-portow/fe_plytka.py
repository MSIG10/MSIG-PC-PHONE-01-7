# Sama płytka dolna: zwężenia przy portach. Model sprężysty, czworościany 2. rzędu. Wyniki to szacunki, nic nie zmierzono.
# Gniazda trzyma mostek (punkty lutowania nieruchome), końce trzymają śruby przy x = ±31,5. wersja: old, notch, notchr, hole
import sys,numpy as np,gmsh,scipy.sparse as sp
V=sys.argv[1]; LC=float(sys.argv[2]) if len(sys.argv)>2 else .25
import os
src=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','obliczenia-ramy','fe.py')).read(); i=src.index('a_=.5854'); j=src.index('def p1(S)')
from pypardiso import PyPardisoSolver
exec(src[i:j])
gmsh.initialize();gmsh.option.setNumber("General.Verbosity",1);o=gmsh.model.occ
def rc(x0,x1,z0,z1): return o.addRectangle(x0,z0,0,x1-x0,z1-z0)
b=o.addRectangle(-34,3.3,0,68,9.7,roundedRadius=4.7)
R=lambda x0,x1,z0,z1: o.addRectangle(x0,z0,0,x1-x0,z1-z0,roundedRadius=.5) if V=='hole' else rc(x0,x1,z0,z1)
c=[R(-1.9,1.9,0,7.7)]+[R(s*7.5-4.65,s*7.5+4.65,0,8.2) for s in(1,-1)]+[o.addDisk(s*33.8,4.8,0,2.1,2.1) for s in(1,-1)]+[o.addDisk(s*31.5,8,0,.8,.8) for s in(1,-1)]
if V=='notch': c+=[rc(x-1.55,x+1.55,9.95,14) for x in(-11.4,0,11.4)]
if V=='notchr': c+=[o.addRectangle(x-1.55,9.95,0,3.1,6,roundedRadius=.5) for x in(-11.4,0,11.4)]
ZS=11.6
if V=='hole': c+=[o.addDisk(x,ZS,0,.8,.8) for x in(-11.4,0,11.4)]
g,_=o.cut([(2,b)],[(2,q) for q in c]); o.extrude(g,0,0,.8,[4]); o.synchronize()
f=gmsh.model.mesh.field;k=f.add("Box")
for a,v in dict(VIn=LC,VOut=.9,XMin=-13.5,XMax=13.5,YMin=7.5,YMax=13.1,ZMin=-1,ZMax=2,Thickness=3).items(): f.setNumber(k,a,v)
f.setAsBackgroundMesh(k);gmsh.option.setNumber("Mesh.MeshSizeExtendFromBoundary",0);gmsh.option.setNumber("Mesh.MeshSizeFromPoints",0)
gmsh.model.mesh.generate(3);gmsh.model.mesh.setOrder(2)
nt,xyz,_=gmsh.model.mesh.getNodes();X=xyz.reshape(-1,3);mx=np.zeros(int(nt.max())+1,int);mx[nt.astype(int)]=np.arange(len(nt));T=[]
for ty,en in zip(*[gmsh.model.mesh.getElements(3)[q] for q in(0,2)]):
    if ty==11: T.append(mx[en.astype(int)].reshape(-1,10))
T=np.concatenate(T);u,inv=np.unique(T,return_inverse=True);X=X[u];T=inv.reshape(T.shape)
# osie: x wzdłuż, 1 = wysokość telefonu, 2 = grubość (0 strona ekranu, 0,8 strona tylna)
E_=22000.;D=np.repeat(Dm(E_,.2)[None],len(T),0);n=3*len(X);K=np.zeros((len(T),30,30));vol=np.zeros(len(T));nm=np.zeros(len(X))
for p in GP:
    N,det,B=bmat(X,T,p);w=det/24;K+=np.einsum('eia,eij,ejb,e->eab',B,D,B,w,optimize=True);vol+=w
for q in range(4,10): np.add.at(nm,T[:,q],vol/6)
nm*=4e-6/nm.sum()                                   # 4 g z elementami, w tonach
dof=(T[:,:,None]*3+np.arange(3)).reshape(len(T),30);A=sp.csr_matrix((K.ravel(),(np.repeat(dof,30,1).ravel(),np.tile(dof,30).ravel())),shape=(n,n))
x,z,t=X.T
port=np.zeros(len(X),bool)
for s in(1,-1): port|=((abs(abs(x-s*7.5)-4.65)<.02)&(z>4.5)&(z<7.9))|((abs(z-8.2)<.02)&(abs(x-s*7.5)<3.5))
fixp=port.copy()
if V=='hole':                                        # stopka mostka i gniazdo ramy ściskają płytkę wokół śruby
    for s in(-11.4,0,11.4): fixp|=(np.hypot(x-s,z-ZS)<1.3)&((t<.01)|(t>.79))
end=(np.hypot(abs(x)-31.5,z-8)<1.25)&((t<.01)|(t>.79))
fl=(t<.01)&(z<7.45)&(abs(x)>13.2)&~((abs(x)<19.5)&(z>6.4))  # kołnierz z tworzywa pod płytką
ce=X[T[:,:4]].mean(1)
def run(name,F,fix,U0=None):
    U=np.zeros(n);fr=np.ones(n,bool);fr[fix]=False
    if U0 is not None: U[:]=U0
    i=np.where(fr)[0];ps=PyPardisoSolver();Aii=A[i][:,i].tocsr();Aii.sort_indices();U[i]=ps.solve(Aii,(F-A@U)[i]);ps.free_memory(everything=True)
    S=np.zeros((len(T),6))
    for p in GP: S+=np.einsum('eij,ejk,ek->ei',D,bmat(X,T,p)[2],U[dof],optimize=True)/4
    v=vm(S); near=np.zeros(len(T),bool); q=X[fixp&~port]
    d=np.full(len(T),9.)
    for P in(X[port],q):
        if len(P): 
            m=np.where((abs(ce[:,0])<13.6)&(ce[:,1]>7.6))[0]; d[m]=np.minimum(d[m],np.sqrt(((ce[m][:,None,:2]-P[None,:,:2])**2).sum(2)).min(1)) if len(P)*len(m)<4e8 else d[m]
    bok=(abs(ce[:,0])>9.5)&(abs(ce[:,0])<14)&(ce[:,1]>8.2)&(d>.3); sr=(abs(ce[:,0])<2.8)&(ce[:,1]>7.7)&(d>.3); ba=(abs(ce[:,0])>=14)&(abs(ce[:,0])<20)
    out=lambda m:f'{v[m].max():5.0f}' if m.any() else '-'
    print(f'{V:7s} {name:44s} przy porcie {out(bok)}  środek {out(sr)}  pod układami USB4 {out(ba)} MPa; ugięcie {abs(U.reshape(-1,3)[:,2]).max():.3f} mm',flush=True)
al=lambda m:np.concatenate([np.where(m)[0]*3+q for q in range(3)])
g=9810.
def body(ax,G): F=np.zeros(n);F[np.arange(len(X))*3+ax]=nm*g*G;return F
def extra(G):                                        # głośnik i silnik wibracji, po 3 g, leżą na tylnej stronie
    F=np.zeros(n)
    for a,b in((14,30),(-28,-19)):
        k=np.where((t>.79)&(x>a)&(x<b)&(z>3.6)&(z<12.6))[0];F[k*3+2]-=3e-6*g*G/len(k)
    return F
fx=np.unique(al(fixp|end))
F=body(2,2000.);run('upadek na plecy, 2000 g, bez podparcia',F,fx)
F=-body(2,2000.)+extra(2000.);run('upadek na ekran, 2000 g, bez podparcia',F,fx);run('upadek na ekran, 2000 g, kołnierz podpiera',F,np.unique(np.r_[fx,np.where(fl)[0]*3+2]))
run('upadek na dolną krawędź, 2000 g',body(1,2000.),fx);run('upadek na bok, 2000 g',body(0,2000.),fx)
U0=np.zeros(n);U0[np.where(end)[0]*3+2]=.1;run('śruby: słupki o 0,1 mm za wysoko',np.zeros(n),fx,U0)
F=np.zeros(n);k=np.where(end&(x>0)&(t>.79))[0];F[k*3+2]=3/len(k);run('w ręce przed montażem: 3 N na końcu',F,np.unique(al(port)))
