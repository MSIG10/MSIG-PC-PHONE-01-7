# Upadek płasko na dolną krawędź: pełna dolna ścianka etui z TPU z otworami na wtyczki USB-C i głośnik, między sztywnym telefonem a płaskim podłożem.
# Połowa długości (strona głośnika) i połowa grubości, siatka heksagonalna, duże odkształcenia, kontakt karny bez tarcia na wszystkich wolnych powierzchniach.
# użycie: etui4.py ścianka_dolna ścianka_boczna promień mu wzór(pelna|rowki|stara) [b]
import sys,numpy as np,felupe as fem,scipy.sparse as sp
from pypardiso import spsolve
import warnings;warnings.filterwarnings('ignore')
tb,ts,Ro,mu=map(float,sys.argv[1:5]);pat=sys.argv[5];bond='b' in sys.argv[6:]
hh=6.3;nr,na,nl,ny,nh=6,16,6,7,32;Lz=8.
def outer(d): # przecięcie promienia z (32,8) z obrysem zewnętrznym (x-32, 8-z)
    ax,az=8+ts,8+tb;cx,cz=ax-Ro,az-Ro
    c=[]
    if d[0]>1e-9 and ax/d[0]*d[1]<=cz: return ax/d[0]*d
    if d[1]>1e-9 and az/d[1]*d[0]<=cx: return az/d[1]*d
    m=np.array([cx,cz]);B=d@m;C=m@m-Ro*Ro;return (B+np.sqrt(B*B-C))*d
P=[]
for i in range(-nh-na,na+nl+1):
    if i<-na: x=-32*(-na-i)/nh;pi=np.array([x,8.]);po=np.array([x,8+tb])
    elif i<=na:
        th=np.radians(45*(1+i/na));d=np.array([np.sin(th),np.cos(th)]);pi=8*d;po=outer(d)
    else: z=-Lz*(i-na)/nl;pi=np.array([8.,z]);po=np.array([8+ts,z])
    P.append([pi+(po-pi)*k/nr for k in range(nr+1)])
P=np.array(P);Y=np.linspace(0,hh,ny+1);ns=len(P)
idx=lambda i,j,k:(i*(nr+1)+j)*(ny+1)+k
X=np.array([[P[i,j,0],Y[k],P[i,j,1]] for i in range(ns) for j in range(nr+1) for k in range(ny+1)])
def keep(i,j,k):
    if i>=nh: return True
    x=i+.5;y=(Y[k]+Y[k+1])/2
    if pat=='stara': return x>30.5
    if 1<x<14 and y<3.7: return False
    if 15.4<x<29 and y<1.6: return False
    if pat=='rowki' and j<nr//2 and i%4 in(1,2) and y<5.4: return False
    return True
cl=np.array([[idx(i,j,k),idx(i,j+1,k),idx(i,j+1,k+1),idx(i,j,k+1),idx(i+1,j,k),idx(i+1,j+1,k),idx(i+1,j+1,k+1),idx(i+1,j,k+1)] for i in range(ns-1) for j in range(nr) for k in range(ny) if keep(i,j,k)])
used,inv=np.unique(cl,return_inverse=True);X=X[used];cl=inv.reshape(cl.shape)
m=fem.Mesh(X,cl[:,[3,2,1,0,7,6,5,4]],'hexahedron');R=fem.RegionHexahedron(m)
f=fem.FieldContainer([fem.Field(R,dim=3)]);sb=fem.SolidBodyNearlyIncompressible(fem.NeoHooke(mu=mu),f,bulk=mu*30)
nn=len(X)
fc=np.concatenate([cl[:,q] for q in([0,1,2,3],[4,5,6,7],[0,1,5,4],[2,3,7,6],[0,3,7,4],[1,2,6,5])]);u,ix,ct=np.unique(np.sort(fc,1),axis=0,return_index=True,return_counts=True);fc=fc[ix[ct==1]]
A=np.zeros(nn);a=np.linalg.norm(np.cross(X[fc[:,2]]-X[fc[:,0]],X[fc[:,3]]-X[fc[:,1]]),axis=1)/2
onsym=(np.abs(X[fc][:,:,1]).max(1)<1e-9)|(np.abs(X[fc][:,:,0]+32).max(1)<1e-9)|(np.abs(X[fc][:,:,2]+Lz).max(1)<1e-9)
nz=np.abs(np.cross(X[fc[:,2]]-X[fc[:,0]],X[fc[:,3]]-X[fc[:,1]])[:,1])/2/np.maximum(a,1e-12)
for q in range(4): np.add.at(A,fc[:,q],np.where(onsym|(nz>.9),0,a/4))
rad=lambda x:np.where(x[:,0]<0,x[:,2],np.hypot(np.maximum(x[:,0],0),np.maximum(x[:,2],0)))
x0=X[:,0];inn=np.where((np.where(x0<0,X[:,2],np.hypot(x0,np.maximum(X[:,2],0)))<8+1e-6)&(X[:,2]>=0)|((X[:,2]<0)&(x0<8+1e-6)))[0]
kp=mu*150;reach=8+tb
fix=[np.where(X[:,1]==0)[0]*3+1,np.where(x0<-32+1e-6)[0]*3,(np.where(X[:,2]<-Lz+1e-6)[0][:,None]*3+np.arange(3)).ravel()]
if bond: fix.append((inn[:,None]*3+np.arange(3)).ravel())
fix=np.unique(np.concatenate(fix));hd=(np.arange(nn)[:,None]*3+np.arange(3));ri=np.repeat(hd,3,1).ravel();ci=np.tile(hd,3).ravel();fr=np.setdiff1d(np.arange(3*nn),fix)
ep=.01
def sm(d): r=np.sqrt(d*d+ep*ep);return .5*(d+r),.5*(1+d/r)
def cont(x,dl):
    g=np.zeros((nn,3));K=np.zeros((nn,3,3))
    p,w=sm(x[:,2]-(reach-dl));k=kp*A;g[:,2]+=k*p;K[:,2,2]+=k*w;F=(k*p).sum()
    if not bond:
        fl=x[:,0]<0;r=rad(x);n=np.zeros((nn,3));q=np.maximum(x[:,[0,2]],0);rr=np.maximum(np.hypot(q[:,0],q[:,1]),1e-9);n[:,0]=np.where(fl,0,q[:,0]/rr);n[:,2]=np.where(fl,1,q[:,1]/rr)
        p,w=sm(8-r);g-=(k*p)[:,None]*n;K+=(k*w)[:,None,None]*np.einsum('ni,nj->nij',n,n)
    return g.ravel(),K,F
U=np.zeros(3*nn);out=[(0.,0.,0.)];dl=E=0;st=.05
print(f'ścianka dolna {tb}, boczna {ts}, promień {Ro}, mu {mu}, {pat}, {"klejone" if bond else "ślizg"}, węzłów {nn}',flush=True)
while dl<tb*.9 and E<9:
    ok=False;U0=U.copy();tr=dl+st
    for it in range(25):
        f[0].values[:]=U.reshape(-1,3);g=sb.assemble.vector(f).toarray().ravel();gc,Kc,F=cont(X+U.reshape(-1,3),tr);res=(g+gc)[fr]
        rn=np.linalg.norm(res)/max(abs(F),1)
        if it and rn<1e-3: ok=True;break
        if not np.isfinite(rn): break
        K=(sb.assemble.matrix(f).tocsr()+sp.csr_matrix((Kc.ravel(),(ri,ci)),shape=(3*nn,3*nn)))[fr][:,fr].tocsr();K.sort_indices()
        du=np.zeros(3*nn);du[fr]=spsolve(K,-res);U=U+du*min(1,.5/abs(du).max())
    if not ok:
        U=U0;st/=2
        if st<.003: print('stop');break
        f[0].values[:]=U.reshape(-1,3);sb.assemble.vector(f);continue
    F*=4;E+=(F+out[-1][1])/2*(tr-dl)/1000;dl=tr;out.append((dl,F,E));st=min(st*1.4,.1)
out=np.array(out);np.savetxt(f'etui4_{tb}_{ts}_{Ro}_{mu}_{pat}_{"b" if bond else "s"}.txt',out)
for q in out[::3]: print('%.2f mm %6.0f N %.2f J'%tuple(q))
print('koniec %.2f mm %6.0f N %.2f J'%tuple(out[-1]))
W=.41*9.81;Et=out[:,2]+out[:,1]**2/2/30000/1000
print('upadek 1 m: siła %.0f N, ugięcie %.2f mm'%(np.interp(W,Et,out[:,1]),np.interp(W,Et,out[:,0])) if Et[-1]>W else f'za mało danych, energia {Et[-1]:.2f}')
