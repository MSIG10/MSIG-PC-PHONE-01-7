# Sztywność korpusu doku: gmsh + CalculiX. Materiał jednolity, celowo osłabiony (PETG z druku): E 900 MPa, wytrzymałość 15 MPa
import gmsh,numpy as np,subprocess,math,sys,os
S,C=math.sin(math.radians(20)),math.cos(math.radians(20))
TU=os.path.dirname(os.path.abspath(__file__)); os.makedirs('ccx',exist_ok=True); os.chdir('ccx')   # użycie: sztywnosc.py stary nowy
def pt(v,n): return np.array([0,-22+v*S-n*C,25+v*C+n*S])
def loc(p): d=p-np.array([0,-22,25]); return d[:,1]*S+d[:,2]*C, -d[:,1]*C+d[:,2]*S   # v, n
def go(k,h=3.):
    gmsh.initialize(); gmsh.option.setNumber('General.Terminal',0); gmsh.model.occ.importShapes(os.path.join(TU,k+'.step')); gmsh.model.occ.synchronize()
    gmsh.option.setNumber('Mesh.MeshSizeMax',h); gmsh.option.setNumber('Mesh.MeshSizeMin',1.); gmsh.option.setNumber('Mesh.ElementOrder',2); gmsh.option.setNumber('Mesh.HighOrderOptimize',0); gmsh.option.setNumber('Mesh.SecondOrderLinear',1)
    gmsh.model.mesh.generate(3); t,c,_=gmsh.model.mesh.getNodes(); X=c.reshape(-1,3); idx={int(a):i for i,a in enumerate(t)}
    ty,_,en=gmsh.model.mesh.getElements(3); E=np.array([idx[int(q)] for q in en[list(ty).index(11)]]).reshape(-1,10); E=E[:,[0,1,2,3,4,5,6,7,9,8]]; gmsh.finalize()
    a,b,c_,d_=(X[E[:,j]] for j in range(4)); vol=np.einsum('ij,ij->i',np.cross(b-a,c_-a),d_-a)/6; P4=np.stack([a,b,c_,d_],1); L3=np.max(np.linalg.norm(P4[:,:,None]-P4[:,None],axis=3),axis=(1,2))**3
    bad=(vol<1.5e-3*L3); print('odrzucone elementy',bad.sum(),'z',len(E),'objętość',vol[~bad].sum()/1000,'w okolicy',X[E[bad]].reshape(-1,3).min(0).round(1) if bad.any() else '',X[E[bad]].reshape(-1,3).max(0).round(1) if bad.any() else ''); E=E[~bad]
    u=np.unique(E); m=-np.ones(len(X),int); m[u]=np.arange(len(u)); X=X[u]; E=m[E]
    v,n=loc(X); r={}
    fix=np.zeros(len(X),bool)
    for x,y in((-36,-38),(36,-38),(-53,62),(53,62)): fix|=(np.hypot(X[:,0]-x,X[:,1]-y)<4.2)&(X[:,2]<3.6)
    d=np.array([0,C,-S])
    L={'telefon':((abs(n)<.05)&(v>120)&(v<141)&(abs(X[:,0])>36),30*d),
       'wentylator':((abs(n+29)<.05)&(v>28)&(v<108),30*d),
       'gora_gniazda':((abs(n+42)<9)&(abs(X[:,0])<9)&((abs(v-111.4)<.1) if k=='nowy' else (v>111)&(v<140)&(abs((n+56.5)*27-(v-113)*26.5)<27)),np.array([0,0,-30.]))}
    with open(k+'.inp','w') as f:
        f.write('*NODE,NSET=NALL\n'+''.join('%d,%.6g,%.6g,%.6g\n'%(i+1,*p) for i,p in enumerate(X))+'*ELEMENT,TYPE=C3D10,ELSET=E\n'+''.join('%d,%s\n'%(i+1,','.join(str(q+1) for q in e)) for i,e in enumerate(E)))
        f.write('*NSET,NSET=FIX\n'+''.join('%d,\n'%(i+1) for i in np.where(fix)[0])+'*MATERIAL,NAME=M\n*ELASTIC\n900,0.38\n*SOLID SECTION,ELSET=E,MATERIAL=M\n*BOUNDARY\nFIX,1,3\n')
        for nm,(m,F) in L.items():
            q=np.where(m)[0]; print(k,nm,'węzłów',len(q),end='; ')
            if len(q)==0: continue
            f.write('*STEP\n*STATIC\n*CLOAD,OP=NEW\n'+''.join('%d,%d,%.6g\n'%(i+1,a+1,F[a]/len(q)) for i in q for a in range(3) if F[a])+'*NODE PRINT,NSET=NALL\nU\n*NODE FILE\nU\n*EL FILE\nS\n*END STEP\n')
    print('węzły',len(X),'elementy',len(E),'umocowane',fix.sum())
    subprocess.run(['ccx',k],capture_output=True,env={**os.environ,'OMP_NUM_THREADS':'4'})
    # frd
    U=[];Sg=[];cur=None
    for l in open(k+'.frd'):
        if l.startswith(' -4'):
            cur=l.split()[1]; 
            if cur=='DISP': U.append(np.zeros((len(X),3)))
            if cur=='STRESS': Sg.append(np.zeros((len(X),6)))
        elif l.startswith(' -1') and cur in('DISP','STRESS'):
            i=int(l[3:13])-1; w=[float(l[13+12*j:25+12*j]) for j in range(3 if cur=='DISP' else 6)]; (U if cur=='DISP' else Sg)[-1][i]=w
        elif l.startswith(' -3'): cur=None
    far=~fix
    for x,y in((-36,-38),(36,-38),(-53,62),(53,62)): far&=np.hypot(X[:,0]-x,X[:,1]-y)>7
    for nm,u,s in zip([a for a,(m,_) in L.items() if m.any()],U,Sg):
        vm=np.sqrt(.5*((s[:,0]-s[:,1])**2+(s[:,1]-s[:,2])**2+(s[:,2]-s[:,0])**2)+3*(s[:,3]**2+s[:,4]**2+s[:,5]**2)); vm[~far]=0; i=vm.argmax()
        print(f'  {k} {nm}: ugięcie {np.linalg.norm(u,axis=1).max():.2f} mm, naprężenie {vm.max():.2f} MPa w {X[i].round(1)}, 99,9%: {np.percentile(vm,99.9):.2f}, zapas do 15 MPa: {15/vm.max():.1f}')
for k in sys.argv[1:]: go(k)
