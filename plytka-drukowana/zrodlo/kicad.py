import pcbnew as p,re,math
from parts import C,OUT,HOLES
mm=p.FromMM
def V(x,z): return p.VECTOR2I(mm(100-x),mm(180-z))   # widok od strony procesora (tył telefonu)
def make(b,fn,layers,holes,outline,stack,title,notes):
    B=p.BOARD();B.SetCopperLayerCount(layers)
    ds=B.GetDesignSettings();ds.SetBoardThickness(mm(.8));ds.m_TrackMinWidth=mm(.05);ds.m_MinClearance=mm(.05);ds.m_CopperEdgeClearance=mm(.2);ds.m_ViasMinSize=mm(.2);ds.m_MicroViasMinSize=mm(.2);ds.m_MicroViasMinDrill=mm(.075);ds.m_HoleClearance=mm(.15);ds.m_MinThroughDrill=mm(.15);ds.m_MinSilkTextHeight=mm(.3);ds.m_MinSilkTextThickness=mm(.04)
    ds.m_NetSettings.m_DefaultNetClass.SetClearance(mm(.05))
    nets={}
    def net(n):
        if n not in nets: q=p.NETINFO_ITEM(B,n);B.Add(q);nets[n]=q
        return nets[n]
    def seg(a,c,ly,w=.05):
        s=p.PCB_SHAPE(B);s.SetShape(p.SHAPE_T_SEGMENT);s.SetStart(V(*a));s.SetEnd(V(*c));s.SetLayer(ly);s.SetWidth(mm(w));B.Add(s)
    for lp in outline:
        for i in range(len(lp)): seg(lp[i],lp[(i+1)%len(lp)],p.Edge_Cuts)
    for i,(x,z,d) in enumerate(holes,1):
        f=p.FOOTPRINT(B);f.SetReference(f'H{i}');f.SetValue(f'Otwor {d} mm');f.SetPosition(V(x,z));f.SetAttributes(p.FP_EXCLUDE_FROM_BOM|p.FP_EXCLUDE_FROM_POS_FILES)
        a=p.PAD(f);a.SetAttribute(p.PAD_ATTRIB_NPTH);a.SetShape(p.PAD_SHAPE_CIRCLE);a.SetSize(p.VECTOR2I(mm(d),mm(d)));a.SetDrillSize(p.VECTOR2I(mm(d),mm(d)));a.SetLayerSet(p.PAD.UnplatedHoleMask());f.Add(a);a.SetPosition(V(x,z))
        for t in(f.Reference(),f.Value()): t.SetVisible(False)
        B.Add(f)
    for c in C:
        if c['b']!=b: continue
        f=p.FOOTPRINT(B);f.SetReference(c['ref']);f.SetValue(c['name']+(' [gabaryt zalozony]' if c['q']=='Z' else ''))
        cx,cz=(c['x0']+c['x1'])/2,(c['z0']+c['z1'])/2;f.SetPosition(V(cx,cz));f.SetAttributes(p.FP_SMD)
        W,H=c['x1']-c['x0'],c['z1']-c['z0'];F=c['s']=='R'
        for ly,g,w in((p.F_CrtYd if F else p.B_CrtYd,.04,.02),(p.F_Fab if F else p.B_Fab,0,.05),(p.F_SilkS if F else p.B_SilkS,-.05,.08)):
            s=p.FP_SHAPE(f);s.SetShape(p.SHAPE_T_RECT);s.SetLayer(ly);s.SetWidth(mm(w));f.Add(s);s.SetStart0(p.VECTOR2I(mm(-W/2-g),mm(-H/2-g)));s.SetEnd0(p.VECTOR2I(mm(W/2+g),mm(H/2+g)));s.SetDrawCoord()
        n=len(c['pins']);cols=max(1,min(n,round(math.sqrt(n*W/H))));rows=math.ceil(n/cols);k=min(.5,.45*W/cols,.45*H/rows)
        for i,(pn,nn) in enumerate(c['pins'].items()):
            a=p.PAD(f);a.SetNumber(pn);a.SetAttribute(p.PAD_ATTRIB_SMD);a.SetShape(p.PAD_SHAPE_RECT);a.SetSize(p.VECTOR2I(mm(k),mm(k)))
            L=p.LSET();L.AddLayer(p.F_Cu if F else p.B_Cu);a.SetLayerSet(L);f.Add(a)
            a.SetPosition(V(c['x0']+W*(i%cols+.5)/cols,c['z0']+H*(i//cols+.5)/rows));a.SetLocalCoord();a.SetNet(net(nn))
        sz=max(.35,min(1.2,.22*W,.4*H))
        r=f.Reference();r.SetLayer(p.F_SilkS if F else p.B_SilkS);r.SetPosition(V(cx,cz if H>=.7 else cz+H/2+.5));r.SetTextSize(p.VECTOR2I(mm(sz),mm(sz)));r.SetTextThickness(mm(sz*.15));r.SetMirrored(not F)
        v=f.Value();v.SetLayer(p.F_Fab if F else p.B_Fab);v.SetPosition(V(cx,cz-sz*1.3));v.SetTextSize(p.VECTOR2I(mm(sz*.5),mm(sz*.5)));v.SetTextThickness(mm(sz*.07));v.SetMirrored(not F);v.SetVisible(False)
        B.Add(f)
    for i,t in enumerate(notes):
        x=p.PCB_TEXT(B);x.SetText(t);x.SetLayer(p.Cmts_User);x.SetPosition(p.VECTOR2I(mm(55),mm(185+2.2*i)));x.SetTextSize(p.VECTOR2I(mm(1.3),mm(1.3)));x.SetTextThickness(mm(.18));x.SetHorizJustify(p.GR_TEXT_H_ALIGN_LEFT);B.Add(x)
    B.GetTitleBlock().SetTitle(title);B.GetTitleBlock().SetRevision("L");B.GetTitleBlock().SetComment(0,'Rozmieszczenie i polaczenia blokowe. NIE do produkcji.')
    B.BuildConnectivity();p.SaveBoard(fn,B)
    s=open(fn).read();i=s.index('(setup')+6
    st='\n    (stackup\n'+''.join(stack)+'      (copper_finish "ENIG")\n      (dielectric_constraints yes)\n    )'
    open(fn,'w').write(s[:i]+st+s[i:]);B=p.LoadBoard(fn)
    p.WriteDRCReport(B,fn.replace('.kicad_pcb','-drc.txt'),p.EDA_UNITS_MILLIMETRES,True)
    return B
def stack(names,cu,di):
    o=['      (layer "F.SilkS" (type "Top Silk Screen"))\n','      (layer "F.Mask" (type "Top Solder Mask") (thickness 0.015))\n']
    for i,n in enumerate(names):
        o.append(f'      (layer "{n}" (type "copper") (thickness {cu[i]}))\n')
        if i<len(di): o.append(f'      (layer "dielectric {i+1}" (type "{"core" if di[i]>.09 else "prepreg"}") (thickness {di[i]}) (material "Niskostratny laminat HDI") (epsilon_r 3.4) (loss_tangent 0.004))\n')
    return o+['      (layer "B.Mask" (type "Bottom Solder Mask") (thickness 0.015))\n','      (layer "B.SilkS" (type "Bottom Silk Screen"))\n']
def notch(x0,x1,z0,z1,L,Rr):
    # obrys z wcięciami przy występach śrub klapki
    q=[(x0,z0),(x1,z0)]
    for z in Rr: q+=[(x1,z-2.65),(35.95,z-2.65),(35.95,z+2.65),(x1,z+2.65)]
    q+=[(x1,z1),(x0,z1)]
    for z in L[::-1]: q+=[(x0,z+2.65),(-35.95,z+2.65),(-35.95,z-2.65),(x0,z-2.65)]
    return q
N12=['F.Cu']+[f'In{i}.Cu' for i in range(1,11)]+['B.Cu'];N6=['F.Cu','In1.Cu','In2.Cu','In3.Cu','In4.Cu','B.Cu']
notes=['PC-PHONE 01, rev R: rozmieszczenie i polaczenia miedzy blokami.','Pola lutownicze sa umowne: jedno pole to cala grupa sygnalow, a nie prawdziwa nozka.','Strona F.Cu to strona procesora (tyl telefonu), B.Cu to strona ekranu.','Do produkcji potrzebna dokumentacja Intela i projekt elektronika.']
make('glowna','out/plyta-glowna.kicad_pcb',12,HOLES,[OUT],stack(N12,[.025]+[.015]*10+[.025],[.047]*5+[.1]+[.047]*5),'Plyta glowna',notes)
def low():
    def ps(pts):
        q=p.SHAPE_POLY_SET();q.NewOutline()
        for x,z in pts: q.Append(mm(x),mm(z))
        return q
    arc=lambda cx,cz,R,t0,t1,n=12:[(cx+R*math.cos(math.radians(t0+(t1-t0)*i/n)),cz+R*math.sin(math.radians(t0+(t1-t0)*i/n))) for i in range(n+1)]
    g=ps(arc(29.3,8,4.7,-90,0)+arc(29.3,8.3,4.7,0,90)+arc(-29.3,8.3,4.7,90,180)+arc(-29.3,8,4.7,180,270))
    for x,w,z in((0,3.8,7.7),(7.5,9.3,8.2),(-7.5,9.3,8.2)): g.BooleanSubtract(ps([(x-w/2,0),(x+w/2,0)]+arc(x+w/2-.5,z-.5,.5,0,90)+arc(x-w/2+.5,z-.5,.5,90,180)),p.SHAPE_POLY_SET.PM_FAST)
    for s in(1,-1): g.BooleanSubtract(ps(arc(s*33.8,4.8,2.1,0,360,40)[:-1]),p.SHAPE_POLY_SET.PM_FAST)
    o=max((g.Outline(i) for i in range(g.OutlineCount())),key=lambda c:abs(c.Area()))
    return [[(p.ToMM(o.CPoint(i).x),p.ToMM(o.CPoint(i).y)) for i in range(o.PointCount())]]
make('dolna','out/plytka-dolna.kicad_pcb',6,[(31.5,8,1.6),(-31.5,8,1.6),(-11.4,11.6,1.6),(0,11.6,1.6),(11.4,11.6,1.6)],low(),stack(N6,[.035]+[.018]*4+[.035],[.07,.1,.29,.1,.07]),'Plytka dolna',notes)
