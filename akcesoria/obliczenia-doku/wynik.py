import b,math
from b import *
from powietrze import FANS
def noise(fan,n): return FANS[fan][2]+50*math.log10(n)
def rep():
    q0=oper('60x15',OLD); G0,_=cool(q0,.060,.140,.008); p0=path(OLD,q0)
    print('PRZED: wentylator 60 x 60 x 15, 3500 obr/min'); print('  przepływ %.1f m3/h (%.0f%% swobodnego 23,4), opór %.1f Pa, prędkość w tunelu %.1f m/s, odbiór ciepła %.3f W/K'%(q0*3600,100*q0/FANS['60x15'][0],sum(x[1] for x in p0),q0/480e-6,G0))
    for n,p in p0: print('    %-34s %5.2f Pa  %3.0f%%'%(n,p,100*p/sum(x[1] for x in p0)))
    f='80x25'
    lo,hi=.1,2.
    for _ in range(40):
        m=(lo+hi)/2; lo,hi=(m,hi) if new_G(new_op(f,m,18,24)[2],18,24)[0]<G0 else (lo,m)
    for t,n in (('pełne obroty',1.),('to samo chłodzenie co przed',m)):
        Q,r,q,by=new_op(f,n,18,24); G,_=new_G(q,18,24)
        print('PO, %s: wentylator 80 x 80 x 25, %.0f obr/min'%(t,n*2200)); print('  przepływ %.1f m3/h (%.0f%% swobodnego), tunel %.1f, elektronika %.1f, opór %.1f Pa, wylot %.1f m/s, odbiór ciepła %.3f W/K, hałas swobodnego wentylatora przy tych obrotach %.1f dB(A)'%(Q*3600,100*Q/FANS[f][0]/n,q*3600,by*3600,sum(x[1] for x in r),q/(73*24e-6),G,noise(f,n)))
        for a,p in r: print('    %-34s %5.2f Pa'%(a,p))
    # opór przy tym samym przepływie co przed
    r,q,by=new_dp(q0,18,24); print('Opór nowego toru przy starym przepływie %.1f m3/h: %.2f Pa zamiast %.1f Pa'%(q0*3600,sum(x[1] for x in r),sum(x[1] for x in p0)))
    # sam szerszy tor ze starym wentylatorem
    Q,r,q,by=new_op('60x15',1,18,24); print('Nowy tor ze starym wentylatorem 60 mm: %.1f m3/h'%(Q*3600))
rep()
print('--- wrażliwość: współczynniki strat x 0,6 i x 1,6')
O=list(OLD)
for k in (.6,1.6):
    b.KS=k; OLD[:]=[(s[0],s[1],s[2]*k,*s[3:]) for s in O]
    q0=oper('60x15',OLD); Q=new_op('80x25',1,18,24); G0=cool(q0,.06,.14,.008)[0]; G=new_G(Q[2],18,24)[0]
    lo,hi=.1,2.
    for _ in range(40):
        m=(lo+hi)/2; lo,hi=(m,hi) if new_G(new_op('80x25',m,18,24)[2],18,24)[0]<G0 else (lo,m)
    print(k,'przed %.1f, po %.1f m3/h (x%.1f), odbiór x%.2f, równe chłodzenie przy %.0f obr/min, %.1f dB(A)'%(q0*3600,Q[0]*3600,Q[0]/q0,G/G0,m*2200,noise('80x25',m)))
