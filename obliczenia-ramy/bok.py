# Boczna ścianka etui ściskana na płasko: płaski stan odkształcenia, siła na 1 mm długości, kontakt bez tarcia lub klejony
import sys,numpy as np,felupe as fem,scipy.sparse as sp
from pypardiso import spsolve
import warnings;warnings.filterwarnings('ignore')
def curve(t,mu,bond,hh=6.3,nr=8,ny=24):
    if not bond:
        d=np.linspace(0,t*.75,200);l=1-d/t;return np.c_[d,2*hh*mu*(l**-3-l)]
    m=fem.Cube(b=(1,hh,t),n=(2,ny+1,nr+1));X=m.points;nn=len(X);R=fem.RegionHexahedron(m)
    f=fem.FieldContainer([fem.Field(R,dim=3)]);sb=fem.SolidBodyNearlyIncompressible(fem.NeoHooke(mu=mu),f,bulk=mu*30)
    fix=[np.arange(nn)*3,np.where(X[:,1]==0)[0]*3+1];bo=np.where(X[:,2]==0)[0];to=np.where(X[:,2]==t)[0];fix+=[bo*3+2,to*3+2]
    if bond: fix+=[bo*3+1]
    fix=np.unique(np.concatenate(fix));fr=np.setdiff1d(np.arange(3*nn),fix);U=np.zeros(3*nn);o=[(0,0)];d=0
    while d<t*.62:
        d+=.05;U[to*3+2]=-d;ok=False
        for it in range(30):
            f[0].values[:]=U.reshape(-1,3);g=sb.assemble.vector(f).toarray().ravel()
            if it and np.linalg.norm(g[fr])<1e-5*max(1,abs(g).max()): ok=True;break
            K=sb.assemble.matrix(f).tocsr()[fr][:,fr].tocsr();K.sort_indices();U[fr]+=spsolve(K,-g[fr])
            if not np.isfinite(U).all(): break
        if not ok: break
        o.append((d,-g[to*3+2].sum()*2))
    return np.array(o)
def drop(F,dmax,k,W=.41*9.81):
    d=np.linspace(0,dmax,600);f=np.array([F(q) for q in d]);E=np.cumsum(np.r_[0,(f[1:]+f[:-1])/2*np.diff(d)])/1000;Et=E+f**2/2/k/1000
    return np.interp(W,Et,f),np.interp(W,Et,d),Et[-1]
for mu in(10.,16.):
  for b in(0,1):
    a,b1,c=curve(1.6,mu,b),curve(2.2,mu,b),curve(2.8,mu,b)
    I=lambda c,d:np.interp(max(d,0),c[:,0],c[:,1])
    new=drop(lambda d:I(a,d)*140,a[-1,0],float(sys.argv[1]));old=drop(lambda d:I(c,d)*27+I(b1,d-.6)*118,min(c[-1,0],b1[-1,0]+.6),float(sys.argv[1]))
    dd=old[1];print('   stare: końce %.0f N, środek %.0f N'%(I(c,dd)*27,I(b1,dd-.6)*118));mid=drop(lambda d:I(a,d)*92,a[-1,0],float(sys.argv[1]));print('   nowe, nacisk tylko na środek: %.0f N przy %.2f mm (E max %.1f)'%mid)
    g=curve(1.05,mu,b);rel=drop(lambda d:I(a,d)*28+I(g,d-.5)*105+I(a,d)*105*.1,1.0,25000.);print('   nowe z ulgą 0,5 mm w środku: %.0f N przy %.2f mm (E max %.1f)'%rel,'końce %.0f N'%(I(a,rel[1])*28))
    print('mu',mu,'klejone' if b else 'ślizg','nowe 1,5 mm: %.0f N przy %.2f mm (E max %.1f)'%new,'| stare 2,2 mm: %.0f N przy %.2f mm (E max %.1f)'%old)
