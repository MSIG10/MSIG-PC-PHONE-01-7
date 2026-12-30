# Od przepływu do temperatury: krzywa wentylatora + boczne okno, potem przewodzenie w pleckach telefonu
import numpy as np,pickle,math,glob,sys
from scipy.sparse import lil_matrix; from scipy.sparse.linalg import spsolve
mm=1e-6; RHO=1.17
QM,PM=55.5/3600,2.37*9.81
D=lambda A,Q:.5*RHO*(Q/A)**2
SIDE=1.45 # tarcie bocznych ścian i kratka pod lejem ponad wynik 2D: tylko mały dodatek, patrz dp()
def oper(c,n=1.,feet=11.1):
    # c: opór tunelu z symulacji p=c*q^2 (q w m3/s); zwraca przepływ wentylatora i tunelu
    kb=.5*RHO*(1.5/(283*mm)**2+1.6/(371*mm)**2); c=c+.5*RHO*.45/(3720*mm)**2
    x=1/(1+math.sqrt(c/kb)); ct=c*x*x+.5*RHO*(1/(math.pi*81*feet*mm)**2+.4/(3500*mm)**2)
    a,b,cc=ct,PM*n/QM,-PM*n*n; Q=(-b+math.sqrt(b*b-4*a*cc))/2/a
    return Q,Q*x
def temp(V,H,P=8.,rcase=.005,vk=3000,hback=None):
    dx=2.; nx,nv=40,84; X=(np.arange(nx)+.5)*dx-40; Y=(np.arange(nv)+.5)*dx-.5
    kt=np.full((nv,nx),.10); h=np.zeros((nv,nx)); s=np.zeros((nv,nx))
    for i,v in enumerate(Y):
        for j,x in enumerate(X):
            if abs(x)<35.5 and 20<v<144 and not(abs(x)<30.5 and v<87.2): kt[i,j]+=vk*.4e-3
            if abs(x)<36 and 87.2<v<144: kt[i,j]+=.1
            hb=np.interp(v,V,H) if abs(x)<36.5 and v<140 else 7.
            h[i,j]=1/(1/hb+rcase+.0018)+1/(1/10+.004)
            if -8<x<19.5 and 106<v<133: s[i,j]=1
    s*=P/s.sum(); N=nx*nv; A=lil_matrix((N,N)); I=lambda i,j:i*nx+j
    for i in range(nv):
        for j in range(nx):
            a=I(i,j); A[a,a]+=h[i,j]*dx*dx*1e-6
            for q,w in((i+1,j),(i,j+1)):
                if q<nv and w<nx:
                    g=2/(1/kt[i,j]+1/kt[q,w]); b=I(q,w); A[a,a]+=g;A[b,b]+=g;A[a,b]-=g;A[b,a]-=g
    T=spsolve(A.tocsr(),s.ravel()).reshape(nv,nx); return float(T[s>0].mean()),float(T.max())
def temp2(V,H,P=8.,rcase=.005,vk=3000,sink=None):
    # sink=(x0,x1,v0,v1,Rstyk,ht): radiator dociśnięty do plecków, ht = zastępczy współczynnik na podstawę
    dx=2.; nx,nv=40,84; X=(np.arange(nx)+.5)*dx-40; Y=(np.arange(nv)+.5)*dx-.5; N=nx*nv; a2=dx*dx*1e-6
    kt=np.full((nv,nx),.10); s=np.zeros((nv,nx)); M=2*N if sink else N; A=lil_matrix((M,M))
    for i,v in enumerate(Y):
        for j,x in enumerate(X):
            if abs(x)<35.5 and 20<v<144 and not(abs(x)<30.5 and v<87.2): kt[i,j]+=vk*.4e-3
            if abs(x)<36 and 87.2<v<144: kt[i,j]+=.1
            q=i*nx+j; A[q,q]+=a2/(1/10+.004); u=False
            if sink:
                u=sink[0]<x<sink[1] and sink[2]<v<sink[3]
                if u: g=a2/(rcase+.0018+sink[4]); A[q,q]+=g; A[q+N,q+N]+=g+a2*sink[5]; A[q,q+N]-=g; A[q+N,q]-=g
                else: A[q+N,q+N]+=1
            if not u:
                hb=np.interp(v,V,H) if abs(x)<36.5 and v<140 else 7.
                A[q,q]+=a2/(1/hb+rcase+.0018)
            if -8<x<19.5 and 106<v<133: s[i,j]=1
    s*=P/s.sum(); ins=lambda i,j: sink and sink[0]<X[j]<sink[1] and sink[2]<Y[i]<sink[3]
    for i in range(nv):
        for j in range(nx):
            for q,w in((i+1,j),(i,j+1)):
                if q<nv and w<nx:
                    a,b=i*nx+j,q*nx+w; g=2/(1/kt[i,j]+1/kt[q,w]); A[a,a]+=g;A[b,b]+=g;A[a,b]-=g;A[b,a]-=g
                    if ins(i,j) and ins(q,w): a+=N;b+=N;g=.0015*200; A[a,a]+=g;A[b,b]+=g;A[a,b]-=g;A[b,a]-=g
    T=spsolve(A.tocsr(),np.concatenate([s.ravel(),np.zeros(M-N)]))[:N].reshape(nv,nx); return float(T[s>0].mean()),float(T.max())
def ev(n,rpm=1.,**k):
    r=pickle.load(open(n+'.pkl','rb')); q0=r['q']/3600; c=r['pin']/q0**2; Q,q=oper(c,rpm); f=(q/q0)**.75
    m=(r['V']>87)&(r['V']<140); t,_=temp2(r['V'],r['H']*f,**k); return Q*3600,q*3600,Q/QM/rpm,float(np.interp(np.arange(88,140,.5),r['V'],r['H']).mean()*f),t,float(np.interp(119.5,r['V'],r['H'])*f)
def rpm_for(n,t):
    lo,hi=.2,1.6
    for _ in range(22):
        m=(lo+hi)/2
        if ev(n,m)[4]>t: lo=m
        else: hi=m
    return m
if __name__=='__main__':
    for n in sys.argv[1:]:
        e=ev(n); m=rpm_for(n,REF) if 'REF' in globals() else None
        if m is None: REF=ev(n,.7)[4]; m=.7
        print('%-10s went %.1f tunel %.1f m3/h (%.0f%%) h śr. %.1f h CPU %.1f | CPU +%.1f K przy 8 W | przy 70%% obr +%.1f | równe temp. przy %.0f obr/min, %.1f dB'%(n,e[0],e[1],100*e[2],e[3],e[5],e[4],ev(n,.7)[4],m*2200,17.7+50*math.log10(m)))
