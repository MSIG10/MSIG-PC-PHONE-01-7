# Porty USB-C: siły z wtyczki, stalowy mostek, klocki i podpory ramy
# Sprężysty model, czworościany 2. rzędu. Wymiary z modelu telefonu. Wyniki to szacunki, nic nie zmierzono.
import sys,numpy as np,gmsh,scipy.sparse as sp,time
sys.argv=[sys.argv[0]]+(sys.argv[1:] or ['new'])
P2=sys.argv[1]!='old' and sys.argv[1]!='wyciecia'; LUZ=.05 if sys.argv[1]=='luz' else 0  # new: trzy otwory na śruby, wyciecia: poprzednia wersja P, luz: nóżki mostka bez styku z płytką
V='old' if sys.argv[1]=='old' else 'new'; LC=float(sys.argv[2]) if len(sys.argv)>2 else .6
import os
RAMA=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','obliczenia-ramy')
import importlib.util
src=open(os.path.join(RAMA,'fe.py')).read(); i=src.index('a_=.5854'); j=src.index('def p1(S)')
from pypardiso import PyPardisoSolver
exec(src[i:j])
# al 7075, ppa GF35, fr4, stal (osłona 304, mostek 17-4), lut/łapki gniazda liczone jako spoina na krawędzi
MATS=dict(al=(71700.,.33),ppa=(12000.,.37),fr4=(22000.,.2),ss=(193000.,.29),st=(196000.,.27))
K=list(MATS)
gmsh.initialize();gmsh.option.setNumber("General.Verbosity",1);gmsh.option.setNumber("General.NumThreads",4)
o=gmsh.model.occ
def bx(x0,x1,y0,y1,z0,z1): return [(3,o.addBox(x0,y0,z0,x1-x0,y1-y0,z1-z0))]
def cy(x,z,r,y0,y1): return [(3,o.addCylinder(x,y0,z,0,y1-y0,0,r))]
def slot(x,w,h,z0,z1):   # owal w x h wokół (x,0), oś z
    s=o.addRectangle(x-w/2,-h/2,z0,w,h,roundedRadius=h/2-1e-4); return [e for e in o.extrude([(2,s)],0,0,z1-z0) if e[0]==3]
def rr(x0,z0,w,h,r,y0,t):
    s=o.addRectangle(x0,z0,0,w,h,roundedRadius=r); o.rotate([(2,s)],0,0,0,1,0,0,np.pi/2); o.translate([(2,s)],0,y0,0); return [e for e in o.extrude([(2,s)],0,t,0) if e[0]==3]
B=[]
# płytka dolna
b=bx(-34,34,-1.7,-.9,3.3,13)
c=bx(-1.9,1.9,-3,0,0,7.7)+bx(2.85,12.15,-3,0,0,8.2)+bx(-12.15,-2.85,-3,0,0,8.2)+cy(33.8,4.8,2.1,-3,0)+cy(-33.8,4.8,2.1,-3,0)
if V=='new': c+=sum((cy(x,11.6,.8,-3,0) if P2 else bx(x-1.55,x+1.55,-3,0,9.95,14) for x in(-11.4,0,11.4)),[])
b,_=o.cut(b,c); B+=[(b,'fr4')]
# osłony gniazd: blacha 0,3 mm z pełnym tyłem; łapki lutowane do krawędzi płytki z trzech stron
for x in(-7.5,7.5):
    s=slot(x,8.94,3.2,.4,7.9); s,_=o.cut(s,slot(x,8.34,2.6,.3,6.6)); s+=bx(x-3.35,x+3.35,-.35,.35,1.6,6.6); s,_=o.fuse(s[:1],s[1:]); B.append((s,'ss'))
    t=bx(x-4.65,x-4.4,-1.6,-.9,4.5,7.9)+bx(x+4.4,x+4.65,-1.6,-.9,4.5,7.9)+bx(x-3.5,x+3.5,-1.6,-.9,7.85,8.2); B.append((t,'ss'))
if V=='new':
    # rama: półka, klocki, słupek, podpory, ścianka, śruby
    a=bx(-37.5,37.5,-4.8,-4,4,22)+bx(-34.2,34.2,-4,1.5,13.45,14.3)+bx(-40,-37.5,-4.8,4.7,10,22)+bx(37.5,40,-4.8,4.7,10,22)+bx(-37.5,-34.2,-4,4.7,13.45,14.3)+bx(34.2,37.5,-4,4.7,13.45,14.3)
    a+=sum((bx(x-1.3,x+1.3,-4,-1.7-LUZ,10.3,13.5) if P2 else bx(x-1.3,x+1.3,-4,1.5,10.2,13.5) for x in(-11.4,0,11.4)),[])+cy(0,5.6,1.6,-4,1.5)+bx(-11,-4,-4,-1.6,4.2,7.9)+bx(4,11,-4,-1.6,4.2,7.9)+cy(31.5,8,2,-4,-1.7)+cy(-31.5,8,2,-4,-1.7)
    a,_=o.fuse(a[:1],a[1:]); B.append((a,'al'))
    m=rr(-13.2,3.85,26.4,9.4,1.4,1.6,1)+bx(-12.7,12.7,-.45,1.65,7.9,10.2)+(sum((bx(x-1.3,x+1.3,-.9+LUZ,1.65,10.1,13.45) for x in(-11.4,0,11.4)),[]) if P2 else []); m,_=o.fuse(m[:1],m[1:]); B.append((m,'st'))
    ZS,Y0=(11.6,-4) if P2 else (11.9,-1.5); g=sum((cy(x,ZS,.6,Y0,2.6)+cy(x,ZS,1.25,2.6,3.2) for x in(-11.4,0,11.4)),[])+cy(0,5.6,.68,-1.5,2.6)+cy(0,5.6,1.55,2.6,4.8); B.append((g,'st'))
else:
    a=bx(-37.5,37.5,-4.8,-4,4,22)+bx(-34.2,34.2,-4,1.5,13.45,14.3)+bx(-40,-37.5,-4.8,4.7,10,22)+bx(37.5,40,-4.8,4.7,10,22)+bx(-37.5,-34.2,-4,4.7,13.45,14.3)+bx(34.2,37.5,-4,4.7,13.45,14.3)+cy(31.5,8,2,-4,-1.7)+cy(-31.5,8,2,-4,-1.7)
    a,_=o.fuse(a[:1],a[1:]); B.append((a,'al'))
# dolna ścianka (osobny odcinek, antena) trzyma się półki tylko przez tworzywo i boki
w=bx(-40,40,-4.8,5.4,0,2.5)+bx(-40,-37.5,-4.8,4.7,2.4,10.1)+bx(37.5,40,-4.8,4.7,2.4,10.1); w,_=o.fuse(w[:1],w[1:])
cw=slot(-7.5,9.4,3.5,-1,3)+slot(7.5,9.4,3.5,-1,3)
if V=='new': cw+=slot(-7.5,10.64,4.9,1,3)+slot(7.5,10.64,4.9,1,3)
w,_=o.cut(w,cw); B.append((w,'al'))
q=bx(-37.5,37.5,-4.8,-4,2.5,4)+bx(-37.5,37.5,-4,-1.75,2.5,7.5)
cq=bx(12.9,19.5,-3,0,6.4,9)+bx(-19.5,-12.9,-3,0,6.4,9)+cy(31.5,8,2,-4,-1.7)+cy(-31.5,8,2,-4,-1.7)
if V=='new': cq+=cy(0,5.6,1.6,-4,0)+bx(-11,-4,-4,0,4.2,7.9)+bx(4,11,-4,0,4.2,7.9)+bx(-13.2,13.2,-2.5,0,2.4,4.4)
q,_=o.cut(q,cq); B.append((q,'ppa'))
al=sum((b for b,_ in B),[]); own=sum(([k]*len(b) for b,k in B),[])
# pierwszeństwo: śruby (st) przed mostkiem i ramą
out,mp=o.fragment(al[:1],al[1:]); o.synchronize()
pr=dict(al=1,ppa=0,fr4=2,ss=3,st=4); tag={}
for k,m in zip(own,mp):
    for d,t in m:
        if d==3 and (t not in tag or pr[k]>pr[tag[t]]): tag[t]=k
f=gmsh.model.mesh.field
k=f.add("Box")
for n,v in dict(VIn=LC,VOut=2.2,XMin=-14,XMax=14,YMin=-5,YMax=4,ZMin=0,ZMax=14.5,Thickness=8).items(): f.setNumber(k,n,v)
f.setAsBackgroundMesh(k);gmsh.option.setNumber("Mesh.MeshSizeExtendFromBoundary",0);gmsh.option.setNumber("Mesh.MeshSizeFromPoints",0);gmsh.option.setNumber("Mesh.Algorithm3D",10)
gmsh.model.mesh.generate(3);gmsh.model.mesh.setOrder(2)
nt,xyz,_=gmsh.model.mesh.getNodes();X=xyz.reshape(-1,3);mx=np.zeros(int(nt.max())+1,int);mx[nt.astype(int)]=np.arange(len(nt));T=[];M=[]
for t,m in tag.items():
    ty,_,en=gmsh.model.mesh.getElements(3,t)
    for a,e in zip(ty,en):
        if a==11: e=mx[e.astype(int)].reshape(-1,10);T.append(e);M.append(np.full(len(e),K.index(m)))
T=np.concatenate(T);M=np.concatenate(M);u,inv=np.unique(T,return_inverse=True);X=X[u];T=inv.reshape(T.shape)
D=np.array([Dm(*MATS[k]) for k in K])[M];n=3*len(X);Ke=np.zeros((len(T),30,30));vol=np.zeros(len(T))
for p in GP:
    N,det,Bm=bmat(X,T,p);w=det/24;Ke+=np.einsum('eia,eij,ejb,e->eab',Bm,D,Bm,w,optimize=True);vol+=w
dof=(T[:,:,None]*3+np.arange(3)).reshape(len(T),30);A=sp.csr_matrix((Ke.ravel(),(np.repeat(dof,30,1).ravel(),np.tile(dof,30).ravel())),shape=(n,n))
fx=np.where(X[:,2]>21.99)[0];fr=np.ones(n,bool)
for q in range(3): fr[fx*3+q]=False
i=np.where(fr)[0]
# obciążenia na prawym porcie: 100 N do środka na dno gniazda i 1 Nm zginania (góra/dół, lewo/prawo) na wejściu osłony
x0=7.5;F=np.zeros((n,3))
e=np.where((abs(X[:,2]-6.6)<.01)&(abs(X[:,0]-x0)<4.2)&(abs(X[:,1])<1.35))[0];F[e*3+2,0]=100/len(e)
osl=np.where((abs(X[:,0]-x0)<4.5)&(abs(X[:,1])<1.61)&(X[:,2]<6.61))[0]
def couple(ax):   # moment 1000 Nmm: siły na wejściu (z<1) i przy dnie (z 5..6,6)
    a=osl[X[osl,2]<1.2];b=osl[X[osl,2]>5];h=X[b,2].mean()-X[a,2].mean();return a,b,1000/h
for j,ax in((1,1),(2,0)):
    a,b_,P=couple(ax);F[a*3+ax,j]+=P/len(a);F[b_*3+ax,j]-=P/len(b_);print('para sił',nn:=round(P),'N')
U=np.zeros((n,3))
def sol(fr,Fj):
    i=np.where(fr)[0];ps=PyPardisoSolver();Aii=A[i][:,i].tocsr();Aii.sort_indices();r=np.zeros((n,Fj.shape[1]));r[i]=ps.solve(Aii,Fj[i]);ps.free_memory(everything=True);return r
U[:,[0,2]]=sol(fr,F[:,[0,2]])
lip=osl[(X[osl,2]<1.01)&(abs(X[osl,1])>1.5)];fr2=fr.copy();fr2[lip*3+1]=False;U[:,1]=sol(fr2,F[:,1:2])[:,0]
ce=X[T[:,:4]].mean(1);print(sys.argv[1],'LC',LC,'węzły',len(X),'elementy',len(T))
def q95(v,w,m,f=.995):
    v,w=v[m],w[m];s=np.argsort(v);cw=np.cumsum(w[s]);return v[s][np.searchsorted(cw,f*cw[-1])]
for j,nm in enumerate(('pchanie 100 N','zginanie góra/dół 1 Nm','zginanie lewo/prawo 1 Nm')):
    S=np.zeros((len(T),6))
    for p in GP: S+=np.einsum('eij,ejk,ek->ei',D,bmat(X,T,p)[2],U[:,j][dof],optimize=True)/4
    v=vm(S);tip=osl[X[osl,2]<1.2] if j else e
    print(nm,'| ruch gniazda um',(np.abs(U.reshape(-1,3,3)[tip,:,j]).mean(0)*1000).round(1).tolist(),end=' ')
    for k,lab in(('fr4','płytka'),('ppa','tworzywo'),('al','rama'),('st','mostek i śruby'),('ss','osłona i łapki')):
        m=(M==K.index(k))&(ce[:,2]<16)&~((M==K.index('al'))&(ce[:,2]<2.5))
        if k=='ss':
            m1=m&(ce[:,1]<-.9)&((abs(abs(ce[:,0]-np.sign(ce[:,0])*7.5)-4.52)<.13)|(ce[:,2]>7.9)); print('| łapki lutowane max',round(q95(v,vol,m1)),end=' ')
        elif m.any():
            z=ce[m][v[m].argmax()].round(1).tolist(); print('|',lab,round(q95(v,vol,m)),'max',round(v[m].max()),z,end=' ')
    # siła przenoszona przez płytkę: składowa z w przekroju x=const nad gniazdem (x 12,2..13,1 oraz z drugiej strony)
    print()
