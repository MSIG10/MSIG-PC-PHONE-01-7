import matplotlib;matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
Y,B,G_,O,S='#f2dd95','#b5d0e0','#bcd9c1','#eab08a','#e3e7e9'
fig,ax=plt.subplots(figsize=(16,8.8))
def b(x,y,w,h,t,c,s=''):
    ax.add_patch(FancyBboxPatch((x,y),w,h,boxstyle='round,pad=0,rounding_size=1.1',fc=c,ec='#2b3033',lw=1.1))
    ax.text(x+w/2,y+h/2+(1.15 if s else 0),t,ha='center',va='center',fontsize=13.5,color='#14181a')
    if s: ax.text(x+w/2,y+h/2-1.55,s,ha='center',va='center',fontsize=10.5,color='#444')
def a(pts,c='#3b6ea5',lw=2.2,two=False):
    for i in range(len(pts)-1):
        L=i==len(pts)-2
        if L: ax.annotate('',pts[-1],pts[-2],arrowprops=dict(arrowstyle='<|-|>' if two and len(pts)==2 else '-|>',color=c,lw=lw,shrinkA=0,shrinkB=0,mutation_scale=16))
        else: ax.plot(*zip(pts[i],pts[i+1]),color=c,lw=lw,solid_capstyle='round')
b(1,66,17,9,'Telefon, port A','#ffffff','dane, obraz, ładowanie');b(1,7,17,8,'Telefon, port B','#ffffff','USB4')
b(1,30,17,8,'DC IN',S,'zasilacz USB-C 100 W')
b(27,67,19,7,'Rozdzielacz',B,'TUSB1064')
b(55,67,20,7,'Obraz na HDMI',G_,'PS186');b(55,46,20,13,'Hub USB 10 Gb/s',B,'USB7216C')
b(27,30.5,19,7,'Wejście 20 V',Y,'TPS25730D');b(27,48,19,7,'Ładowanie telefonu',Y,'TPS55289, do 45 W');b(55,30.5,20,7,'Zasilanie 5 V',Y,'TPS56A37, 10 A')
b(55,18.5,20,7,'Sterownik',O,'STM32G0B1');b(27,7.5,19,7,'Odnowienie sygnału',O,'JHL9040R')
R=99
for y,t in((68,'HDMI'),(60,'USB-C, tył'),(54,'USB-C, bok'),(48,'USB-A'),(42,'LAN'),(36,'Jack 3,5 mm'),(22.5,'Wentylator'),(16,'Czujnik temperatury'),(8.5,'USB4 / eGPU')):b(R,y,20,5,t,S if t[0] not in 'WC' else '#ffffff')
b(82,42,11,5,'AX88179B',G_);b(82,36,11,5,'HS-100B',G_)
bl='#3b6ea5';or_='#c8643a';ye='#b8901c'
a([(18,70.5),(27,70.5)],bl);a([(46,70.5),(55,70.5)],bl);a([(75,70.5),(R,70.5)],bl)
a([(50,70.5),(50,52.5),(55,52.5)],bl)
for y,y0 in((62.5,57),(56.5,55),(50.5,52)): a([(75,y0),(87 if y==62.5 else 87,y0),(87,y),(R,y)] if y!=50.5 else [(75,50.5),(R,50.5)],bl)
a([(75,48.5),(79,48.5),(79,44.5),(82,44.5)],bl);a([(77,48.5),(77,38.5),(82,38.5)],bl);a([(93,44.5),(R,44.5)],bl);a([(93,38.5),(R,38.5)],bl)
a([(18,11),(27,11)],or_);a([(46,11),(R,11)],or_)
a([(18,34),(27,34)],ye);a([(46,34),(55,34)],ye);a([(36.5,37.5),(36.5,48)],ye);a([(27,51.5),(9.5,51.5),(9.5,66)],ye)
a([(75,23.5),(87,23.5),(87,25),(R,25)],or_);a([(R,18.5),(87,18.5),(87,20.5),(75,20.5)],or_)
a([(75,34),(95.5,34),(95.5,12.9),(R,12.9)],ye);ax.text(76,32.2,'5 V dla portów i układów',fontsize=10.5,color='#7a5f10')
ax.text(19,72,'USB-C',fontsize=10.5,color='#444');ax.text(10.5,57,'5 do 20 V',fontsize=10.5,color='#7a5f10')
for x,c,t in((1,bl,'dane i obraz'),(20,ye,'zasilanie'),(36,or_,'USB4 i sterowanie')):
    ax.plot([x,x+4],[2.2,2.2],color=c,lw=3);ax.text(x+5,2.2,t,va='center',fontsize=12)
ax.set_xlim(0,120);ax.set_ylim(0,77);ax.axis('off');plt.tight_layout(pad=.3);plt.savefig('out/schemat-blokowy.png',dpi=110,facecolor='white')
