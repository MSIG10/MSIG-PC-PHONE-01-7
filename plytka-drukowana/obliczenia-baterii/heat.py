import numpy as np,scipy.sparse as sp,scipy.sparse.linalg as sl
d=1.;W,H=80,167
X,Z=np.meshgrid(np.arange(W)-39.5,np.arange(H)+.5)
def run(ch,Ps,h=10):
    kt=np.full((H,W),0.3*0.55e-3+160*0.8e-3*0.5)   # klapka + połowa półki ramy (druga strona)
    kt+=ch*1.0
    n=W*H;ix=np.arange(n).reshape(H,W);r=[];c=[];v=[]
    for a,b,A,B in((ix[:,:-1],ix[:,1:],kt[:,:-1],kt[:,1:]),(ix[:-1],ix[1:],kt[:-1],kt[1:])):
        g=2*A*B/(A+B);a,b,g=a.ravel(),b.ravel(),g.ravel();r+=[a,b,a,b];c+=[a,b,b,a];v+=[g,g,-g,-g]
    q=np.zeros((H,W))
    for P,m in Ps:q[m]+=P/m.sum()
    G=2*h*(d*1e-3)**2
    L=sp.csr_matrix((np.concatenate(v),(np.concatenate(r),np.concatenate(c))),shape=(n,n))+sp.identity(n)*G
    T=sl.spsolve(L.tocsc(),q.ravel()).reshape(H,W);return T
full=((abs(X)<35.5)&(Z>20)&(Z<144))
win=(abs(X)<30.5)&(Z<87.2)
soc0=(X>-7.5)&(X<19)&(Z>97.5)&(Z<123.5); soc1=(X>-7.5)&(X<19)&(Z>106.5)&(Z<132.5)
r2=(X**2+(Z-57)**2);coil=(r2<22**2)&(r2>11**2)
gr=0.1e-3*1000
for keff in(3000,8000):
    kc=keff*0.4e-3
    old=full*(kc+gr);new=(full&~win)*(kc+gr)
    a=run(old,[(6,soc0)]);b=run(new,[(6,soc1)])
    bat=(abs(X)<36)&(Z>14.5)&(Z<96.9)
    chg=(X>21)&(X<30)&(Z>110)&(Z<120)
    e=run(new,[(1.8,coil),(1.0,chg),(0.6,bat)]); f=run(new,[(1.8,coil),(1.0,chg),(0.6,bat),(4,soc1)])
    print(keff,'praca 6 W stara',a.max().round(1),'nowa',b.max().round(1),'bateria sr',b[bat].mean().round(1),'maks',b[bat].max().round(1),'| indukcja 15 W',e.max().round(1),'bat maks',e[bat].max().round(1),'| indukcja + 4 W',f.max().round(1),'bat maks',f[bat].max().round(1),'aparat',b[(Z>146)&(X<-6)&(X>-31)].mean().round(1),a[(Z>146)&(X<-6)&(X>-31)].mean().round(1))
