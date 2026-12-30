# Jedna czy dwie taśmy baterii przy 60 W oraz szacunek dla 120 W. Szacunek, nie pomiar.
from sim60 import *
NEW=(X>21)&(X<33)&(Z>104.5)&(Z<110.5)
def show(n,d): print(f'  {n:44s}',{k:(float(v) if hasattr(v,"item") else v) for k,v in d.items()})
rho=1.72e-8
flex=2*rho*.010/(4e-3*70e-6)*1e3           # mΩ: 10 mm taśmy, 4 mm na biegun, 2 x 35 µm miedzi
print('taśma',round(flex,2),'mΩ na sztukę')
I=8.
for stan,rc in(('nowe styki, 5 mΩ na styk',5.),('zużyte styki, 20 mΩ na styk',20.)):
    zl=2*rc/3                                # po 3 styki mocy na biegun (JAE WP12: 4 mocy + 2 boczne)
    for n in(1,2):
        R=(zl+flex)/n; P=I*I*R/1e3
        print(f'{stan}: {n} taśm(y): {R:.1f} mΩ, razem {P:.2f} W, na złącze {(I/n)**2*zl/1e3:.2f} W, prąd {I/n:.0f} A')
base=5.5                                     # mΩ: tranzystory ochrony, bocznik, miedź płytki pakietu
for stan,rc in(('nowe',5.),('zużyte',20.)):
    for n in(1,2): show(f'60 W, styki {stan}, taśm {n}',run(60,8,.042,sc,NEW,25,Rp=(base+(2*rc/3+flex)/n)/1e3))
print('nierówny podział prądu: jedno złącze 5, drugie 20 mΩ na styk:',round(8*(2*20/3+flex)/((2*20/3+flex)+(2*5/3+flex)),1),'A na lepszym')
print('== 120 W, ogniwa na duży prąd')
sc2=lambda P,i:.2+P*(.012+.0016*i/2)
for R,Q in((.012,4.1),(.015,4.3),(.020,4.5)):
    for P in(97,120): show(f'{P} W, ogniwo {R*1e3:.0f} mΩ, {Q*1000:.0f} mAh, {P/(2*3.85*Q):.1f}C',run(P,17,R,sc2,NEW,25,Q=Q,Rp=.0077))
show('60 W, te same ogniwa 15 mΩ, 4300 mAh',run(60,8,.015,sc,NEW,25,Q=4.3,Rp=.0077))
