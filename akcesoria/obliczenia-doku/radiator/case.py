# 2D przekrój tunelu doku: siatka strukturalna -> OpenFOAM (simpleFoam, k-omega SST), plecki telefonu T=1, wlot T=0
import math,os,sys,subprocess,numpy as np
S,C=math.sin(math.radians(20)),math.cos(math.radians(20))
def pt(v,n): return np.array([-24+v*S-n*C, 58+v*C+n*S])
def sm(x): x=min(max(x,0),1); return x*x*(3-2*x)
def base(v): return 18+6*(v-46)/94 if v>46 else 18.
def prof(t,v0=78,v1=104,v2=132,vend=140,te=None):
    # zwężenie do t między v1 a v2, potem łagodne rozszerzenie do te
    def d(v):
        b=base(v)
        if t is None: return b
        if v<v1: return b+(t-b)*sm((v-v0)/(v1-v0))
        if v<v2: return t
        return t+((te or t+2)-t)*(v-v2)/(vend-v2)
    return d
def grade(n,r): # obustronne zagęszczenie przy ścianach, funkcja tanh
    x=np.linspace(-1,1,n+1); return (np.tanh(r*x)/math.tanh(r)+1)/2
def build(name,d,Q,VE=140,nx_f=70,nx_t=190,ny=90,vane=None):
    # vane=(va,na,vb,nb,grubość): łopatka od punktu (va,na) do (vb,nb), n = odległość od plecków
    W=.073; os.makedirs(name+'/system',exist_ok=True); os.makedirs(name+'/constant',exist_ok=True); os.makedirs(name+'/0',exist_ok=True)
    F=[];R=[]
    rear=[np.array([30.,41.]),np.array([30.,44.]),pt(46,-d(46))]
    L1=3;L2=np.linalg.norm(rear[2]-rear[1])
    for i in range(nx_f):
        s=i/nx_f; F.append(pt(-18.1+s*(46+18.1),0)); l=s*(L1+L2)
        R.append(rear[0]+(rear[1]-rear[0])*l/L1 if l<L1 else rear[1]+(rear[2]-rear[1])*(l-L1)/L2)
    vv=np.linspace(46,VE,nx_t+1)
    if vane:
        va,na,vb,nb,th=vane; dens=lambda v: 1+5*math.exp(-((v-va)/3)**2)+5*math.exp(-((v-vb)/3)**2)
        z=np.linspace(46,VE,4001); c=np.concatenate([[0],np.cumsum([dens(x) for x in (z[1:]+z[:-1])/2])]); nx_t=230; vv=np.interp(np.linspace(0,c[-1],nx_t+1),c,z)
        ia=int(np.argmin(abs(vv-va))); ib=int(np.argmin(abs(vv-vb))); vv[ia]=va; vv[ib]=vb
    for i in range(nx_t+1):
        v=vv[i]; F.append(pt(v,0)); R.append(pt(v,-d(v)))
    pts=[];idx={}
    def P(p):
        k=(round(p[0],6),round(p[1],6))
        if k not in idx: idx[k]=len(pts); pts.append(k)
        return idx[k]
    g=grade(ny,2.6)
    if vane:
        n1,n2,n3=56,10,56; ny=n1+n2+n3
        def band(v): # środek pasma i pół grubości
            w=sm((v-60)/(va-60)) if v<va else 1-sm((v-vb)/(VE-vb+8)) if v>vb else 1
            if v<va: c=.5*18*(1-w)+na*w
            elif v>vb: c=(nb+(vb-v)*0)*w+.5*d(VE)*(1-w)
            else: c=na+(nb-na)*(v-va)/(vb-va)
            u=(v-va)/(vb-va); tk=th*(1 if not 0<=u<=1 else .55+.9*math.sqrt(max(u,0)*1.0)*(1-u)**.8+0)
            return c,(.55*th if not 0<=u<=1 else min(tk,th*1.1))/2
        def frac(i):
            if i<nx_f: v=46-46*(1-i/nx_f); W=np.linalg.norm(R[i]-F[i]); c,t=.5*W,.02*W
            else:
                v=vv[i-nx_f]; W=d(v); c,t=band(v)
                if v<60: c,t=(.5*W)*(1-sm((v-46)/14))+c*sm((v-46)/14),.02*W*(1-sm((v-46)/14))+t*sm((v-46)/14)
            a,b=(c-t)/W,(c+t)/W; return np.concatenate([a*grade(n1,2.3),a+(b-a)*np.linspace(0,1,n2+1)[1:],b+(1-b)*grade(n3,2.3)[1:]])
    quads=[]; pat={k:[] for k in('inlet','phone','rear','amb','side','phone2')}
    GG=[frac(i) if vane else g for i in range(len(F))]; g=GG[-1]; G=[[P(F[i]+(R[i]-F[i])*GG[i][j]) for j in range(ny+1)] for i in range(len(F))]
    ni=len(F)-1
    for i in range(ni):
        for j in range(ny):
            if vane and n1<=j<n1+n2 and ia<=i-nx_f<ib: continue
            quads.append((G[i][j],G[i+1][j],G[i+1][j+1],G[i][j+1]))
        if vane and ia<=i-nx_f<ib: pat['rear']+=[(G[i][n1],G[i+1][n1]),(G[i][n1+n2],G[i+1][n1+n2])]
        pat['phone'].append((G[i][0],G[i+1][0])); pat['rear'].append((G[i][ny],G[i+1][ny]))
    if vane: pat['rear']+=[(G[nx_f+k][j],G[nx_f+k][j+1]) for k in(ia,ib) for j in range(n1,n1+n2)]
    for j in range(ny): pat['inlet'].append((G[0][j],G[0][j+1]))
    # otoczenie nad wylotem: telefon do v=167, dalej otwarte
    nu=90; r=1.045; dv0=vv[-1]-vv[-2]; vs=[VE]; h=dv0
    while vs[-1]<VE+170: vs.append(vs[-1]+h); h=min(h*r,8)
    ds=[d(VE)*x for x in g]+[d(VE)+4.6*x for x in np.linspace(0,1,13)[1:]]
    h=4.6/12
    while ds[-1]<190: h=min(h*1.09,8); ds.append(ds[-1]+h)
    H=[[G[ni][j] if (i==0 and j<=ny) else P(pt(vs[i],-ds[j])) for j in range(len(ds))] for i in range(len(vs))]
    for i in range(len(vs)-1):
        for j in range(len(ds)-1): quads.append((H[i][j],H[i+1][j],H[i+1][j+1],H[i][j+1]))
        (pat['phone2'] if vs[i]<167 else pat['side']).append((H[i][0],H[i+1][0])); pat['amb'].append((H[i][-1],H[i+1][-1]))
    for j in range(len(ds)-1):
        pat['amb'].append((H[-1][j],H[-1][j+1]))
        if j>=ny+12: pat['amb'].append((H[0][j],H[0][j+1]))
        elif j>=ny: pat['rear'].append((H[0][j],H[0][j+1]))
    used=sorted({x for q in quads for x in q}); mp={x:i for i,x in enumerate(used)}
    pts=[pts[x] for x in used]; quads=[tuple(mp[x] for x in q) for q in quads]; pat={k:[tuple(mp[x] for x in e) for e in v] for k,v in pat.items()}
    N=len(pts); names=list(pat)+['fb','vol']
    with open(name+'/m.msh','w') as f:
        f.write('$MeshFormat\n2.2 0 8\n$EndMeshFormat\n$PhysicalNames\n%d\n'%len(names)+''.join('%d %d "%s"\n'%(3 if n=='vol' else 2,i+1,n) for i,n in enumerate(names))+'$EndPhysicalNames\n$Nodes\n%d\n'%(2*N))
        for z in(0,1):
            for i,p in enumerate(pts): f.write('%d %.9g %.9g %.9g\n'%(i+1+z*N,p[0]/1e3,p[1]/1e3,z*1e-3))
        el=[]
        for i,n in enumerate(names[:6]):
            for a,b in pat[n]: el.append((3,i+1,(a,b,b+N,a+N)))
        for q in quads: el.append((3,7,q)); el.append((3,7,tuple(x+N for x in q)))
        for q in quads: el.append((5,8,q+tuple(x+N for x in q)))
        f.write('$EndNodes\n$Elements\n%d\n'%len(el)+''.join('%d %d 2 %d %d %s\n'%(k+1,t,g_,g_,' '.join(str(x+1) for x in ns)) for k,(t,g_,ns) in enumerate(el))+'$EndElements\n')
    hd=lambda c,o:'FoamFile{version 2.0;format ascii;class %s;object %s;}\n'%(c,o)
    def w(p,c,t): open(f'{name}/{p}','w').write(hd(c,p.split('/')[-1])+t)
    Lin=.0602; U=Q/(W*Lin); k0=1.5*(.1*U)**2; om=math.sqrt(k0)/(.09**.25*.004)
    amb='amb'; walls=('phone','phone2','rear')
    def fld(n,cl,dim,internal,bc): w('0/'+n,cl,f'dimensions {dim};internalField uniform {internal};boundaryField{{fb{{type empty;}}side{{type slip;}}'.replace('side{type slip;}','side{type %s;}'%('slip' if cl=='volVectorField' else 'zeroGradient'))+''.join(f'{a}{{{b}}}' for a,b in bc.items())+'}')
    fld('U','volVectorField','[0 1 -1 0 0 0 0]','(0 0 0)',{'inlet':f'type fixedValue;value uniform (0 {U:.6g} 0);',amb:'type pressureInletOutletVelocity;value uniform (0 0 0);',**{x:'type noSlip;' for x in walls}})
    fld('p','volScalarField','[0 2 -2 0 0 0 0]','0',{'inlet':'type zeroGradient;',amb:'type totalPressure;p0 uniform 0;value uniform 0;',**{x:'type zeroGradient;' for x in walls}})
    fld('k','volScalarField','[0 2 -2 0 0 0 0]',f'{k0:.4g}',{'inlet':f'type fixedValue;value uniform {k0:.4g};',amb:'type inletOutlet;inletValue uniform 1e-4;value uniform 1e-4;',**{x:'type fixedValue;value uniform 1e-10;' for x in walls}})
    fld('omega','volScalarField','[0 0 -1 0 0 0 0]',f'{om:.4g}',{'inlet':f'type fixedValue;value uniform {om:.4g};',amb:'type inletOutlet;inletValue uniform 10;value uniform 10;',**{x:f'type omegaWallFunction;value uniform {om:.4g};' for x in walls}})
    fld('nut','volScalarField','[0 2 -1 0 0 0 0]','0',{'inlet':'type calculated;value uniform 0;',amb:'type calculated;value uniform 0;',**{x:'type nutLowReWallFunction;value uniform 0;' for x in walls}})
    tv=[]
    for a,b in pat['phone']:
        q=(np.array(pts[a])+np.array(pts[b]))/2-pt(0,0); v=q[0]*S+q[1]*C; tv.append(.4+.6*sm((v-80)/10))
    fld('T','volScalarField','[0 0 0 1 0 0 0]','0',{'inlet':'type fixedValue;value uniform 0;',amb:'type inletOutlet;inletValue uniform 0;value uniform 0;','phone':'type fixedValue;value nonuniform List<scalar> %d(%s);'%(len(tv),' '.join('%.4f'%x for x in tv)),'phone2':'type zeroGradient;','rear':'type zeroGradient;'})
    fld('p_rgh','volScalarField','[0 2 -2 0 0 0 0]','0',{'inlet':'type zeroGradient;',amb:'type totalPressure;p0 uniform 0;value uniform 0;',**{x:'type zeroGradient;' for x in walls}})
    fld('alphat','volScalarField','[0 2 -1 0 0 0 0]','0',{x:'type calculated;value uniform 0;' for x in ('inlet',amb)+walls})
    w('constant/g','uniformDimensionedVectorField','dimensions [0 1 -2 0 0 0 0];value (0 0 0);')
    w('constant/transportProperties','dictionary','transportModel Newtonian;nu 1.6e-5;beta 0;TRef 0;Pr 0.71;Prt 0.85;')
    w('constant/turbulenceProperties','dictionary','simulationType RAS;RAS{RASModel kOmegaSST;turbulence on;printCoeffs off;}')
    w('system/controlDict','dictionary',f'''application buoyantBoussinesqSimpleFoam;startFrom startTime;startTime 0;stopAt endTime;endTime 1800;deltaT 1;writeControl timeStep;writeInterval 1800;purgeWrite 1;writeFormat ascii;writePrecision 8;timePrecision 8;runTimeModifiable false;''')
    w('system/fvSchemes','dictionary','''ddtSchemes{default steadyState;}gradSchemes{default Gauss linear;limited cellLimited Gauss linear 1;grad(U) $limited;grad(k) $limited;grad(omega) $limited;grad(T) $limited;}
divSchemes{default none;div(phi,U) bounded Gauss linearUpwind grad(U);div(phi,k) bounded Gauss limitedLinear 1;div(phi,omega) bounded Gauss limitedLinear 1;div(phi,T) bounded Gauss limitedLinear 1;div((nuEff*dev2(T(grad(U))))) Gauss linear;}
laplacianSchemes{default Gauss linear limited 0.5;}interpolationSchemes{default linear;}snGradSchemes{default limited 0.5;}wallDist{method meshWave;}''')
    w('system/fvSolution','dictionary','''solvers{p_rgh{solver GAMG;smoother GaussSeidel;tolerance 1e-8;relTol 0.05;}"(U|k|omega|T)"{solver PBiCGStab;preconditioner DILU;tolerance 1e-10;relTol 0.05;}}
SIMPLE{pRefCell 0;pRefValue 0;nNonOrthogonalCorrectors 1;residualControl{p_rgh 2e-5;T 1e-6;U 1e-6;"(k|omega)" 1e-6;}}relaxationFactors{fields{p_rgh 0.3;}equations{U 0.7;k 0.5;omega 0.5;T 0.9;}}''')
def run(name):
    env=dict(os.environ); env.pop('WM_PROJECT_DIR',None)
    with open(name+'/log','w') as f:
        subprocess.run(OF+['gmshToFoam','m.msh'],cwd=name,stdout=f,stderr=f,env=env)
        b=open(name+'/constant/polyMesh/boundary').read()
        import re
        for p,t in(('fb','empty'),('phone','wall'),('phone2','wall'),('rear','wall')): b=re.sub(r'(\b%s\s*\{\s*type\s+)patch'%p,r'\g<1>%s'%t,b); b=re.sub(r'(\b%s\s*\{[^}]*?physicalType\s+)patch'%p,r'\g<1>%s'%t,b)
        open(name+'/constant/polyMesh/boundary','w').write(b)
        subprocess.run(OF+['buoyantBoussinesqSimpleFoam'],cwd=name,stdout=f,stderr=f,env=env)
OF=['/opt/mm/bin/micromamba','run','-r','/opt/mm/root','-n','of']
def rd(f):
    t=open(f).read(); i=t.index('internalField'); q=t[i:t.index('boundaryField')]
    b=t[t.index('boundaryField'):]
    return q,b
def arr(q,vec=False):
    a=q.index('(',q.index('List')); b=q.rindex(')'); x=q[a+1:b].replace('(',' ').replace(')',' ')
    z=np.array(x.split(),float); return z.reshape(-1,3) if vec else z
def mesh(n):
    d=n+'/constant/polyMesh/'; import re
    def body(f): t=open(d+f).read(); t=t[t.index('// * * *'):] if '// * * *' in t else t; return t[t.index('(')+1:t.rindex(')')]
    p=np.array(body('points').replace('(',' ').replace(')',' ').split(),float).reshape(-1,3)
    fa=[list(map(int,x.split())) for x in re.findall(r'\d+\(([^)]*)\)',body('faces'))]
    ow=np.array(body('owner').split(),int); b={m[0]:(int(m[2]),int(m[1])) for m in re.findall(r'(\w+)\s*\{[^}]*?nFaces\s+(\d+);\s*startFace\s+(\d+);',open(d+'boundary').read())}
    return p,fa,ow,b
def res(n):
    import glob
    T=max((x for x in os.listdir(n) if x.isdigit()),key=int); p,fa,ow,b=mesh(n)
    nu,Pr=1.6e-5,.71; k=.0262
    t=arr(rd(f'{n}/{T}/T')[0]); pr=arr(rd(f'{n}/{T}/p_rgh')[0]); U=arr(rd(f'{n}/{T}/U')[0],True)
    nc=ow.max()+1; cc=np.zeros((nc,3)); cn=np.zeros(nc)
    f2=b['fb']
    for i in range(f2[0],f2[0]+f2[1]): cc[ow[i]]+=p[fa[i]].mean(0); cn[ow[i]]+=1
    cc/=cn[:,None]; o=pt(0,0)/1e3
    V=[];H=[]
    for i in range(b['phone'][0],sum(b['phone'])):
        m=p[fa[i]].mean(0); c=ow[i]; v=(m[0]-o[0])*S+(m[1]-o[1])*C; dn=abs((cc[c][0]-m[0])*C-(cc[c][1]-m[1])*S); tw=.4+.6*sm((v*1e3-80)/10)
        V.append(v*1e3); H.append(k*(tw-t[c])/dn/tw)
    V,H=np.array(V),np.array(H); q=np.argsort(V)
    i0=b['inlet']; ip=1.17*pr[ow[i0[0]:sum(i0)]].mean()
    return dict(it=int(T),pin=ip,V=V[q],H=H[q],cc=cc,U=U,T=t,mesh=(p,fa,ow,b))
if __name__=='__main__':
    build('t0',prof(None),20.2/3600); run('t0'); a=res('t0'); print(a['it'],a['pin']); 
    for v in range(0,141,10): print(v,round(float(np.interp(v,a['V'],a['H'])),1))
