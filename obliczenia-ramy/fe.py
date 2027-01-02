import sys
NEW=sys.argv[1]!="old"; V16=sys.argv[1].startswith("f1"); MASS=float(__import__('os').environ.get('MASS','.367')) if V16 else .342
import os
ZE=float(os.environ.get('ZE','13.5')); ZL=float(os.environ.get('ZL','9')); PLE,PLN,PLS=[float(q) for q in os.environ.get('PL','9500,.38,140').split(',')]
import gmsh,numpy as np,scipy.sparse as sp,time,sys
from pypardiso import PyPardisoSolver
MAT={'al':(71700.,.33,2.81e-9),'pl':(PLE,PLN,1.64e-9 if PLE>1e4 else 1.53e-9),'ss':(193000.,.29,8.0e-9)}
def rr(o,x0,z0,w,h,r,y0,t):
    s=o.addRectangle(x0,z0,0,w,h,roundedRadius=r)
    o.rotate([(2,s)],0,0,0,1,0,0,np.pi/2)       # (x,z)->(x,-0..,z)
    o.translate([(2,s)],0,y0,0)
    return [e for e in o.extrude([(2,s)],0,t,0) if e[0]==3]
def bx(o,x0,x1,y0,y1,z0,z1): return [(3,o.addBox(x0,y0,z0,x1-x0,y1-y0,z1-z0))]
def build(lc=2.2,lf=.7,plate=.8,rib=None,split=True,gap=1.5,ring=1.5,extra=None):
    """rib: opcjonalna nakładka z tworzywa od środka przy przerwach (grubość x, długość z)"""
    if gmsh.isInitialized(): gmsh.finalize()
    gmsh.initialize();gmsh.option.setNumber("General.Verbosity",1);gmsh.option.setNumber("General.NumThreads",4)
    o=gmsh.model.occ
    b=rr(o,-40,0,80,167,8,-6.25,12.5)
    b,_=o.cut(b,rr(o,-38.7,1.3,77.4,164.4,6.7,-6.25,1.7))
    b,_=o.cut(b,rr(o,-38.7,1.3,77.4,164.4,6.7,5.45,.8))
    b,_=o.cut(b,rr(o,-37.5,2.5,75,162,5.5,-4.55+plate,10-plate))
    cuts=[]
    for x in(-7.5,7.5): cuts+=bx(o,x-4.7,x+4.7,-1.75,1.75,-1,3)
    cuts+=bx(o,37,41,-1.8,1.8,95.2,112.8)+bx(o,37,41,-1.8,1.8,116.2,139.8)+(bx(o,-12.5,2.5,-5,-3,104.,105.) if V16 else bx(o,-12.5,2.5,-5,-3,91.6,92.6) if NEW else bx(o,-12.5,2.5,-5,-3,19.6,20.6))
    cuts+=(bx(o,-41,-37,-1.2,1.2,104.7,113.3) if V16 else bx(o,-41,-37,-1.2,1.2,103.2,111.8) if NEW else bx(o,37,41,-1.2,1.2,43.7,52.3))+bx(o,-23,-11,4.7,7,-1,1.95)
    b,_=o.cut(b,cuts)
    if split:
        reg=[]
        for z0,z1 in((148.25,168.),(-1.,ZL+.75)):
            q=rr(o,-37.5,2.5,75,162,5.5,-7,14); q,_=o.cut(q,rr(o,-37.5+ring,2.5+ring,75-2*ring,162-2*ring,5.5-ring,-7,14))
            q,_=o.intersect(q,bx(o,-41,41,-8,8,z0,z1)); reg+=q
        for z in(149,ZL):
            for a,c in((37.4,41),(-41,-37.4)): reg+=bx(o,a,c,-7,7,z-gap/2,z+gap/2)
        shape=o.copy(b)
        ins,_=o.intersect(shape,reg,removeTool=False); b,_=o.cut(b,reg)
        if rib:
            for (x0,x1,y0,y1,z0,z1,m) in rib: 
                ins+= [] if m!='pl' else bx(o,x0,x1,y0,y1,z0,z1)
        ss=[]
        if rib:
            for (x0,x1,y0,y1,z0,z1,m) in rib:
                if m=='ss': ss+=bx(o,x0,x1,y0,y1,z0,z1)
        if extra: b,ins,ss=extra(o,b,ins,ss)
        nb,ni=len(b),len(ins)
        out,mp=o.fragment(b,ins+ss)
    else: out,mp,nb,ni=b,[b],1,0
    o.synchronize()
    tag={}
    for i,m in enumerate(mp):
        for d,t in m:
            if d==3: tag[t]=max(tag.get(t,0),0 if i<nb else 1 if i<nb+ni else 2)
    f=gmsh.model.mesh.field
    fs=[]
    for z0,z1 in((143,155),(ZL-6,ZL+6)):
        for x0,x1 in((33,41),(-41,-33)):
            k=f.add("Box");f.setNumber(k,"VIn",lf);f.setNumber(k,"VOut",lc);f.setNumber(k,"XMin",x0);f.setNumber(k,"XMax",x1);f.setNumber(k,"YMin",-7);f.setNumber(k,"YMax",7);f.setNumber(k,"ZMin",z0);f.setNumber(k,"ZMax",z1);f.setNumber(k,"Thickness",5);fs.append(k)
    if os.environ.get('GP'):
        k=f.add("Box")
        for n_,v_ in dict(VIn=float(os.environ['GP']),VOut=lc,XMin=-15,XMax=15,YMin=-4.8,YMax=-1,ZMin=1,ZMax=8,Thickness=4).items(): f.setNumber(k,n_,v_)
        fs.append(k)
    k=f.add("Min");f.setNumbers(k,"FieldsList",fs);f.setAsBackgroundMesh(k)
    gmsh.option.setNumber("Mesh.MeshSizeExtendFromBoundary",0);gmsh.option.setNumber("Mesh.Algorithm3D",10)
    gmsh.model.mesh.generate(3);gmsh.model.mesh.setOrder(2)
    nt,xyz,_=gmsh.model.mesh.getNodes();X=xyz.reshape(-1,3);mx=np.zeros(int(nt.max())+1,int);mx[nt.astype(int)]=np.arange(len(nt))
    T=[];M=[]
    for t,m in tag.items():
        ty,_,en=gmsh.model.mesh.getElements(3,t)
        for a,e in zip(ty,en):
            if a==11: e=mx[e.astype(int)].reshape(-1,10);T.append(e);M.append(np.full(len(e),m))
    T=np.concatenate(T);M=np.concatenate(M);u,inv=np.unique(T,return_inverse=True)
    return X[u],inv.reshape(T.shape),M
a_=.5854101966;b_=.1381966011
GP=np.array([[b_,b_,b_],[a_,b_,b_],[b_,a_,b_],[b_,b_,a_]])
def sh(p):
    r,s,t=p;l=np.array([1-r-s-t,r,s,t]);dl=np.array([[-1,-1,-1],[1,0,0],[0,1,0],[0,0,1.]])
    ed=[(0,1),(1,2),(0,2),(0,3),(2,3),(1,3)]
    N=np.r_[l*(2*l-1),[4*l[i]*l[j] for i,j in ed]]
    d=np.vstack([(4*l[:,None]-1)*dl]+[4*(l[i]*dl[j]+l[j]*dl[i]) for i,j in ed]);return N,d
def bmat(X,T,p):
    N,d=sh(p);J=np.einsum('na,enb->eab',d,X[T]);det=np.linalg.det(J);g=np.einsum('na,eba->enb',d,np.linalg.inv(J))
    B=np.zeros((len(T),6,30));i=np.arange(10)*3
    B[:,0,i]=g[:,:,0];B[:,1,i+1]=g[:,:,1];B[:,2,i+2]=g[:,:,2]
    B[:,3,i]=g[:,:,1];B[:,3,i+1]=g[:,:,0];B[:,4,i+1]=g[:,:,2];B[:,4,i+2]=g[:,:,1];B[:,5,i]=g[:,:,2];B[:,5,i+2]=g[:,:,0]
    return N,abs(det),B
def Dm(E,n):
    l=E*n/(1+n)/(1-2*n);g=E/2/(1+n);D=np.zeros((6,6));D[:3,:3]=l;D[range(3),range(3)]+=2*g;D[range(3,6),range(3,6)]=g;return D
class FE:
    def __init__(s,X,T,M):
        s.X,s.T,s.M=X,T,M;ms=[MAT[k] for k in('al','pl','ss')];s.D=np.array([Dm(*m[:2]) for m in ms])[M];rho=np.array([m[2] for m in ms])[M]
        K=np.zeros((len(T),30,30));s.nm=np.zeros(len(X));s.vol=np.zeros(len(T))
        for p in GP:
            N,det,B=bmat(X,T,p);w=det/24;K+=np.einsum('eia,eij,ejb,e->eab',B,s.D,B,w,optimize=True);s.vol+=w
        # masa węzłowa: tylko węzły pośrednie (dodatnia)
        for j in range(4,10): np.add.at(s.nm,T[:,j],s.vol*rho/6)
        dof=(T[:,:,None]*3+np.arange(3)).reshape(len(T),30);s.n=3*len(X)
        s.K=sp.csr_matrix((K.ravel(),(np.repeat(dof,30,1).ravel(),np.tile(dof,30).ravel())),shape=(s.n,s.n));s.dof=dof
    def solve(s,F,fix):
        fr=np.ones(s.n,bool);fr[fix]=False;i=np.where(fr)[0];A=s.K[i][:,i].tocsr();A.sort_indices()
        U=np.zeros((s.n,)+F.shape[1:]);ps=PyPardisoSolver();U[i]=ps.solve(A,F[i]);ps.free_memory(everything=True);return U
    def stress(s,u):
        S=np.zeros((len(s.T),6))
        for p in GP: S+=np.einsum('eij,ejk,ek->ei',s.D,bmat(s.X,s.T,p)[2],u[s.dof],optimize=True)/4
        return S
def vm(S): return np.sqrt(.5*((S[:,0]-S[:,1])**2+(S[:,1]-S[:,2])**2+(S[:,2]-S[:,0])**2)+3*(S[:,3:]**2).sum(1))
def p1(S):
    A=np.zeros((len(S),3,3));A[:,0,0],A[:,1,1],A[:,2,2]=S[:,:3].T;A[:,0,1]=A[:,1,0]=S[:,3];A[:,1,2]=A[:,2,1]=S[:,4];A[:,0,2]=A[:,2,0]=S[:,5];return np.linalg.eigvalsh(A)[:,2]
def aw(X,T,k):
    # równomierny nacisk: waga węzła = pole ścianek czworościanów leżących w całości w wybranej powierzchni
    on=np.zeros(len(X),bool);on[k]=True;w=np.zeros(len(X))
    for c,m in(((0,1,2),(4,5,6)),((0,1,3),(4,9,7)),((0,2,3),(6,8,7)),((1,2,3),(5,8,9))):
        q=T[on[T[:,c]].all(1)];a=np.linalg.norm(np.cross(X[q[:,c[1]]]-X[q[:,c[0]]],X[q[:,c[2]]]-X[q[:,c[0]]]),axis=1)/2
        for j in m: np.add.at(w,q[:,j],a/3)
    return w[k]
def run(fe,name=''):
    X,T,M=fe.X,fe.T,fe.M;F=np.zeros((fe.n,1))
    # 3-punktowe zginanie 250 N, podpory przy końcach, ekranem w dół
    sup=np.where((abs(X[:,1]+6.25)<.01)&((abs(X[:,2]-10)<1)|(abs(X[:,2]-157)<1)))[0]
    ld=np.where((abs(X[:,1]-6.25)<.01)&(abs(X[:,2]-83.5)<4))[0];F[ld*3+1,0]=-250/len(ld)
    L=sup[X[sup,0]<0]
    fix=np.r_[sup*3+1,sup[:1]*3,sup[:1]*3+2,L[-1:]*3+2,[sup[np.argmax(X[sup,2])]*3]]
    U=fe.solve(F,np.unique(fix))[:,0];res={}
    ce=X[T[:,:4]].mean(1);far=(abs(ce[:,2]-83.5)>6)&(abs(ce[:,2]-10)>3)&(abs(ce[:,2]-157)>3)
    rep(fe,U,'zginanie 250 N',far,name,-U[ld*3+1].mean())
    # upadek: siła jednostkowa 1000 N, bezwładność całego telefonu 0,342 kg
    mt=MASS*1e-3
    pl=(X[:,1]>-4.6)&(X[:,1]<-3.7)&(abs(X[:,0])<35)&(X[:,2]>4)&(X[:,2]<163)
    nm=fe.nm.copy();nm[pl]+=(mt-nm.sum())/pl.sum();cg=(nm[:,None]*X).sum(0)/mt
    r=X-cg;I=np.einsum('n,nab->ab',nm,np.einsum('nk,nk->n',r,r)[:,None,None]*np.eye(3)-np.einsum('na,nb->nab',r,r))
    s2=2**-.5;c=8-8*s2
    cases=[('róg dolny',lambda:np.linalg.norm(X-[40-c,0,c],axis=1),[-s2,0,s2]),('róg górny',lambda:np.linalg.norm(X-[40-c,0,167-c],axis=1),[-s2,0,-s2]),('krawędź boczna',lambda:np.linalg.norm(X-[40,-4,83.5],axis=1),[-1,0,0]),('lewa krawędź',lambda:np.linalg.norm(X-[-40,-4,107.5],axis=1),[1,0,0]),('róg dolny lewy',lambda:np.linalg.norm(X-[-40+c,0,c],axis=1),[s2,0,s2]),('krawędź dolna',lambda:np.linalg.norm(X-[0,-4,0],axis=1),[0,0,1]),('dolna krawędź przez etui',lambda:np.where((X[:,2]<.02)&(abs(X[:,0])>27),0.,99.),[0,0,1]),('dolna krawędź przez pełne etui',lambda:np.where((X[:,2]<.02)&~((abs(abs(X[:,0])-7.5)<6.6)&(abs(X[:,1])<3.7))&~((X[:,0]>15.4)&(X[:,0]<29)&(abs(X[:,1])<1.6)),0.,99.),[0,0,1]),('bok przez nowe etui',lambda:np.where((X[:,0]>39.98)&(abs(X[:,2]-83.5)<75)&~((abs(X[:,2]-103.8)<9.8)&(abs(X[:,1])<4)),0.,99.),[-1,0,0]),('bok przez etui, sam środek',lambda:np.where((X[:,0]>39.98)&(X[:,2]>24)&(X[:,2]<136)&~((abs(X[:,2]-103.8)<9.8)&(abs(X[:,1])<4)),0.,99.),[-1,0,0]),('bok przez etui, same końce',lambda:np.where((X[:,0]>39.98)&((X[:,2]<ZE)|(X[:,2]>167-ZE)),0.,99.),[-1,0,0]),('lewy bok przez etui, sam środek',lambda:np.where((X[:,0]<-39.98)&(X[:,2]>24)&(X[:,2]<136)&~((abs(X[:,2]-109)<8)&(abs(X[:,1])<4)),0.,99.),[1,0,0]),('prawy bok razem',lambda:(lambda S:np.where((S*X[:,0]>39.98)&(abs(X[:,2]-83.5)<83.5-2)&~((X[:,2]>ZE)&(X[:,2]<24))&~((X[:,2]>136)&(X[:,2]<167-ZE))&~((abs(X[:,2]-(103.8 if S>0 else 109))<(9.8 if S>0 else 8))&(abs(X[:,1])<4)),0.,99.))(1),[-1,0,0]),('lewy bok razem',lambda:(lambda S:np.where((S*X[:,0]>39.98)&(abs(X[:,2]-83.5)<83.5-2)&~((X[:,2]>ZE)&(X[:,2]<24))&~((X[:,2]>136)&(X[:,2]<167-ZE))&~((abs(X[:,2]-(103.8 if S>0 else 109))<(9.8 if S>0 else 8))&(abs(X[:,1])<4)),0.,99.))(-1),[1,0,0]),('róg dolny przez etui',lambda:np.where((np.hypot(X[:,0]-32,X[:,2]-8)>7.95)&(X[:,0]-X[:,2]>32.6-2)&(X[:,0]>32)&(X[:,2]<8),0.,99.),[-s2,0,s2])]
    F=np.zeros((fe.n,len(cases)));sel=[]
    for j,(n,dist,d) in enumerate(cases):
        d=np.array(d,float);dd=dist();k=np.where(dd<4)[0]
        surf=((X[k]-X[k].mean(0))@d); k=k[surf<surf.min()+(1.2 if 'etui' not in n and 'razem' not in n else 3)];sel.append((k,d));f=np.zeros_like(X);wg=np.ones(len(k)) if 'etui' not in n and 'razem' not in n else aw(X,T,k);k=k[wg>0];wg=wg[wg>0]
        if 'razem' in n:
            en=(X[k,2]<ZE)|(X[k,2]>167-ZE); wg[en]*=float(os.environ.get('WE','.5'))/wg[en].sum(); wg[~en]*=(1-float(os.environ.get('WE','.5')))/wg[~en].sum()
        sel[-1]=(k,d);f[k]=1000*d*(wg/wg.sum())[:,None]
        tq=np.cross(r,f).sum(0);al=np.linalg.solve(I,tq);f-=nm[:,None]*(1000*d/mt+np.cross(al,r));F[:,j]=f.ravel()
    i0=np.argmin(np.linalg.norm(X-[-30,-3.75,40],axis=1));i1=np.argmin(np.linalg.norm(X-[30,-3.75,40],axis=1));i2=np.argmin(np.linalg.norm(X-[0,-3.75,130],axis=1))
    U=fe.solve(F,[i0*3,i0*3+1,i0*3+2,i1*3+1,i1*3+2,i2*3+1])
    for j,(n,_,d) in enumerate(cases):
        k,dv=sel[j];um=U[:,j].reshape(-1,3)
        # ruch bryły sztywnej względem środka masy
        ub=(nm[:,None]*um).sum(0)/mt;dl=((um[k]-ub)@dv).mean()
        kst=1000/dl;print(f'{name} | {n}: sztywność {kst:.0f} N/mm, siła przy 1 m = {np.sqrt(kst*1e3*MASS)*4.43:.0f} N')
        if 'razem' in n: alu(fe,U[:,j],name,n,9.7)
        if n=='dolna krawędź przez pełne etui': alu(fe,U[:,j],name,n,7.5)
        rep(fe,U[:,j],n+' na 1 kN',np.linalg.norm(ce-X[k].mean(0),axis=1)>(7 if 'etui' not in n and 'razem' not in n else 0),name)
def alu(fe,u,name,lab,F):
    S=fe.stress(u)*F;v=vm(S);i=(fe.M==0)&(v>503);c=fe.X[fe.T[:,:4]].mean(1)
    j=np.where(i)[0]; print(f'{name} | {lab} przy {F:.1f} kN: aluminium powyżej 503 MPa: {fe.vol[i].sum():.1f} mm3 z {fe.vol[fe.M==0].sum():.0f}; max {v[fe.M==0].max():.0f}',[c[q].round(0).tolist()+[int(v[q])] for q in j[np.argsort(-v[j])][:6]])
def ce_z(fe): return fe.X[fe.T[:,:4],2].mean(1)
def rep(fe,u,lab,ok,name,defl=None):
    S=fe.stress(u);v=vm(S);q=p1(S);out=[]
    for m,k in((0,'aluminium'),(1,'tworzywo'),(2,'stal')):
        i=(fe.M==m)&ok
        if i.sum()<10: continue
        def pc(a,f=.0005):
            o=np.argsort(-a);cv=np.cumsum(fe.vol[i][o]);return a[o][np.searchsorted(cv,max(f*cv[-1],.05))]
        w=np.where(i)[0][np.argmax(v[i])];out.append(f'{k}: vM {pc(v[i]):.0f} (max {v[i].max():.0f}), rozc. {pc(q[i]):.0f} @{fe.X[fe.T[w,:4]].mean(0).round(0)}')
    for lab2,c in(('dół',ce_z(fe)<30),('góra',ce_z(fe)>140)):
        i=(fe.M==1)&ok&c
        o=np.argsort(-v[i]);cv=np.cumsum(fe.vol[i][o]);out.append(f'tworzywo {lab2} vM {v[i][o][np.searchsorted(cv,.5)]:.1f} @{fe.X[fe.T[np.where(i)[0][o[np.searchsorted(cv,.5)]],:4]].mean(0).round(1)}')
    if __import__('os').environ.get('KR'):
        import re as _r
        key=[q for q in out if 'tworzywo dół' in q or 'tworzywo góra' in q or q.startswith('alum')]; print(f'{name} | {lab}: '+' ; '.join(key),flush=True); return
    print(f'{name} | {lab}'+(f', ugięcie {defl:.2f} mm' if defl is not None else '')+': '+' ; '.join(out),flush=True)
