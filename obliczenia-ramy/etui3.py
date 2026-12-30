# Zgniatanie rogu etui z TPU między telefonem (sztywny, promień 8 mm) a płaskim podłożem pod 45 stopni.
# Połowa rogu i polowa wysokości (symetria), siatka heksagonalna, duże odkształcenia, materiał prawie nieściśliwy, kontakt karny bez tarcia.
import sys,numpy as np,felupe as fem,scipy.sparse as sp
from pypardiso import spsolve
import warnings;warnings.filterwarnings('ignore')
t,Ro,mu=map(float,sys.argv[1:4]);bond=len(sys.argv)>4 and sys.argv[4]=='b';hh=float(sys.argv[5]) if len(sys.argv)>5 else 7.3
nr,na,nl,ny=8,16,12,8;Lz=16.
c=np.array([32.,8.])
def outer(th): # th 0..45 od przekątnej do osi x, promień z c do obrysu
    d=np.array([np.cos(np.radians(45-th)),np.sin(np.radians(45-th))]) # (x, -z)
    a=8+t;q=a-Ro # środek łuku zewn. względem c
    # prosta x=a
    r=a/d[0]; 
    if r*d[1]<=q: return r*d
    m=np.array([q,q]);B=d@m;C=m@m-Ro*Ro;return (B+np.sqrt(B*B-C))*d
P=[]
nh=4;LH=5.
for i in range(-nh-na,na+nl+1):
    if i<-na:
        x=-LH*(-na-i)/nh;pi=np.array([x,8]);po=np.array([x,8+t])
    elif i<0:
        th=45*(-i)/na;q=np.array([np.cos(np.radians(45-th)),np.sin(np.radians(45-th))]);pi=8*q[::-1];po=outer(th)[::-1]
    elif i<=na:
        th=45*i/na;d=np.array([np.cos(np.radians(45-th)),np.sin(np.radians(45-th))]);pi=8*d;po=outer(th)
    else:
        z=-Lz*(i-na)/nl;pi=np.array([8,z]);po=np.array([8+t,z])
    P.append([pi+(po-pi)*k/nr for k in range(nr+1)])
P=np.array(P) # [s,r,(x,-z)]
Y=np.linspace(0,hh,ny+1);ns=2*na+nl+1+nh
idx=lambda i,j,k:(i*(nr+1)+j)*(ny+1)+k
X=np.array([[P[i,j,0],Y[k],P[i,j,1]] for i in range(ns) for j in range(nr+1) for k in range(ny+1)])
cl=[[idx(i,j,k),idx(i,j+1,k),idx(i,j+1,k+1),idx(i,j,k+1),idx(i+1,j,k),idx(i+1,j+1,k),idx(i+1,j+1,k+1),idx(i+1,j,k+1)] for i in range(ns-1) for j in range(nr) for k in range(ny)]
m=fem.Mesh(X,np.array(cl)[:,[3,2,1,0,7,6,5,4]],'hexahedron');R=fem.RegionHexahedron(m)
f=fem.FieldContainer([fem.Field(R,dim=3)]);sb=fem.SolidBodyNearlyIncompressible(fem.NeoHooke(mu=mu),f,bulk=mu*30)
nn=len(X)
def area(j):
    A=np.zeros(nn);N=np.zeros((nn,3))
    for i in range(ns-1):
        for k in range(ny):
            q=[idx(i,j,k),idx(i+1,j,k),idx(i+1,j,k+1),idx(i,j,k+1)];a=np.linalg.norm(np.cross(X[q[2]]-X[q[0]],X[q[3]]-X[q[1]]))/2
            for z in q:A[z]+=a/4
    return A
Ao,Ai=area(nr),area(0);kp=mu*150
d45=np.array([0,0,1.]);tmax=t;reach=8+t
if abs(X[:,1]).max()==0: raise SystemExit
# symetria: y=0 -> uy=0; przekątna: (x,-z) antysymetria -> obrót układu
diag=np.zeros(0,int);sy=np.where(X[:,1]==0)[0];end=np.where(X[:,2]<-Lz+1e-6)[0];inn=np.where(Ai>0)[0]
fix=np.r_[sy*3+1,(end[:,None]*3+np.arange(3)).ravel()]
if bond: fix=np.r_[fix,(inn[:,None]*3+np.arange(3)).ravel()]
fix=np.unique(fix);kd=mu*1e4
hd=(np.arange(nn)[:,None]*3+np.arange(3));ri=np.repeat(hd,3,1).ravel();ci=np.tile(hd,3).ravel();fr=np.setdiff1d(np.arange(3*nn),fix)
nd=np.array([1,0,-1])/2**.5
ep=.02
def sm(d): r=np.sqrt(d*d+ep*ep);return .5*(d+r),.5*(1+d/r)
def cont(x,dl):
    g=np.zeros((nn,3));K=np.zeros((nn,3,3))
    p,w=sm(x@d45-(reach-dl));k=kp*Ao;g+=(k*p)[:,None]*d45;K+=(k*w)[:,None,None]*np.outer(d45,d45);F=(k*p).sum()
    if not bond:
        flat=x[:,0]<0;q=np.maximum(x[:,[0,2]],0);r=np.where(flat,x[:,2],np.linalg.norm(q,axis=1));n=np.zeros((nn,3));n[:,0]=np.where(flat,0,q[:,0]/r);n[:,2]=np.where(flat,1,q[:,1]/r)
        p,w=sm(8-r);k=kp*Ai;g-=(k*p)[:,None]*n;K+=(k*w)[:,None,None]*np.einsum('ni,nj->nij',n,n)
    return g.ravel(),K,F
U=np.zeros(3*nn);out=[(0.,0.,0.)];dl=E=0;st=.1
print(f't={t} Ro={Ro} mu={mu} {"klejone" if bond else "ślizg"} grubość w rogu {tmax:.2f} mm',flush=True)
while dl<tmax*.95 and E<8:
    ok=False;U0=U.copy();tr=dl+st
    for it in range(30):
        f[0].values[:]=U.reshape(-1,3);g=sb.assemble.vector(f).toarray().ravel();gc,Kc,F=cont(X+U.reshape(-1,3),tr);res=(g+gc)[fr]
        rn=np.linalg.norm(res)/max(F,1)
        if it and rn<1e-3: ok=True;break
        if not np.isfinite(rn): break
        K=(sb.assemble.matrix(f).tocsr()+sp.csr_matrix((Kc.ravel(),(ri,ci)),shape=(3*nn,3*nn)))[fr][:,fr].tocsr();K.sort_indices()
        du=np.zeros(3*nn);du[fr]=spsolve(K,-res);U=U+du*min(1,.8/abs(du).max())
    if not ok:
        U=U0;st/=2
        if st<.005: print('stop');break
        f[0].values[:]=U.reshape(-1,3);sb.assemble.vector(f);continue
    F*=4;E+=(F+out[-1][1])/2*(tr-dl)/1000;dl=tr;out.append((dl,F,E));st=min(st*1.3,.1)
out=np.array(out);np.savetxt(f'etui2_edge_{t}_{Ro}_{mu}_{"b" if bond else "s"}.txt',out)
for q in out[::3]: print('%.2f mm %6.0f N %.2f J'%tuple(q))
print('koniec %.2f mm %6.0f N %.2f J'%tuple(out[-1]))
# upadek z 1 m: energia dzielona między etui i ramę
for M,kf in((.41,32500.),):
    W=M*9.81;Et=out[:,2]+out[:,1]**2/2/kf/1000;i=np.searchsorted(Et,W)
    if i<len(Et): 
        w=(W-Et[i-1])/(Et[i]-Et[i-1]);print(f'upadek 1 m, {M*1000:.0f} g: siła {out[i-1,1]+w*(out[i,1]-out[i-1,1]):.0f} N, ugięcie rogu {out[i-1,0]+w*(out[i,0]-out[i-1,0]):.2f} z {tmax:.2f} mm')
    else: print('za mało danych, energia',Et[-1])
