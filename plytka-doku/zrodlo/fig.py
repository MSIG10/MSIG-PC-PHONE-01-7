import matplotlib;matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle,Polygon,Circle,FancyBboxPatch
import kicad;from parts import *   # kicad liczy też obrysy gniazd
import pcbnew as p
COL={Z:'#e8cf7a',U:'#8fb3c9',A:'#9fc7a5',E:'#d98a5b'};
N={'J1':'przewód do wtyku portów','J2':'przewód do wtyku USB4','J3':'USB4 / eGPU','J4':'DC IN','J5':'HDMI','J6':'USB-C','J7':'USB-A','J8':'LAN','J9':'USB-C\nbok','J10':'Jack','J11':'wentylator','J12':'temp.','J13':'','W1':'+','W2':'−','U9':'PD wejście','U10':'5 V','L1':'dławik\n5 V','C1':'kond.\n5 V','C2':'kond.','U11':'ład.\ntel.','L2':'dławik\nładowania','C3':'kond.','U1':'hub USB\n3.2 Gen 2','U2':'USB / obraz','U3':'obraz na\nHDMI','U5':'LAN','U6':'dźwięk','U7':'sterownik','U22':'USB4','C4':'filtr audio','U8':'ochr.'}
fig,ax=plt.subplots(figsize=(16,8.6));ax.add_patch(Polygon(OUT,fc='#2b4fa3',ec='#16294f',lw=1.5))
for c in P:
    w,h=c['x1']-c['x0'],c['y1']-c['y0'];ax.add_patch(Rectangle((c['x0'],c['y0']),w,h,fc='#dfe4e6' if c['ref'][0]=='J' else COL[c['sh']],ec='#1b1f22',lw=.7))
    t=N.get(c['ref'],'')
    if t:
        L=max(map(len,t.split('\n')));k=t.count('\n')+1;fs=min(13,w/L*12.2,h/k*6.2);ax.text(c['x0']+w/2,c['y0']+h/2,t,ha='center',va='center',fontsize=fs,color='#111')
for x,y,d in HOLES: ax.add_patch(Circle((x,y),d/2,fc='white',ec='#1b1f22',lw=.8))
ax.text(0,88,'tył doku',ha='center',fontsize=13,color='#444');ax.text(64.5,46,'prawy bok',rotation=270,va='center',fontsize=13,color='#444')
for i,(t,c) in enumerate([('gniazda i złącza','#dfe4e6'),('zasilanie',COL[Z]),('USB',COL[U]),('HDMI, LAN i dźwięk',COL[A]),('USB4, sterownik, wentylator',COL[E])]):
    x=-48.7+[0,19.5,33,42,66][i];ax.add_patch(Rectangle((x,26.3),2.6,2.2,fc=c,ec='#1b1f22',lw=.7));ax.text(x+3.4,27.4,t,va='center',fontsize=12)
ax.plot([-48.7,59.3],[30.3,30.3],color='#444',lw=1);ax.text(50,27.6,'108 mm',fontsize=12,color='#444',ha='left',va='center')
ax.set_xlim(-51,67);ax.set_ylim(25,90);ax.set_aspect('equal');ax.axis('off');plt.tight_layout(pad=.3);plt.savefig('out/rozmieszczenie.png',dpi=110,facecolor='white')
