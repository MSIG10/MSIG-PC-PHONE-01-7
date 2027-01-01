# Najpierw wyeksportuj korpus ładowarki (model-3d/podstawka/body.part.txt) do ccx/stbody.step
# Wytrzymałość oparcia ładowarki bez klina: gmsh + CalculiX, PETG z druku liczony ostrożnie (E 900 MPa, 15 MPa). Podstawa stoi na stole (spód umocowany)
import gmsh,numpy as np,subprocess,os,math
S,C=math.sin(math.radians(25)),math.cos(math.radians(25)); os.makedirs('ccx',exist_ok=True); os.chdir('ccx')
gmsh.initialize(); g=gmsh; g.option.setNumber('General.Terminal',0); g.model.occ.importShapes('stbody.step'); g.model.occ.synchronize()
g.option.setNumber('Mesh.MeshSizeMax',5); g.option.setNumber('Mesh.MeshSizeMin',1.2); g.option.setNumber('Mesh.MeshSizeFromCurvature',10); g.option.setNumber('Mesh.ElementOrder',2); g.option.setNumber('Mesh.SecondOrderLinear',1); g.option.setNumber('Mesh.HighOrderOptimize',0)
g.model.mesh.field.add('Box',1); [g.model.mesh.field.setNumber(1,k,v) for k,v in dict(VIn=2.0,VOut=5,XMin=-36,XMax=36,YMin=-22,YMax=8,ZMin=8,ZMax=30,Thickness=6).items()]; g.model.mesh.field.setAsBackgroundMesh(1)
g.model.mesh.generate(3); t,c,_=g.model.mesh.getNodes(); X=c.reshape(-1,3); idx={int(a):i for i,a in enumerate(t)}
ty,_,en=g.model.mesh.getElements(3); E=np.array([idx[int(q)] for q in en[list(ty).index(11)]]).reshape(-1,10)[:,[0,1,2,3,4,5,6,7,9,8]]; g.finalize()
a,b,c_,d=(X[E[:,j]] for j in range(4)); vol=np.einsum('ij,ij->i',np.cross(b-a,c_-a),d-a)/6; L=np.max([np.linalg.norm(p-q,axis=1) for p,q in((a,b),(a,c_),(a,d),(b,c_),(b,d),(c_,d))],0); ok=vol>1e-3*L**3; print('elementy',len(E),'odrzucone',(~ok).sum(),'objętość cm3',round(vol.sum()/1e3,1)); E=E[ok]
u=np.unique(E); m=-np.ones(len(X),int); m[u]=np.arange(len(u)); X=X[u]; E=m[E]
y,z=X[:,1]+25.5,X[:,2]-10; V=y*S+z*C; N=-y*C+z*S; fix=X[:,2]<.05
top=(abs(N+1.4)<.05)&(V>82)&(abs(X[:,0])<22); side=(abs(X[:,0]-34)<.05)&(V>55)&(V<72)
LD={'51 N na górę oparcia (30 N na górę telefonu)':(top,51*np.array([0,C,-S])),'30 N do przodu':(top,-30*np.array([0,C,-S])),'20 N z boku':(side,np.array([-20.,0,0]))}
nm='ladowarka'
with open(nm+'.inp','w') as h:
    h.write('*NODE,NSET=NALL\n'+''.join('%d,%.6g,%.6g,%.6g\n'%(i+1,*p) for i,p in enumerate(X))+'*ELEMENT,TYPE=C3D10,ELSET=E\n'+''.join('%d,%s\n'%(i+1,','.join(str(q+1) for q in e)) for i,e in enumerate(E)))
    h.write('*NSET,NSET=FIX\n'+''.join('%d,\n'%(i+1) for i in np.where(fix)[0])+'*MATERIAL,NAME=M\n*ELASTIC\n900,0.38\n*SOLID SECTION,ELSET=E,MATERIAL=M\n*BOUNDARY\nFIX,1,3\n')
    for k,(q,F) in LD.items():
        q=np.where(q)[0]; print(k,'węzłów',len(q)); h.write('*STEP\n*STATIC\n*CLOAD,OP=NEW\n'+''.join('%d,%d,%.6g\n'%(i+1,a+1,F[a]/len(q)) for i in q for a in range(3) if F[a])+'*NODE FILE\nU\n*EL FILE\nS\n*END STEP\n')
subprocess.run(['ccx',nm],capture_output=True,env={**os.environ,'OMP_NUM_THREADS':'4'})
U=[];Sg=[];cur=None
for l in open(nm+'.frd'):
    if l.startswith(' -4'):
        cur=l.split()[1]
        if cur=='DISP': U.append(np.zeros((len(X),3)))
        if cur=='STRESS': Sg.append(np.zeros((len(X),6)))
    elif l.startswith(' -1') and cur in('DISP','STRESS'):
        i=int(l[3:13])-1; w=[float(l[13+12*j:25+12*j]) for j in range(3 if cur=='DISP' else 6)]; (U if cur=='DISP' else Sg)[-1][i]=w
    elif l.startswith(' -3'): cur=None
for k,u,s in zip(LD,U,Sg):
    vm=np.sqrt(.5*((s[:,0]-s[:,1])**2+(s[:,1]-s[:,2])**2+(s[:,2]-s[:,0])**2)+3*(s[:,3]**2+s[:,4]**2+s[:,5]**2)); i=vm.argmax()
    print(f'{k}: ugięcie {np.linalg.norm(u,axis=1).max():.2f} mm, naprężenie {vm.max():.1f} MPa (x {X[i][0]:.0f}, v {V[i]:.0f}, n {N[i]:.0f}), 99,9%: {np.percentile(vm,99.9):.1f}, zapas {15/vm.max():.1f}')
