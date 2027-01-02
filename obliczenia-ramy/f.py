import sys,os,json
from fe import *
V=sys.argv[1]; lf=float(sys.argv[2])
HR=2.0
top=[(32,37.5,-3.75,4.7,146.2,155,'pl'),(-37.5,-32,1.3,4.7,146.2,155,'pl')]
if V=='old': A=top+[(34.2,37.5,-3.75,.95,12,26,'pl'),(-37.5,-34.2,-3.75,.95,12,26,'pl')]
else: A=top
def wedge(o,p,y0,y1):
    ps=[o.addPoint(x,y0,z) for x,z in p]; ls=[o.addLine(ps[i],ps[(i+1)%len(ps)]) for i in range(len(ps))]
    s=o.addPlaneSurface([o.addCurveLoop(ls)]); return [e for e in o.extrude([(2,s)],0,y1-y0,0) if e[0]==3]
def ex(o,b,ins,ss):
    if os.environ.get('PORTY'):   # gniazda na uszczelki portów: 1 mm ścianki na zewnątrz, wybranie 10,64 x 4,9 mm
        for x in(-7.5,7.5): b,_=o.cut(b,bx(o,x-5.32+.9,x+5.32-.9,-2.45,2.45,1,3)+bx(o,x-5.32,x+5.32,-1.55,1.55,1,3))
    g=[]
    for x in(-37.25,37.25):
        for z in(36,62,90,120): g+=bx(o,37.4 if x>0 else -38,38 if x>0 else -37.4,4.85,6,z-2.35,z+2.35)
    b,_=o.cut(b,g)
    if 'T' in V:
        ins,_=o.cut(ins,wedge(o,[(37.1,146),(31,146),(31,149.2),(33.2,149.2)],-5,6)+wedge(o,[(-37.1,146),(-31,146),(-31,149.2),(-33.2,149.2)],-5,6))
    if V!='old':
        q=[]
        for s in(1,-1):
            x=lambda a,c:(a,c) if s>0 else (-c,-a)
            q+=(bx(o,*x(34.2,37.5),-3.75,4.7,4,10.1) if 'L' in V else bx(o,*x(34.2,37.5),-3.75,.95,4,10.1)+bx(o,*x(36.95,37.5),-3.75,.95,4,16))+(bx(o,*x(34.2,37.5),.9,4.7,4,10.1)+bx(o,*x(34.2,37.5),2.8,4.7,10,14.2) if V=='wz' else [])
        q,_=o.intersect(q,rr(o,-37.5,2.5,75,162,5.5,-7,14)); ins=ins+q
    for z0,z1,t in((152.3,166,.7),(1,13.5 if V=='old' else 10,HR)):
        q=rr(o,-37.5,2.5,75,162,5.5,-3.75,t);q,_=o.cut(q,rr(o,-32.5,7.5,65,152,3.,-4,t+1))
        q,_=o.intersect(q,bx(o,-41,41,-8,8,z0,z1))
        if z0>100: q,_=o.cut(q,bx(o,-3.5,3.5,-5,5,150,160.2))
        elif V!='old': q,_=o.cut(q,bx(o,12.9,19.5,-5,5,6.4,9.4)+bx(o,-19.5,-12.9,-5,5,6.4,9.4))
        ins=ins+q
    cy=[(3,o.addCylinder(x,y0,z,0,4.85-y0,0,1.7)) for x,z,y0 in((33.8,4.8,-3.75),(-33.8,4.8,-3.75),(0,5.6,-3.75),(1.5,162.4,-3.05),(33.5,162,-3.05),(-33.5,162,-3.05))]
    h=[(3,o.addCylinder(x,2.65,z,0,3,0,1.1)) for x,z in((34.75,150.6),(-35.6,150.6),(33.8,4.8),(-33.8,4.8),(1.5,162.4),(0,5.6),(33.5,162),(-33.5,162))]
    h_=lambda r=1.1:[(3,o.addCylinder(x,(2.65 if r<1.5 else -9),z,0,(3 if r<1.5 else 20),0,r)) for x,z in((34.75,150.6),(-35.6,150.6),(33.8,4.8),(-33.8,4.8),(1.5,162.4),(0,5.6),(33.5,162),(-33.5,162))]
    ins,_=o.fuse(ins[:1],ins[1:]+cy); ins,_=o.cut(ins,h)
    P=[(27,141.3,2.25),(24.3,101.1,2.25),(31.7,140.5,2.25),(-3.6,151.9,1.7)] if V.startswith('f1') else [(24.3,71.3,2.25),(24.3,18.7,2.25),(31.7,19.5,2.25),(-12,155.5,1.7)] if V=='old' else [(24.3,141.3,2.25),(24.3,88.7,2.25),(31.7,140.5,2.25),(-3.6,151.9,1.7)]
    pc=[(3,o.addCylinder(x,-3.9,z,0,(1.05 if q>2 or V!='old' else -2)+3.9,0,q)) for x,z,q in P]
    if 'L' in V:
        lg=[]
        for s in(1,-1):
            x=lambda a,c:(a,c) if s>0 else (-c,-a)
            lg+=(wedge(o,[(s*34.2,9.9),(s*37.7,9.9),(s*37.7,14.2),(s*37.4,14.2),(s*34.2,10.6)],2.8,4.7) if 'T' in V else bx(o,*x(34.2,37.7),2.8,4.7,float(os.environ.get('LHZ',ZL+.75)),14.2) if os.environ.get('LHZ')!='0' else [])
            q=bx(o,*x(34.2,37.7),-2.25,4.7,4.,ZL-.75); q,_=o.intersect(q,rr(o,-37.7,2.3,75.4,162.4,5.7,-7,14))
            q,_=o.cut(q,[(3,o.addCylinder(s*33.8,-3,4.8,0,9,0,1.75))]); lg+=q
            if 'W' in V: lg+=bx(o,*x(36.95,37.7),-4.2,2.9,ZL+.75,33)
        pc=pc+lg
    EX=json.loads(os.environ.get('EX','{}'))
    # dodatki: klucz 'al' metal, 'pl' tworzywo; [x0,x1,y0,y1,z0,z1,strony]; strony: 'b' obie, 'r', 'l'
    def add(L):
        q=[]
        for x0,x1,y0,y1,z0,z1,s in L:
            if s in 'br': q+=bx(o,x0,x1,y0,y1,z0,z1)
            if s in 'bl': q+=bx(o,-x1,-x0,y0,y1,z0,z1)
        return q
    def hole(L):
        return add(L)
    if EX.get('pl'): 
        q=add(EX['pl']); q,_=o.intersect(q,rr(o,-37.5,2.5,75,162,5.5,-7,14)); q,_=o.cut(q,h_()); ins,_=o.fuse(ins,q)
    if EX.get('al'):
        q=add(EX['al']); q,_=o.intersect(q,rr(o,-37.7,2.3,75.4,162.4,5.7,-7,14)); q,_=o.cut(q,h_(1.75))
        for x1,y1,x2,y2,x3,y3,z0,z1 in EX.get('tri',[]):
            for sg in(1,-1):
                ps=[o.addPoint(sg*x,y,z0) for x,y in((x1,y1),(x2,y2),(x3,y3))]; ls=[o.addLine(ps[i],ps[(i+1)%3]) for i in range(3)]
                sf=o.addPlaneSurface([o.addCurveLoop(ls)]); q+=[e for e in o.extrude([(2,sf)],0,0,z1-z0) if e[0]==3]
        if EX.get('cut'): q,_=o.cut(q,add(EX['cut']))
        pc=pc+q
    b,_=o.fuse(b,pc)
    if os.environ.get('ULGA'): ins,_=o.cut(ins,sum((bx(o,*q) for q in json.loads(os.environ['ULGA'])),[]))
    ins,_=o.cut(ins,b,removeTool=False)
    return b,ins,ss
X,T,M=build(lc=2.2,lf=lf,rib=A,extra=ex);fe=FE(X,T,M);print(V,lf,'ZL',ZL,'tworzywo E',PLE,'wytrz',PLS,len(X),np.bincount(M),'V tworzywa',fe.vol[M==1].sum().round(0),'V al',fe.vol[M==0].sum().round(0));run(fe,V)
