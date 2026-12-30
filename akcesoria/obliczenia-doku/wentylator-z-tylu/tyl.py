# 2D przekrój doku z wentylatorem z tyłu: siatka strukturalna -> OpenFOAM, plecki telefonu cieplejsze, powietrze z wentylatora prostopadle do plecków
import sys,os,math,numpy as np,pickle
TU=os.path.dirname(os.path.abspath(__file__)); RAD=os.path.join(TU,'..','radiator')+os.sep; sys.path.insert(0,RAD)
import case as K
from case import pt,sm,grade,run,res,S,C
W=.073
def build(name,D,DE,f0,f1,Q,fs,vb=2.,VE=140,ny=100):
    # D: głębokość tunelu przy wentylatorze, DE: u wylotu; wentylator od f0 do f1; Q m3/s; fs: część powietrza w dół, do elektroniki
    for k in('system','constant','0'): os.makedirs(f'{name}/{k}',exist_ok=True)
    d=lambda v: D if v<f1 else D+(DE-D)*(v-f1)/(VE-f1)
    a0,a1=f0+2,f1-2
    # zagęszczenie wzdłuż v przy krawędziach otworu
    dens=lambda v: .8+2.5*math.exp(-((v-a0)/3)**2)+2.5*math.exp(-((v-a1)/3)**2)+.8*math.exp(-((v-vb)/4)**2)+1.*math.exp(-((v-VE)/5)**2)
    z=np.linspace(vb,VE,6001); c=np.concatenate([[0],np.cumsum([dens(x) for x in (z[1:]+z[:-1])/2])]); n=260; vv=np.interp(np.linspace(0,c[-1],n+1),c,z)
    i0=int(np.argmin(abs(vv-a0))); i1=int(np.argmin(abs(vv-a1))); vv[i0]=a0; vv[i1]=a1
    pts=[];idx={}
    def P(p):
        k=(round(p[0],6),round(p[1],6))
        if k not in idx: idx[k]=len(pts); pts.append(k)
        return idx[k]
    g=grade(ny,2.5); G=[[P(pt(v,-d(v)*x)) for x in g] for v in vv]
    pat={k:[] for k in('inlet','phone','rear','amb','side','phone2','bottom')}; quads=[]
    for i in range(n):
        for j in range(ny): quads.append((G[i][j],G[i+1][j],G[i+1][j+1],G[i][j+1]))
        pat['phone'].append((G[i][0],G[i+1][0])); pat['inlet' if i0<=i<i1 else 'rear'].append((G[i][ny],G[i+1][ny]))
    for j in range(ny): pat['bottom'].append((G[0][j],G[0][j+1]))
    dv=vv[-1]-vv[-2]; vs=[VE]; h=dv
    while vs[-1]<VE+170: vs.append(vs[-1]+h); h=min(h*1.045,8)
    ds=[d(VE)*x for x in g]+[d(VE)+4.6*x for x in np.linspace(0,1,13)[1:]]; h=4.6/12
    while ds[-1]<190: h=min(h*1.09,8); ds.append(ds[-1]+h)
    H=[[G[n][j] if (i==0 and j<=ny) else P(pt(vs[i],-ds[j])) for j in range(len(ds))] for i in range(len(vs))]
    for i in range(len(vs)-1):
        for j in range(len(ds)-1): quads.append((H[i][j],H[i+1][j],H[i+1][j+1],H[i][j+1]))
        (pat['phone2'] if vs[i]<167 else pat['side']).append((H[i][0],H[i+1][0])); pat['amb'].append((H[i][-1],H[i+1][-1]))
    for j in range(len(ds)-1):
        pat['amb'].append((H[-1][j],H[-1][j+1]))
        if j>=ny+12: pat['amb'].append((H[0][j],H[0][j+1]))
        elif j>=ny: pat['rear'].append((H[0][j],H[0][j+1]))
    N=len(pts); names=list(pat)+['fb','vol']
    with open(name+'/m.msh','w') as f:
        f.write('$MeshFormat\n2.2 0 8\n$EndMeshFormat\n$PhysicalNames\n%d\n'%len(names)+''.join('%d %d "%s"\n'%(3 if q=='vol' else 2,i+1,q) for i,q in enumerate(names))+'$EndPhysicalNames\n$Nodes\n%d\n'%(2*N))
        for zz in(0,1):
            for i,p in enumerate(pts): f.write('%d %.9g %.9g %.9g\n'%(i+1+zz*N,p[0]/1e3,p[1]/1e3,zz*1e-3))
        el=[]
        for i,q in enumerate(names[:7]):
            for a,b in pat[q]: el.append((3,i+1,(a,b,b+N,a+N)))
        for q in quads: el.append((3,8,q)); el.append((3,8,tuple(x+N for x in q)))
        for q in quads: el.append((5,9,q+tuple(x+N for x in q)))
        f.write('$EndNodes\n$Elements\n%d\n'%len(el)+''.join('%d %d 2 %d %d %s\n'%(k+1,t,g_,g_,' '.join(str(x+1) for x in ns)) for k,(t,g_,ns) in enumerate(el))+'$EndElements\n')
    hd=lambda c,o:'FoamFile{version 2.0;format ascii;class %s;object %s;}\n'%(c,o)
    def w(p,c,t): open(f'{name}/{p}','w').write(hd(c,p.split('/')[-1])+t)
    U=Q/(W*(a1-a0)/1e3); Ub=fs*Q/(W*d(vb)/1e3); k0=1.5*(.15*U*1.4)**2; om=math.sqrt(k0)/(.09**.25*.004)
    # kierunki: normalna z wentylatora do telefonu (+n), dół tunelu (-v)
    nn=np.array([-C,S]); vd=np.array([S,C]); ui=U*nn; ub=-Ub*vd
    amb='amb'; walls=('phone','phone2','rear')
    def fld(q,cl,dim,internal,bc): w('0/'+q,cl,f'dimensions {dim};internalField uniform {internal};boundaryField{{fb{{type empty;}}side{{type {"slip" if cl=="volVectorField" else "zeroGradient"};}}'+''.join(f'{a}{{{b}}}' for a,b in bc.items())+'}')
    zg='type zeroGradient;'
    fld('U','volVectorField','[0 1 -1 0 0 0 0]','(0 0 0)',{'inlet':f'type fixedValue;value uniform ({ui[0]:.6g} {ui[1]:.6g} 0);','bottom':f'type fixedValue;value uniform ({ub[0]:.6g} {ub[1]:.6g} 0);',amb:'type pressureInletOutletVelocity;value uniform (0 0 0);',**{x:'type noSlip;' for x in walls}})
    for q in('p','p_rgh'): fld(q,'volScalarField','[0 2 -2 0 0 0 0]','0',{'inlet':zg,'bottom':zg,amb:'type totalPressure;p0 uniform 0;value uniform 0;',**{x:zg for x in walls}})
    fld('k','volScalarField','[0 2 -2 0 0 0 0]',f'{k0:.4g}',{'inlet':f'type fixedValue;value uniform {k0:.4g};','bottom':zg,amb:'type inletOutlet;inletValue uniform 1e-4;value uniform 1e-4;',**{x:'type fixedValue;value uniform 1e-10;' for x in walls}})
    fld('omega','volScalarField','[0 0 -1 0 0 0 0]',f'{om:.4g}',{'inlet':f'type fixedValue;value uniform {om:.4g};','bottom':zg,amb:'type inletOutlet;inletValue uniform 10;value uniform 10;',**{x:f'type omegaWallFunction;value uniform {om:.4g};' for x in walls}})
    fld('nut','volScalarField','[0 2 -1 0 0 0 0]','0',{'inlet':'type calculated;value uniform 0;','bottom':'type calculated;value uniform 0;',amb:'type calculated;value uniform 0;',**{x:'type nutLowReWallFunction;value uniform 0;' for x in walls}})
    tv=[.4+.6*sm(((vv[i]+vv[i+1])/2-80)/10) for i in range(n)]
    fld('T','volScalarField','[0 0 0 1 0 0 0]','0',{'inlet':'type fixedValue;value uniform 0;','bottom':zg,amb:'type inletOutlet;inletValue uniform 0;value uniform 0;','phone':'type fixedValue;value nonuniform List<scalar> %d(%s);'%(len(tv),' '.join('%.4f'%x for x in tv)),'phone2':zg,'rear':zg})
    fld('alphat','volScalarField','[0 2 -1 0 0 0 0]','0',{x:'type calculated;value uniform 0;' for x in ('inlet','bottom',amb)+walls})
    import re
    for q in('constant/g','constant/transportProperties','constant/turbulenceProperties','system/controlDict','system/fvSchemes','system/fvSolution'):
        import shutil; shutil.copy(RAD+'t0/'+q,name+'/'+q)
    return n
def go(a):
    n,k=a; os.environ['OMP_NUM_THREADS']='1'; build(n,**k); run(n); r=res(n)
    pickle.dump({q:r[q] for q in('it','pin','V','H')}|k,open(n+'.pkl','wb')); return n,k,r['it'],round(r['pin'],2),[round(float(np.interp(v,r['V'],r['H'])),1) for v in range(5,141,15)]
if __name__=='__main__':
    from multiprocessing import Pool
    q=22/3600; J={'a18':dict(D=18,DE=24),'a22':dict(D=22,DE=26),'a26':dict(D=26,DE=30),'a30':dict(D=30,DE=32)}
    J={k:v|dict(f0=28,f1=108,Q=q,fs=.15) for k,v in J.items()}
    with Pool(4) as p:
        for x in p.imap_unordered(go,J.items()): print(x,flush=True)
