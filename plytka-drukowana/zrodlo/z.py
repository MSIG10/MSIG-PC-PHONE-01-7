# impedancja różnicowa: 2D Laplace metodą różnic skończonych, siatka 2,5 µm
import numpy as np,scipy.sparse as sp,scipy.sparse.linalg as sl
def C(w,s,t,below,above,er,strip,air):
    d=2.5;W=int(700/d);H=int((below+t+(above if strip else 300))/d);eps=np.ones((H,W))*er
    if not strip: eps[int((below)/d):]=1. if not air else 1.;eps[int(below/d):int((below+t+15)/d)]=3.5
    if air: eps[:]=1
    y0,y1=int(below/d),int((below+t)/d);c=W//2;a=int(s/2/d);b=int((s/2+w)/d)
    V=np.full((H+1,W+1),np.nan);V[0]=0;V[-1]=0 if strip else np.nan;V[:,0]=V[:,-1]=0
    if not strip: V[-1]=0
    V[y0:y1+1,c+a:c+b+1]=.5;V[y0:y1+1,c-b:c-a+1]=-.5
    N=(H+1)*(W+1);ix=np.arange(N).reshape(H+1,W+1);E=np.pad(eps,1,mode='edge')
    gx=(E[:-1,1:-1]+E[1:,1:-1])/2;gy=(E[1:-1,:-1]+E[1:-1,1:])/2
    I=np.r_[ix[:,:-1].ravel(),ix[:-1].ravel()];J=np.r_[ix[:,1:].ravel(),ix[1:].ravel()];G=np.r_[gx.ravel(),gy.ravel()]
    L=sp.csr_matrix((np.r_[G,G,-G,-G],(np.r_[I,J,I,J],np.r_[I,J,J,I])),shape=(N,N));v=V.ravel();f=np.isnan(v);u=np.where(f,0,v)
    u[f]=sl.spsolve(L[f][:,f].tocsc(),-(L[f]@u));return u@(L@u)*8.854e-12
def Z(w,s,t,b,a,er,strip):
    c=C(w,s,t,b,a,er,strip,False);c0=C(w,s,t,b,a,er,strip,True);return 1/(2.998e8*np.sqrt(c*c0))
for nm,b,a,t,st in(('pasek wewnętrzny 47/47 µm',47.5,47.5,15,True),('ścieżka zewnętrzna 47 µm',47.5,0,25,False),('pasek z pominiętą masą 110/110 µm',110,110,15,True)):
    for w,s in((40,60),(50,70),(60,75),(75,75),(75,100)): print(nm,w,s,round(Z(w,s,t,b,a,3.4,st),1),'Ω')
