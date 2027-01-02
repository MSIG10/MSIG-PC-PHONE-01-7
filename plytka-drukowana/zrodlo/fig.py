import matplotlib;matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle,Polygon,Circle
from parts import C
import textwrap
G={'U1':'#4f7f9c','U2':'#c96f3b','U3':'#c96f3b','U4':'#c96f3b'}
def col(c):
    r=c['ref'];n=c['name']
    if r in('U2','U3','U4','U51','U58'): return '#d98a5b'
    if r=='U1': return '#8fb3c9'
    if r[0]=='L' and r[:2]!='LS' or r in('C1','Q1','Q2','C23','Q15','Q16','C15','C25','C26','C27','U70','C70','C71','J10') or r[:2] in('U1','U2') or r in('U33','U42','U43'): return '#e8cf7a'
    if r in('U30','U31','D60','D61','U24','J2','J8','J14','J11','J12','J13','U60','U61','U56'): return '#9fc7a5'
    if r in('U40','U41','J4','J7','H9','J18','J19','J20','J21','J22','U57'): return '#b7a5d6'
    return '#cfd6da'
nice={'U58':'TPM\n2.0','U23':'5 V\nUSB','L23':'Cewka','C23':'Kond.','U24':'Klucz\n5 V','U16':'Stałe\n3,3 V','Q2':'Klucz bat.','U19':'Lampa','J16':'','U57':'SAR','D60':'Ochrona','D61':'Ochrona','J17':'Pola serwisowe','J18':'Anteny dolne','J19':'Anteny','J20':'5G, GPS','J21':'GPS','J22':'','U55':'Mag.','RT1':'','RT2':'','RT3':'','U1':'Core Ultra 5\n226V\n+ 16 GB RAM','J1':'Bateria\nzłącze 1','J15':'Bateria\nzłącze 2','U10':'RAA\n225019','U13':'RAM\n1,8 V','C1':'Kondensatory\nprocesora','U18':'Zas.\nap.','U20':'Ładow.','U25':'Szybkie\nładow.','C25':'Kond.','C26':'Kond.','C27':'Kond.','L20':'Cewka','U21':'USB-C\nPD','Q1':'Ochrona\nogniw','U30':'JHL9040R\nport A','U31':'JHL9040R\nport B','J2':'Taśma port A','J8':'Taśma port B','J14':'Taśma port B','LS2':'Głośnik','U32':'eDP na\nMIPI DSI','J3':'Złącze ekranu','U40':'Wi-Fi 7\nBluetooth','J4':'Gniazdo\nM.2\nmodemu','U41':'eSIM','U42':'3,3 V','U43':'3,3 V','L42':'Cewka','U50':'EC','U51':'NOR\nUEFI','U52':'Wzm.','U53':'Wzm.','S1':'Suwak','J5':'Aparaty','J7':'Anteny','H9':'Słupek','H10':'Śruba','J11':'USB-C A','J12':'USB-C B','J13':'Taśma port A','MK1':'Mikr.','LS1':'Głośnik','M1':'Wibr.','U60':'Ochr. A','U61':'Ochr. B','U54':'Ruch','J9':'Gniazdo SSD','U70':'Ind.\n15 W','C70':'Kond.','C71':'Kond.','U71':'NFC','FL71':'Filtr\nNFC','J10':'Styki\ncewki','U22':'Klucz','U14':'','U15':'RAA\n489301','Q15':'Tranz.','Q16':'Tranz.','C15':'Kond.','L15':'Cewka'}
def draw(ax,b,s,out,title,holes):
    f=-1 if s=='R' else 1
    ax.add_patch(Polygon([(f*x,z) for x,z in out],fc='#2b4fa3',ec='#16294f',lw=1.2))
    if b=='glowna' and s=='R': ax.add_patch(Rectangle((12.9,102.9),22,30,fc='none',ec='white',lw=1.4,ls='--'));ax.text(23.9,117,'dysk SSD\nM.2 2230\nwymienny',ha='center',va='center',color='white',fontsize=15)
    for c in C:
        if c['b']==b and c['s']==s:
            x0=min(f*c['x0'],f*c['x1']);w=c['x1']-c['x0'];h=c['z1']-c['z0']
            ax.add_patch(Rectangle((x0,c['z0']),w,h,fc=col(c),ec='#222',lw=.6))
            t=nice.get(c['ref'],'')
            if t:
                L=max(map(len,t.split('\n')));k=t.count('\n')+1;fs=min(15,w/L*9.6*S,h/k*5.2*S)
                if w<h/1.8 and c['ref'] in('S1',): ax.text(x0+w/2,c['z0']+h/2,t,ha='center',va='center',rotation=90,fontsize=8)
                else: ax.text(x0+w/2,c['z0']+h/2,t,ha='center',va='center',fontsize=fs,color='#111')
    for x,z in holes: ax.add_patch(Circle((f*x,z),.8,fc='white',ec='#222',lw=.8))
    ax.set_aspect('equal');ax.axis('off');ax.set_title(title,fontsize=13);xs=[q[0] for q in out];zs=[q[1] for q in out];ax.set_xlim(min(xs)-1,max(xs)+1);ax.set_ylim(min(zs)-1,max(zs)+1)
import re
def outline(fn):
    t=open(fn).read();P=[]
    for m in re.finditer(r'\(gr_line \(start ([\d.]+) ([\d.]+)\) \(end ([\d.]+) ([\d.]+)\).*?\(layer "Edge.Cuts"\)',t,re.S): P.append([(100-float(m[1]),180-float(m[2])),(100-float(m[3]),180-float(m[4]))])
    o=[P[0][0],P[0][1]];P=P[1:]
    while P:
        for i,(a,c) in enumerate(P):
            if abs(a[0]-o[-1][0])+abs(a[1]-o[-1][1])<.003: o.append(c);P.pop(i);break
            if abs(c[0]-o[-1][0])+abs(c[1]-o[-1][1])<.003: o.append(a);P.pop(i);break
        else: break
    return o
S=.93;o=outline('out/plyta-glowna.kicad_pcb');h=[(27,141.3),(24.3,101.1),(31.7,140.5),(-3.6,151.9)]
fig,ax=plt.subplots(1,2,figsize=(18,9.6));draw(ax[0],'glowna','R',o,'Strona procesora (widok od tyłu telefonu)',h);draw(ax[1],'glowna','F',o,'Strona ekranu (widok od przodu, modem zdjęty)',h);plt.tight_layout();plt.savefig('out/rozmieszczenie-plyta-glowna.png',dpi=110,facecolor='white')
S=1.55;q=outline('out/plytka-dolna.kicad_pcb');fig,ax=plt.subplots(2,1,figsize=(16,6));H=[(31.5,8),(-31.5,8),(-11.4,11.6),(0,11.6),(11.4,11.6)];draw(ax[0],'dolna','R',q,'Płytka dolna, strona portów (widok od tyłu telefonu)',H);draw(ax[1],'dolna','F',q,'Płytka dolna, strona ekranu (widok od przodu)',H);plt.tight_layout();plt.savefig('out/rozmieszczenie-plytka-dolna.png',dpi=110,facecolor='white')
