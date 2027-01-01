# Wytrzymałość jednej podpórki telefonu w doku: gmsh + CalculiX, PETG z druku liczony ostrożnie (E 900 MPa, 15 MPa)
import gmsh,numpy as np,subprocess,os,sys
import math
S,C=math.sin(math.radians(20)),math.cos(math.radians(20)); TD=22
vn=lambda y,z: ((y+22)*S+(z-21.36)*C, -(y+22)*C+(z-21.36)*S)   # z układu doku na układ telefonu
rl=lambda a,n: a+12*(n+TD+1)/(TD+.6)                     # skos 48 stopni do stołu, druk bez podpór
def prof(RA,RP,RF,RB,RR):
    zb=17.5; lo=vn(-24,15.5); lo2=vn(-24,18.6)
    o=[vn(4,zb),vn(-10,zb),vn(-10,15.5),lo,lo2,(-2.4,-.4),(85,-.4),(rl(RA[-1]+RP,-RB),-RB),(106,-RB),(112,-TD-1),(112,-RR),(28,-RR),(20,-TD-1),vn(4,24)]
    w=[[vn(-18.6,zb+0.01-8),vn(-1.2,zb+.01-8),vn(-1.2,24),(rl(RA[0],-RB),-RB),(rl(RA[0],-.4-RF),-.4-RF),(3,-.4-RF)]]
    w+=[[(rl(a+RP,-.4-RF),-.4-RF),(rl(b,-.4-RF),-.4-RF),(rl(b,-RB),-RB),(rl(a+RP,-RB),-RB)] for a,b in zip(RA,RA[1:])]
    return o,w
CB=[(79.8,-.6),(85,-.6),(85,-3),(82.2,-3)] # belka tuż pod radiatorem, od ścianki do ścianki
def go(nm,RA,RP,RF,RB,RR,RT):
    o,w=prof(RA,RP,RF,RB,RR)
    gmsh.initialize(); gmsh.option.setNumber('General.Terminal',0); g=gmsh.model.occ
    def face(p,r=0):
        q=[g.addPoint(a,b,0) for a,b in p]; L=[g.addLine(q[i],q[(i+1)%len(q)]) for i in range(len(q))]; return g.addPlaneSurface([g.addCurveLoop(L)])
    f=[(2,face(o))]
    if w: f,_=g.cut(f,[(2,face(p)) for p in w])
    v=[x for x in g.extrude(f,0,0,RT) if x[0]==3]; g.synchronize()
    if w:
        ed=[]
        for d,t in gmsh.model.getEntities(1):
            b=gmsh.model.getBoundingBox(1,t); m=((b[0]+b[3])/2,(b[1]+b[4])/2)
            if b[5]-b[2]>RT*.9 and abs(b[0]-b[3])<.01 and any(np.hypot(m[0]-p[0],m[1]-p[1])<.01 for q in w[1:] for p in q): ed.append(t)
        g.fillet([x[1] for x in v],ed,[2.]); g.synchronize()
    k=[x for x in g.extrude([(2,face(CB))],0,0,RT+21.5) if x[0]==3]; g.fuse([(3,t) for d,t in gmsh.model.getEntities(3) if (3,t) not in k],k); g.synchronize()
    gmsh.option.setNumber('Mesh.MeshSizeMax',1.1); gmsh.option.setNumber('Mesh.ElementOrder',2); gmsh.model.mesh.generate(3)
    t,c,_=gmsh.model.mesh.getNodes(); X=c.reshape(-1,3); idx={int(a):i for i,a in enumerate(t)}
    ty,_,en=gmsh.model.mesh.getElements(3); E=np.array([idx[int(q)] for q in en[list(ty).index(11)]]).reshape(-1,10)[:,[0,1,2,3,4,5,6,7,9,8]]; gmsh.finalize()
    V,N,Z=X.T; Y=-22+V*S-N*C; Zd=21.36+V*C+N*S; rear=(N<-22)&((V<29.5)|(V>107))|(Y>1.4)&(Zd<33); foot=(Y<-21.46)&(Zd<18.7); fix=rear|foot|(Z>RT+21.4); fr=(abs(N+.4)<.01)&(Z<RT+.01)
    fr&=V>0; mid=rl(RA[0],-.4)/2; mid2=(rl(RA[-2]+RP,-.4)+rl(RA[-1],-.4))/2
    L={'15 N w dolne okno':(fr&(abs(V-mid)<3),(0,-15,0)),'15 N w górne okno':(fr&(abs(V-mid2)<3),(0,-15,0)),'15 N u góry':(fr&(V>79),(0,-15,0)),'5 N z boku w okno':(fr&(abs(V-mid2)<3),(0,0,5)),'10 N z boku u góry':(fr&(V>79),(0,0,10))}
    with open(nm+'.inp','w') as h:
        h.write('*NODE,NSET=NALL\n'+''.join('%d,%.6g,%.6g,%.6g\n'%(i+1,*p) for i,p in enumerate(X))+'*ELEMENT,TYPE=C3D10,ELSET=E\n'+''.join('%d,%s\n'%(i+1,','.join(str(q+1) for q in e)) for i,e in enumerate(E)))
        h.write('*NSET,NSET=FIX\n'+''.join('%d,\n'%(i+1) for i in np.where(fix)[0])+'*MATERIAL,NAME=M\n*ELASTIC\n900,0.38\n*SOLID SECTION,ELSET=E,MATERIAL=M\n*BOUNDARY\nFIX,1,3\n')
        for m,F in L.values():
            q=np.where(m)[0]; h.write('*STEP\n*STATIC\n*CLOAD,OP=NEW\n'+''.join('%d,%d,%.6g\n'%(i+1,a+1,F[a]/len(q)) for i in q for a in range(3) if F[a])+'*NODE FILE\nU\n*EL FILE\nS\n*END STEP\n')
    subprocess.run(['ccx',nm],capture_output=True,env={**os.environ,'OMP_NUM_THREADS':'1'})
    U=[];Sg=[];cur=None
    for l in open(nm+'.frd'):
        if l.startswith(' -4'):
            cur=l.split()[1]
            if cur=='DISP': U.append(np.zeros((len(X),3)))
            if cur=='STRESS': Sg.append(np.zeros((len(X),6)))
        elif l.startswith(' -1') and cur in('DISP','STRESS'):
            i=int(l[3:13])-1; z=[float(l[13+12*j:25+12*j]) for j in range(3 if cur=='DISP' else 6)]; (U if cur=='DISP' else Sg)[-1][i]=z
        elif l.startswith(' -3'): cur=None
    far=~((N<-21)&((V<30.5)|(V>106))|(Y>.4)&(Zd<34)|(Y<-20.9)&(Zd<19.4)|(Z>RT+20.5))
    a=0
    for (k,(m,_)),u,s in zip(L.items(),U,Sg):
        vm=np.sqrt(.5*((s[:,0]-s[:,1])**2+(s[:,1]-s[:,2])**2+(s[:,2]-s[:,0])**2)+3*(s[:,3]**2+s[:,4]**2+s[:,5]**2)); vm[~far]=0; i=vm.argmax()
        print(f'{nm:10s} {k:24s} ugięcie {np.linalg.norm(u,axis=1).max():.2f} mm  naprężenie {vm.max():5.1f} MPa (v {V[i]:.0f}, n {N[i]:.0f})  zapas {15/vm.max():.1f}',flush=True)
if __name__=='__main__':
    J={'podporka':((16,42,68),5,5,19,27,3.2)}
    for k in sys.argv[1:] or J: go(k,*J[k])
