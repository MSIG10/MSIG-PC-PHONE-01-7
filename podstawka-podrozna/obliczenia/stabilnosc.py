# Stabilność podstawki podróżnej: telefon w etui i ze szkłem (ok. 412 g) + podstawka 119 g
import math
import os,sys,tempfile; sys.argv=['x','90',tempfile.mkdtemp()+os.sep]
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','model-3d','generator')); import podstawka_podrozna as pods
for th in (20,35,50):
    s,c=math.sin(math.radians(th)),math.cos(math.radians(th)); yf,a,v=pods.geo(th)
    pt=lambda u,n:(u*s-n*c,pods.HZ+u*c+n*s)     # u wzdłuż telefonu, n od osi do przodu
    G=pt(v+41.6,5.6+7.4); m=412; mb=119; cy=(G[0]*m+22*mb)/(m+mb); cz=(G[1]*m+7*mb)/(m+mb); W=(m+mb)/1000*9.81
    top=pt(v+80,5.6+14.7); yb,yfr,x=61.5+4,pods.FEET[0][1]-4,38.5+4
    print(f'{th} st.: góra telefonu {top[1]+.9:.0f} mm nad stołem | pchnięcie górnej krawędzi: do tyłu {W*(yb-cy)/top[1]:.1f} N, do przodu {W*(cy-yfr)/top[1]:.1f} N, w bok {W*x/top[1]:.1f} N | przechył stołu: tył {math.degrees(math.atan((yb-cy)/cz)):.0f}, przód {math.degrees(math.atan((cy-yfr)/cz)):.0f}, bok {math.degrees(math.atan(x/cz)):.0f} st.')
