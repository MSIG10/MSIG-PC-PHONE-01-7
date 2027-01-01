# 3D tunel doku z podpórkami telefonu: siatka prostokątna z wyciętymi częściami -> OpenFOAM (k-omega SST), plecki i radiator cieplejsze od powietrza
# Przypadki: bez (pusty tunel), stare (jedno żebro 2 mm pośrodku), nowe (dwie podpórki z oknami i belka)
# Najpierw utwórz przypadek t0 skryptem ../radiator/case.py
import numpy as np,os,sys,shutil,subprocess,re,math
TD,TE=22,26; Q=20/3600; FS=.15
rl=lambda a,n: a+12*(n+TD+1)/(TD+.6); S,C=math.sin(math.radians(20)),math.cos(math.radians(20))
vn=lambda y,z: ((y+22)*S+(z-21.36)*C, -(y+22)*C+(z-21.36)*S)
RA,RP,RF,RB,RR=(16,42,68),5,5,TD-3,TD+5
NEW=[(-3,-.4),(85,-.4),(rl(RA[-1]+RP,-RB),-RB),(106,-RB),(112,-TD-1),(112,-RR),(28,-RR),(20,-TD-1),vn(4,17.5),vn(-24,17.5)]
WIN=[[vn(-18.6,10),vn(-1.2,10),vn(-1.2,24),(rl(RA[0],-RB),-RB),(rl(RA[0],-.4-RF),-.4-RF),(3,-.4-RF)]]
WIN+=[[(rl(a+RP,-.4-RF),-.4-RF),(rl(b,-.4-RF),-.4-RF),(rl(b,-RB),-RB),(rl(a+RP,-RB),-RB)] for a,b in zip(RA,RA[1:])]
BAR=[(79.8,-.4),(85.7,-.4),(85.7,-3),(82.2,-3)]; OLD=[(14,-23),(26,-.4),(85,-.4),(85,-23)]
def inp(P,x,y):
    P=np.array(P); r=np.zeros(x.shape,bool)
    for (x1,y1),(x2,y2) in zip(P,np.roll(P,-1,0)):
        k=(y1>y)!=(y2>y); r^=k&(x<(x2-x1)*(y-y1)/((y2-y1) or 1e-12)+x1)
    return r
def edges(b,h):
    b=sorted(b); o=[b[0]]
    for a,c in zip(b,b[1:]): n=max(1,math.ceil((c-a)/h-1e-6)); o+=list(a+(c-a)*np.arange(1,n+1)/n)
    return np.array(o)
def wbryle(f,wysrodkowany,X,V,N):
    import trimesh
    m=trimesh.load(f); P=m.vertices.copy()
    if wysrodkowany: b=m.bounds; P+=np.array([0,20,0])-np.array([b.mean(0)[0],b.mean(0)[1],b[0][2]])
    T=np.stack([P[:,0],(P[:,1]+22)*S+(P[:,2]-21.36)*C,-(P[:,1]+22)*C+(P[:,2]-21.36)*S],1)[m.faces]; I=np.zeros((len(X),len(V),len(N)),bool)
    lo,hi=T[...,1:].min(1),T[...,1:].max(1); e=1.3e-4
    for j,v in enumerate(V):
        k0=(lo[:,0]<=v+e)&(hi[:,0]>=v+e); t0=T[k0]; l,h=lo[k0],hi[k0]
        for k,n in enumerate(N):
            q=t0[(l[:,1]<=n+e)&(h[:,1]>=n+e)]
            if not len(q): continue
            a,b,c=q[:,0],q[:,1],q[:,2]; p=np.array([v+e,n+e]); cr=lambda u,w:(w[:,1]-u[:,1])*(p[1]-u[:,2])-(w[:,2]-u[:,2])*(p[0]-u[:,1])
            d1,d2,d3=cr(a,b),cr(b,c),cr(c,a); z=((d1>0)&(d2>0)&(d3>0))|((d1<0)&(d2<0)&(d3<0)); q=q[z]
            if not len(q): continue
            w=np.stack([d2[z],d3[z],d1[z]],1); w/=w.sum(1)[:,None]; xs=np.sort((w*q[:,:,0]).sum(1)); I[:,j,k]=(np.searchsorted(xs,X)%2)==1
    return I
def build(nm,case,H):
    for k in('system','constant','0'): os.makedirs(f'{nm}/{k}',exist_ok=True)
    p=[.5,1,3.8,5.4,6.3,7.3,12.2,13.1,14.1,15.4,19.9,20.9,22.2,23.8,26.7,27.7,31.4,33,33.5,34.5,36.5]
    x=edges([0]+p+[-q for q in p],1.6*H); v=edges([-2,29.5,80,82.6,85,85.7,106.5,136,140],1.5*H); n=edges([0,-.4,-.9,-1.9,-3,-5.4,-16.8,-19,-22,-24,-27,-29],1.25*H)[::-1]; n=-np.sort(-n)
    X,V,N=[(a[1:]+a[:-1])/2 for a in(x,v,n)]; XX,VV,NN=np.meshgrid(X,V,N,indexing='ij')
    sol=(NN<-TD)&((XX**2+(VV-68)**2>38.5**2)) # pierścień przed wentylatorem
    sink=((NN>-3)&(NN<0)&(VV>85.7)&(VV<136))
    for i in range(11): sink|=(abs(XX-(i-5)*6.8)<.5)&(VV>85.7)&(VV<136)&(NN>-16.8)
    for i in range(8): sol|=(abs(XX-(i-3.5)*9.2)<.8)&(NN<-TD)&(NN>-TD-2)
    if case=='stare': sol|=(abs(XX)<1)&inp(OLD,VV,NN)
    if case=='nowe':
        w=inp(NEW,VV,NN)
        for q in WIN: w&=~inp(q,VV,NN)
        sol|=(abs(abs(XX)-13.8)<1.6)&w; sol|=inp(BAR,VV,NN)
    if case=='bryla': # wprost z plików STL gotowych części, a nie z założeń
        sol=wbryle(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','korpus-doku.stl'),True,X,V,N); sink=wbryle('sink.stl',False,X,V,N)&~sol; 
        sol|=(NN>-.3)&~sink&(VV>85.7)&(VV<136.3) # szczelina nad radiatorem, zamknięta przez podkładkę i plecki
    fl=~(sol|sink)
    if case=='bryla':
        from scipy.ndimage import label
        q,_=label(fl); fl=q==q[np.argmin(abs(X-5)),np.argmin(abs(V-60)),np.argmin(abs(N+12))]   # tylko tunel, bez zamkniętych komór obok
        fl&=~((NN<-TD)&(VV<29)); q,_=label(fl); fl=q==q[np.argmin(abs(X-5)),np.argmin(abs(V-60)),np.argmin(abs(N+12))]
    ni,nj,nk=fl.shape; print('wolny przekrój otworu przy kratce %.0f mm2, tunelu przy belce %.0f mm2'%(((fl[:,:,np.argmin(abs(N+23))]&((V>28)&(V<107)))*np.outer(np.diff(x),np.diff(v))).sum(),(fl[:,np.argmin(abs(V-83.5)),:]*np.outer(np.diff(x),-np.diff(n))).sum()),flush=True)
    G=np.stack(np.meshgrid(x,v,n,indexing='ij'),-1); D=np.interp(G[...,1],[107,140],[TD,TE])/TD; G[...,2]=np.where((G[...,2]>=-TD)&(case!='bryla'),G[...,2]*D,G[...,2])
    pid=lambda i,j,k:(i*(nj+1)+j)*(nk+1)+k
    cid=-np.ones(fl.shape,int); cid[fl]=np.arange(fl.sum())
    own,nei,F=[],[],[]; B={k:([],[]) for k in('inlet','bottom','outlet','phone','sink','rear')}
    I,J,K=np.meshgrid(np.arange(ni+1),np.arange(nj+1),np.arange(nk+1),indexing='ij')
    for ax in range(3):
        sh=list(fl.shape); sh[ax]+=1; a=-np.ones(sh,int); b=a.copy(); kd=np.zeros(sh,int)
        sl=[slice(None)]*3; s2=sl[:]; s2[ax]=slice(1,None); a[tuple(s2)]=cid; s1=sl[:]; s1[ax]=slice(0,-1); b[tuple(s1)]=cid
        ka=np.zeros(sh,bool); kb=ka.copy(); ka[tuple(s2)]=sink; kb[tuple(s1)]=sink; sk=ka|kb
        i,j,k=[q[tuple(slice(0,m) for m in sh)] for q in(I,J,K)]
        e={0:((0,0,0),(0,1,0),(0,1,1),(0,0,1)),1:((0,0,0),(0,0,1),(1,0,1),(1,0,0)),2:((0,0,0),(1,0,0),(1,1,0),(0,1,0))}[ax] # normalna w stronę rosnącego indeksu
        f=np.stack([pid(i+p,j+q,k+r) for p,q,r in e],-1)
        m=(a>=0)&(b>=0); own.append(a[m]); nei.append(b[m]); F.append(f[m])
        for m,o,fl_ in(((a>=0)&(b<0),a,False),((b>=0)&(a<0),b,True)):
            # a = komórka przed ścianą, normalna na zewnątrz zgodna z osią; b = komórka za ścianą, trzeba odwrócić
            idx=np.argwhere(m); ff=f[m]; ff=ff[:,::-1] if fl_ else ff; oo=o[m]; ss=sk[m]
            t=idx[:,ax]; nm_=np.full(len(t),'rear',object); nm_[ss]='sink'
            if ax==1: nm_[t==0]='bottom'; nm_[t==nj]='outlet'
            if ax==2:
                nm_[(t==0)&~ss]='phone'; r=np.hypot(X[idx[:,0]],V[idx[:,1]]-68); nm_[(t==nk)&(r>15)&(r<38.6)]='inlet'
            for q in B: B[q][0].append(oo[nm_==q]); B[q][1].append(ff[nm_==q])
    # n maleje z indeksem, więc układ (x,v,n) jest lewoskrętny: wszystkie ściany odwracamy
    own=np.concatenate(own);nei=np.concatenate(nei);F=np.concatenate(F)[:,::-1]; o=np.lexsort((nei,own)); own,nei,F=own[o],nei[o],F[o]
    os.makedirs(nm+'/constant/polyMesh',exist_ok=True); s=len(F); bt='';ffs=[F];ows=[own]
    for q,(oo,ff) in B.items():
        oo=np.concatenate(oo);ff=np.concatenate(ff)[:,::-1]; bt+=f"{q}{{type {'patch' if q in('inlet','bottom','outlet') else 'wall'};nFaces {len(oo)};startFace {s};}}\n"; s+=len(oo); ffs.append(ff);ows.append(oo)
    F=np.concatenate(ffs);own=np.concatenate(ows); pts=G.reshape(-1,3)/1e3
    u=np.unique(F); mp=np.zeros(len(pts),int); mp[u]=np.arange(len(u)); F=mp[F]; pts=pts[u]
    hd=lambda c,o,e='':'FoamFile{version 2.0;format ascii;class %s;%sobject %s;}\n'%(c,e,o)
    note=f'note "nPoints:{len(pts)} nCells:{fl.sum()} nFaces:{len(F)} nInternalFaces:{len(nei)}";'
    P=nm+'/constant/polyMesh/'
    open(P+'points','w').write(hd('vectorField','points')+f'{len(pts)}\n(\n'+'\n'.join('(%.7g %.7g %.7g)'%tuple(q) for q in pts)+'\n)\n')
    open(P+'faces','w').write(hd('faceList','faces')+f'{len(F)}\n(\n'+'\n'.join('4(%d %d %d %d)'%tuple(q) for q in F)+'\n)\n')
    open(P+'owner','w').write(hd('labelList','owner',note)+f'{len(own)}\n(\n'+'\n'.join(map(str,own))+'\n)\n'); open(P+'neighbour','w').write(hd('labelList','neighbour',note)+f'{len(nei)}\n(\n'+'\n'.join(map(str,nei))+'\n)\n')
    open(P+'boundary','w').write(hd('polyBoundaryMesh','boundary')+'6\n(\n'+bt+')\n')
    # warunki brzegowe
    fi=B['inlet'][1]; fi=np.concatenate(fi); g0=G.reshape(-1,3); c=g0[fi].mean(1); area=np.linalg.norm(np.cross(g0[fi[:,2]]-g0[fi[:,0]],g0[fi[:,3]]-g0[fi[:,1]]),axis=1)/2/1e6
    U0=Q/area.sum(); r=np.hypot(c[:,0],c[:,1]-68); sw=.45*U0; uv=np.stack([-sw*(c[:,1]-68)/r,sw*c[:,0]/r,np.full(len(r),U0)],1)
    fb=np.concatenate(B['bottom'][1]); ab=np.linalg.norm(np.cross(g0[fb[:,2]]-g0[fb[:,0]],g0[fb[:,3]]-g0[fb[:,1]]),axis=1).sum()/2/1e6; Ub=FS*Q/ab
    W=('phone','sink','rear'); k0=1.5*(.1*U0)**2; om=math.sqrt(k0)/(.09**.25*.004)
    def w(q,cl,d,i,bc): open(f'{nm}/0/{q}','w').write(hd(cl,q)+f'dimensions {d};internalField uniform {i};boundaryField{{'+''.join(f'{a}{{{b}}}' for a,b in bc.items())+'}')
    zg='type zeroGradient;'; io='type inletOutlet;inletValue uniform %g;value uniform %g;'
    w('U','volVectorField','[0 1 -1 0 0 0 0]','(0 0 0)',{'inlet':'type fixedValue;value nonuniform List<vector> %d(%s);'%(len(uv),' '.join('(%.4g %.4g %.4g)'%tuple(q) for q in uv)),'bottom':f'type fixedValue;value uniform (0 {-Ub:.5g} 0);','outlet':'type pressureInletOutletVelocity;value uniform (0 0 0);',**{a:'type noSlip;' for a in W}})
    for q in('p','p_rgh'): w(q,'volScalarField','[0 2 -2 0 0 0 0]','0',{'inlet':zg,'bottom':zg,'outlet':'type fixedValue;value uniform 0;',**{a:zg for a in W}})
    w('k','volScalarField','[0 2 -2 0 0 0 0]','%.4g'%k0,{'inlet':'type fixedValue;value uniform %.4g;'%k0,'bottom':zg,'outlet':io%(1e-4,1e-4),**{a:'type kqRWallFunction;value uniform %.4g;'%k0 for a in W}})
    w('omega','volScalarField','[0 0 -1 0 0 0 0]','%.4g'%om,{'inlet':'type fixedValue;value uniform %.4g;'%om,'bottom':zg,'outlet':io%(10,10),**{a:'type omegaWallFunction;value uniform %.4g;'%om for a in W}})
    w('nut','volScalarField','[0 2 -1 0 0 0 0]','0',{**{a:'type calculated;value uniform 0;' for a in('inlet','bottom','outlet')},**{a:'type nutUSpaldingWallFunction;value uniform 0;' for a in W}})
    w('T','volScalarField','[0 0 0 1 0 0 0]','0',{'inlet':'type fixedValue;value uniform 0;','bottom':zg,'outlet':io%(0,0),'phone':'type fixedValue;value uniform 1;','sink':'type fixedValue;value uniform 1;','rear':zg})
    w('alphat','volScalarField','[0 2 -1 0 0 0 0]','0',{**{a:'type calculated;value uniform 0;' for a in('inlet','bottom','outlet')},**{a:'type alphatJayatillekeWallFunction;Prt 0.85;value uniform 0;' for a in W}})
    for q in('constant/g','constant/transportProperties','constant/turbulenceProperties','system/fvSchemes','system/fvSolution'): shutil.copy(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','radiator','t0')+os.sep+q,nm+'/'+q)
    t=open(nm+'/system/fvSchemes').read().replace('div(phi,U) bounded Gauss linearUpwind grad(U)','div(phi,U) bounded Gauss linearUpwind grad(U)'); open(nm+'/system/fvSchemes','w').write(t)
    t=open(nm+'/system/fvSolution').read().replace('nNonOrthogonalCorrectors 1','nNonOrthogonalCorrectors 0'); open(nm+'/system/fvSolution','w').write(t)
    fo=lambda a,f,p,o: f'{a}{{type surfaceFieldValue;libs (fieldFunctionObjects);writeControl timeStep;writeInterval 20;writeFields false;log false;regionType patch;name {p};operation {o};fields ({f});}}'
    open(nm+'/system/controlDict','w').write(hd('dictionary','controlDict')+f'application buoyantBoussinesqSimpleFoam;startFrom startTime;startTime 0;stopAt endTime;endTime {IT};deltaT 1;writeControl timeStep;writeInterval {IT};purgeWrite 1;writeFormat ascii;writePrecision 7;runTimeModifiable false;functions{{'+fo('pin','p_rgh','inlet','areaAverage')+fo('tout','T','outlet','weightedAreaAverage').replace('operation weightedAreaAverage','operation weightedAverage;weightField phi')+fo('tbot','T','bottom','weightedAreaAverage').replace('operation weightedAreaAverage','operation weightedAverage;weightField phi')+'}')
    print(nm,'komórki',int(fl.sum()),'U wlotu %.2f m/s'%U0,flush=True)
OF=['/opt/mm/bin/micromamba','run','-r','/opt/mm/root','-n','of']
def last(nm,f):
    p=f'{nm}/postProcessing/{f}/0/surfaceFieldValue.dat'; l=[q for q in open(p) if q[0]!='#']; return [float(q.split()[1]) for q in l]
if __name__=='__main__':
    case=sys.argv[1]; H=float(sys.argv[2]); IT=int(sys.argv[3]); nm=f'{case}_{H:g}'; os.makedirs('tunel3d',exist_ok=True); os.chdir('tunel3d'); shutil.rmtree(nm,ignore_errors=True); build(nm,case,H)
    with open(nm+'/log','w') as f:
        subprocess.run(OF+['checkMesh'],cwd=nm,stdout=f,stderr=f); subprocess.run(OF+['buoyantBoussinesqSimpleFoam'],cwd=nm,stdout=f,stderr=f)
    p=last(nm,'pin');t=last(nm,'tout');b=last(nm,'tbot')
    print(nm,'ciśnienie na wentylatorze %.2f Pa (wcześniej %.2f)'%(1.17*p[-1],1.17*p[-4]),'ciepło odebrane: tunel %.4f (%.4f), elektronika %.4f'%(t[-1]*(1-FS),t[-4]*(1-FS),b[-1]*FS),flush=True)
