# Prawdziwe gniazda w skali 1:1 dla modeli doków. Wymiary otworów według norm złączy, długości obudów typowe.
# F('+Y',m): gniazdo patrzy w stronę +Y, wlot na y = m, współrzędne szkicu (x, z). F('+X',m): patrzy w +X, wlot na x = m, współrzędne (y, z)
import math
g=lambda v:f'{round(v,3):g} mm'
MET,GOLD,BLK,BLUE='#c9ced1','#e8cf7a','#1d2226','#2f6bd0'
def rect(u,z,a,b,r=0): return f'rect({g(a)}, {g(b)}, center: [{g(u)}, {g(z)}]'+(f', corner: {g(r)}' if r else '')+')'
def circ(u,z,d): return f'circle(d: {g(d)}, center: [{g(u)}, {g(z)}])'
def pill(u,z,a,b,up=False):
    h=(a-b)/2
    return f'slot(from: [{g(u)}, {g(z-h)}], to: [{g(u)}, {g(z+h)}], width: {g(b)})' if up else f'slot(from: [{g(u-h)}, {g(z)}], to: [{g(u+h)}, {g(z)}], width: {g(b)})'
def poly(p,r=0): return 'polygon(['+', '.join(f'[{g(a)}, {g(b)}]' for a,b in p)+']'+(f', corner: {g(r)}' if r else '')+')'
def hdmi_shape(u,z,o): return poly([(u+a,z+b) for a,b in((-7-o,2.27+o),(7+o,2.27+o),(7+o,-.4-o*.4),(5.2+o*.4,-2.27-o),(-5.2-o*.4,-2.27-o),(-7-o,-.4-o*.4))],.5)
class F:
    def __init__(s,ax,m): s.ax,s.m=ax,m
    def _sk(s,n,pl,sh): return f'  sketch {n}_plan on {pl} {{ '+'\n    '.join(f'a{i} = {q}' for i,q in enumerate(sh))+' }\n'
    def add(s,n,a,b,sh,col=None):      # bryła od głębokości a do b, licząc od wlotu do środka
        pl=f'xz({g(-(s.m-a))})' if s.ax=='+Y' else f'yz({g(s.m-b)})'
        return s._sk(n,pl,sh)+f'  {n} = extrude({n}_plan, {g(b-a)})\n'+(f'  color {n} "{col}"\n' if col else '')
    def cut(s,n,b,sh,col=None):        # wybranie od wlotu na głębokość b
        pl=f'xz({g(-(s.m-b))})' if s.ax=='+Y' else f'yz({g(s.m+1)})'
        w0='start' if s.ax=='+Y' else 'floor'
        c=f'  color {n}.{w0} "{col or BLK}"\n'+(f'  color {n}.walls "{col or MET}"\n')
        return s._sk(n,pl,sh)+f'  {n} = cut({n}_plan, depth: {g(b+1)})\n'+c
    def usb_c(s,n,u,z,L=9.5):          # otwór 8,34 x 2,56 mm, języczek 0,7 mm, po 12 styków z każdej strony
        t=f'  // Gniazdo USB-C\n'+s.add(n,0,L,[pill(u,z,8.94,3.2)],MET)+s.cut(n+'_in',6.2,[pill(u,z,8.34,2.56)])
        return t+s.add(n+'_tongue',1,6.3,[rect(u,z,6.69,.7)],BLK)+s.add(n+'_pins',1.4,5,[rect(u-2.75+.5*i,z,.28,.8) for i in range(12)],GOLD)
    def hdmi(s,n,u,z,L=12,up=False):   # typ A, otwór 14 x 4,55 mm ze skosami
        def P(o):
            q=[(-7-o,2.27+o),(7+o,2.27+o),(7+o,-.4-o*.4),(5.2+o*.4,-2.27-o),(-5.2-o*.4,-2.27-o),(-7-o,-.4-o*.4)]
            return poly([(u-b,z+a) for a,b in q] if up else [(u+a,z+b) for a,b in q],.3)
        R=lambda da,db,a,b: rect(u-db,z+da,b,a) if up else rect(u+da,z+db,a,b)
        t='  // Gniazdo HDMI typu A\n'+s.add(n,0,L,[P(.5)],MET)+s.cut(n+'_in',8,[P(0)])
        return t+s.add(n+'_tongue',1.2,8.1,[R(0,.35,10.6,1.3)],BLK)+s.add(n+'_pins',1.7,7,[R(-4.5+i,.35,.45,1.42) for i in range(10)],GOLD)
    def dp(s,n,u,z,L=12):              # DisplayPort pionowo, otwór 16,1 x 4,76 mm, jeden róg ścięty
        P=lambda o: poly([(u-2.38-o,z-8.05-o),(u+2.38+o,z-8.05-o),(u+2.38+o,z+8.05+o),(u-o*.4,z+8.05+o),(u-2.38-o,z+5.7+o*.4)],.3)
        t='  // Gniazdo DisplayPort\n'+s.add(n,0,L,[P(.5)],MET)+s.cut(n+'_in',8,[P(0)])
        return t+s.add(n+'_tongue',1.2,8.1,[rect(u+.4,z-.3,1.3,12.6)],BLK)+s.add(n+'_pins',1.7,7,[rect(u+.4,z-5.3+i,1.42,.45) for i in range(11)],GOLD)
    def usb_a(s,n,u,z,L=14):           # USB 3.2, otwór 12,5 x 5,12 mm, niebieski języczek
        t='  // Gniazdo USB-A\n'+s.add(n,0,L,[rect(u,z,13.1,5.72,.4)],MET)+s.cut(n+'_in',9,[rect(u,z,12.5,5.12,.3)])
        return t+s.add(n+'_tongue',.8,9.1,[rect(u,z+1.05,11.1,1.84)],BLUE)+s.add(n+'_pins',1.6,8,[rect(u+q,z+.1,1.1,.25) for q in(-3.5,-1,1,3.5)],GOLD)
    def lan(s,n,u,z,L=21.3):           # RJ45, wejście 11,7 x 8,3 mm, zatrzask u góry, 8 styków, dwie diody
        t='  // Gniazdo Ethernet RJ45\n'+s.add(n,0,L,[rect(u,z,16,13.5,.4)],MET)+s.cut(n+'_face',.3,[rect(u,z,15,12.5,.3)],BLK)
        t+=s.cut(n+'_in',12,[poly([(u-5.85,z-5.1),(u+5.85,z-5.1),(u+5.85,z+1.7),(u+3.1,z+1.7),(u+3.1,z+3.4),(u+1.9,z+3.4),(u+1.9,z+5),(u-1.9,z+5),(u-1.9,z+3.4),(u-3.1,z+3.4),(u-3.1,z+1.7),(u-5.85,z+1.7)])],BLK)
        t+=s.add(n+'_pins',2,12.1,[rect(u-3.57+1.02*i,z-4.2,.5,1.9) for i in range(8)],GOLD)
        return t+s.add(n+'_led_a',.1,1,[rect(u-5.5,z+4.3,2.8,1.8)],'#3fae5a')+s.add(n+'_led_b',.1,1,[rect(u+5.5,z+4.3,2.8,1.8)],'#e0a030')
    def jack(s,n,u,z,L=13.8,edge=3.4): # 3,5 mm, tulejka 5,6 mm
        t='  // Gniazdo Jack 3,5 mm\n'+s.add(n+'_body',edge,L,[rect(u,z,7,5)],BLK)+s.add(n,0,edge+.5,[circ(u,z,5.6)],BLK)
        return t+s.add(n+'_ring',-.15,1,[circ(u,z,4.6)],MET)+s.cut(n+'_in',12,[circ(u,z,3.6)],'#0b0d0f')
    def c14(s,n,u,z,L=3):              # gniazdo sieciowe IEC C14 pionowo: 24,3 x 16,9 mm, dwa rogi ścięte po stronie uziemienia
        t='  // Gniazdo sieciowe IEC C14\n'+s.add(n,0,L,[rect(u,z,23,30,2)],'#0f1214')
        t+=s.cut(n+'_in',16,[poly([(u-8.45,z-12.15),(u+4,z-12.15),(u+8.45,z-7.7),(u+8.45,z+7.7),(u+4,z+12.15),(u-8.45,z+12.15)],.8)],'#23292d')
        return t+s.add(n+'_pins',2.5,16.1,[rect(u-2,z-7,4,2),rect(u-2,z+7,4,2),rect(u+2,z,4,2)],MET)
    def rocker(s,n,u,z,L=3):           # wyłącznik kołyskowy I/O, dolna połowa wciśnięta
        t='  // Wyłącznik kołyskowy\n'+s.add(n,0.6,L,[rect(u,z,14,21,1)],'#0f1214')+s.cut(n+'_well',1.2,[rect(u,z,11,18,.5)],'#0f1214')
        t+=s.add(n+'_on',.1,1.4,[rect(u,z+4.4,10.4,8.6,.4)],'#3a444a')+s.add(n+'_off',.9,1.4,[rect(u,z-4.4,10.4,8.6,.4)],'#3a444a')
        t+=s.add(n+'_i',.02,.3,[rect(u,z+4.4,.9,4.2)],'#f4ead8')
        return t+s.add(n+'_o',.82,1,[f'{circ(u,z-4.4,4.4)} - {circ(u,z-4.4,2.8)}'],'#f4ead8')
