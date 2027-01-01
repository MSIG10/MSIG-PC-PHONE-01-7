# Rysuje płytkę w KiCad: prawdziwe pola gniazd, układy jako prostokąty w skali z umownymi polami sygnałów
import os;os.makedirs('out',exist_ok=True)
import pcbnew as p,math,re,collections
from parts import *
mm=p.FromMM;V=lambda x,y:p.VECTOR2I(mm(100+x),mm(150-y))
B=p.BOARD();B.SetCopperLayerCount(6)
ds=B.GetDesignSettings();ds.SetBoardThickness(mm(1.6));ds.m_TrackMinWidth=mm(.1);ds.m_MinClearance=mm(.09);ds.m_CopperEdgeClearance=mm(.2);ds.m_HoleClearance=mm(.2);ds.m_NetSettings.m_DefaultNetClass.SetClearance(mm(.09))
nets={}
def net(n):
    if n not in nets: q=p.NETINFO_ITEM(B,n);B.Add(q);nets[n]=q
    return nets[n]
for i in range(len(OUT)):
    s=p.PCB_SHAPE(B);s.SetShape(p.SHAPE_T_SEGMENT);s.SetStart(V(*OUT[i]));s.SetEnd(V(*OUT[(i+1)%len(OUT)]));s.SetLayer(p.Edge_Cuts);s.SetWidth(mm(.1));B.Add(s)
for i,((x,y,d),k) in enumerate(zip(HOLES,KEEP),1):
    f=p.FOOTPRINT(B);f.SetReference(f'H{i}');f.SetValue('M2,5' if i<5 else 'kołek 2,4');f.SetPosition(V(x,y));f.SetAttributes(p.FP_EXCLUDE_FROM_BOM|p.FP_EXCLUDE_FROM_POS_FILES)
    a=p.PAD(f);a.SetAttribute(p.PAD_ATTRIB_NPTH);a.SetShape(p.PAD_SHAPE_CIRCLE);a.SetSize(p.VECTOR2I(mm(d),mm(d)));a.SetDrillSize(p.VECTOR2I(mm(d),mm(d)));a.SetLayerSet(p.PAD.UnplatedHoleMask());f.Add(a);a.SetPosition(V(x,y))
    c=p.FP_SHAPE(f);c.SetShape(p.SHAPE_T_CIRCLE);c.SetLayer(p.F_CrtYd);c.SetWidth(mm(.05));f.Add(c);c.SetStart0(p.VECTOR2I(0,0));c.SetEnd0(p.VECTOR2I(mm(k),0));c.SetDrawCoord()
    f.Reference().SetVisible(False);f.Value().SetVisible(False);B.Add(f)
# środek każdej sieci, żeby pola układów patrzyły na swoich partnerów
pos=collections.defaultdict(list)
def real(c):
    f=p.FootprintLoad('/usr/share/kicad/footprints/'+c['fp'][0]+'.pretty',c['fp'][1]);f.SetReference(c['ref']);f.SetValue(c['name'])
    f.SetOrientationDegrees(c['rot'])
    fab=[g for g in f.GraphicalItems() if g.Type()==p.PCB_FP_SHAPE_T and g.GetLayer()==p.F_Fab]
    L=min(min(g.GetStart().x,g.GetEnd().x) for g in fab);R=max(max(g.GetStart().x,g.GetEnd().x) for g in fab);T=min(min(g.GetStart().y,g.GetEnd().y) for g in fab);Bo=max(max(g.GetStart().y,g.GetEnd().y) for g in fab)
    q=V(c['x'],c['y'])
    if c['rot']==180 and c['ref']!='J10': f.SetPosition(p.VECTOR2I(q.x-(L+R)//2,q.y-T))       # wlot do tyłu
    elif c['ref'] in('J9','J10'): f.SetPosition(p.VECTOR2I(q.x-R,q.y-(T+Bo)//2))                 # wlot w prawo
    else: f.SetPosition(p.VECTOR2I(q.x-(L+R)//2,q.y-(T+Bo)//2))
    miss=set()
    for a in f.Pads():
        n=c['pins'].get(a.GetNumber())
        if n: a.SetNet(net(n));pos[n].append((c['ref'],p.ToMM(a.GetPosition().x)-100,150-p.ToMM(a.GetPosition().y)))
        elif a.GetNumber(): miss.add(a.GetNumber())
    want=set(c['pins'])-{a.GetNumber() for a in f.Pads()}
    if want: print('BRAK pola',c['ref'],want)
    c['x0'],c['x1'],c['y1'],c['y0']=p.ToMM(f.GetPosition().x+L)-100,p.ToMM(f.GetPosition().x+R)-100,150-p.ToMM(f.GetPosition().y+T),150-p.ToMM(f.GetPosition().y+Bo)
    f.Value().SetVisible(False);r=f.Reference();r.SetLayer(p.F_SilkS);r.SetTextSize(p.VECTOR2I(mm(1),mm(1)));r.SetTextThickness(mm(.15));r.SetPosition(V((c['x0']+c['x1'])/2,(c['y0']+c['y1'])/2));r.SetKeepUpright(True)
    B.Add(f);c['F']=f
for c in P:
    if c['fp']: real(c)
    else: c['x0'],c['x1'],c['y0'],c['y1']=c['x']-c['w']/2,c['x']+c['w']/2,c['y']-c['h']/2,c['y']+c['h']/2
for c in P:
    if not c['fp']:
        for n in c['pins'].values(): pos[n].append((c['ref'],c['x'],c['y']))
def block(c):
    f=p.FOOTPRINT(B);f.SetReference(c['ref']);f.SetValue(c['name']);f.SetPosition(V(c['x'],c['y']));f.SetAttributes(p.FP_SMD)
    W,H=c['w'],c['h']
    for ly,g,w in((p.F_CrtYd,.1,.05),(p.F_Fab,0,.05),(p.F_SilkS,.05,.1)):
        s=p.FP_SHAPE(f);s.SetShape(p.SHAPE_T_RECT);s.SetLayer(ly);s.SetWidth(mm(w));f.Add(s);s.SetStart0(p.VECTOR2I(mm(-W/2-g),mm(-H/2-g)));s.SetEnd0(p.VECTOR2I(mm(W/2+g),mm(H/2+g)));s.SetDrawCoord()
    def pad(num,x,y,a,b):
        q=p.PAD(f);q.SetNumber(num);q.SetAttribute(p.PAD_ATTRIB_SMD);q.SetShape(p.PAD_SHAPE_RECT);q.SetSize(p.VECTOR2I(mm(a),mm(b)));L=p.LSET();L.AddLayer(p.F_Cu);L.AddLayer(p.F_Mask);q.SetLayerSet(L);f.Add(q);q.SetPosition(V(x,y));q.SetLocalCoord();q.SetNet(net(c['pins'][num]))
    pins=list(c['pins']);x0,y0=c['x'],c['y']
    if len(pins)==1: pad(pins[0],x0,y0,W-.2,H-.2)
    elif len(pins)==2 and 'GND' not in pins or c['ref'][0]=='L':
        for i,k in enumerate(pins): pad(k,x0+(W*.34)*(2*i-1),y0,W*.26,H*.8)
    else:
        ep=[k for k in pins if c['pins'][k]=='GND' and min(W,H)>=1.45][:1];rest=[k for k in pins if k not in ep]
        n=len(rest);r=min(.28,.09*min(W,H));ww,hh=W/2-r,H/2-r
        cnt=lambda u:[max(0,int((2*q-2*r)/u)) for q in(ww,hh,ww,hh)] # ile pól mieści każdy bok przy rozstawie u
        u=.05
        while sum(cnt(u+.005))>=n: u+=.005
        m=cnt(u)
        while sum(m)>n: m[max(range(4),key=lambda i:m[i]*u/(2*(ww if i%2==0 else hh)))]-=1
        sl=[];st=9
        for i,q in enumerate(m):
            L=ww if i%2==0 else hh
            d=(2*L-2*r)/q if q else 9;st=min(st,d)
            for j in range(q):
                t=-L+r+d*(j+.5);sl.append([(t,hh),(ww,-t),(-t,-hh),(-ww,t)][i])
        def aim(k):
            o=[(a,b) for rr,a,b in pos[c['pins'][k]] if rr!=c['ref']]
            if not o: return 0
            a,b=min(o,key=lambda q:math.hypot(q[0]-x0,q[1]-y0)) if len(o)>3 else (sum(q[0] for q in o)/len(o),sum(q[1] for q in o)/len(o))
            return math.atan2((b-y0)/hh,(a-x0)/ww)
        A=sorted(rest,key=aim);S=sorted(sl,key=lambda q:math.atan2(q[1]/hh,q[0]/ww))
        D=lambda u,v:abs((u-v+math.pi)%(2*math.pi)-math.pi)
        o=min(range(n),key=lambda o:sum(D(aim(A[i]),math.atan2(S[(i+o)%n][1]/hh,S[(i+o)%n][0]/ww)) for i in range(n)))
        k=max(.14,min(.45,st*.6,2*r))
        for i,a in enumerate(A): pad(a,x0+S[(i+o)%n][0],y0+S[(i+o)%n][1],k,k)
        for a in ep: pad(a,x0,y0,max(.5,W-4*r-2*k),max(.5,H-4*r-2*k))
    z=max(.5,min(1.2,W/4.2,H*.5));t=f.Reference();t.SetLayer(p.F_SilkS);t.SetTextSize(p.VECTOR2I(mm(z),mm(z)));t.SetTextThickness(mm(z*.15))
    t.SetPosition(V(x0,y0)) if H>=2.4 and W>=2 else t.SetPosition(V(x0,c['y0']-.55))
    f.Value().SetVisible(False);B.Add(f);c['F']=f
if __name__=='__main__':
    for c in P:
        if not c['fp']: block(c)
    for i,t in enumerate(['MSIG Dock, płytka portów, rev A: rozmieszczenie i połączenia, bez ścieżek. NIE do produkcji.','Gniazda mają prawdziwe pola z biblioteki KiCad. Układy są prostokątami w skali, a ich pola są umowne: jedno pole to jeden sygnał.','Widok z góry, tył doku u góry. Wszystkie elementy po górnej stronie.']):
        x=p.PCB_TEXT(B);x.SetText(t);x.SetLayer(p.Cmts_User);x.SetPosition(p.VECTOR2I(mm(51),mm(123+2.4*i)));x.SetTextSize(p.VECTOR2I(mm(1.3),mm(1.3)));x.SetTextThickness(mm(.18));x.SetHorizJustify(p.GR_TEXT_H_ALIGN_LEFT);B.Add(x)
    B.GetTitleBlock().SetTitle('MSIG Dock: płytka portów');B.GetTitleBlock().SetRevision('A');B.GetTitleBlock().SetComment(0,'Rozmieszczenie i połączenia. NIE do produkcji.')
    fn='out/plytka-portow.kicad_pcb';B.BuildConnectivity();p.SaveBoard(fn,B)
    s=open(fn).read();i=s.index('(setup')+6;cu=[.035,.018,.018,.018,.018,.035];di=[.11,.55,.11,.55,.11];N=['F.Cu','In1.Cu','In2.Cu','In3.Cu','In4.Cu','B.Cu']
    st='\n    (stackup\n      (layer "F.Mask" (type "Top Solder Mask") (thickness 0.015))\n'
    for a,n in enumerate(N):
        st+=f'      (layer "{n}" (type "copper") (thickness {cu[a]}))\n'
        if a<5: st+=f'      (layer "dielectric {a+1}" (type "{"core" if di[a]>.2 else "prepreg"}") (thickness {di[a]}) (material "Laminat o malych stratach") (epsilon_r 3.5) (loss_tangent 0.005))\n'
    st+='      (layer "B.Mask" (type "Bottom Solder Mask") (thickness 0.015))\n      (copper_finish "ENIG")\n      (dielectric_constraints yes)\n    )'
    open(fn,'w').write(s[:i]+st+s[i:]);B2=p.LoadBoard(fn);p.WriteDRCReport(B2,'out/drc.txt',p.EDA_UNITS_MILLIMETRES,True)
    r=collections.Counter(re.findall(r'^\[(\w+)\]',open('out/drc.txt').read(),re.M));print(r)
