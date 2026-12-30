# Porównanie toru powietrza: dok przed zmianą i po zmianie. Szacunek 1D ze współczynnikami strat, bez CFD i bez pomiarów.
import math,sys
from powietrze import FANS,RHO,CP,K,NU,fric,h,path,oper,cool
mm=1e-6
DIN=lambda A,Q:.5*RHO*(Q/A)**2
KS=1.; # mnożnik współczynników strat do sprawdzenia wrażliwości
OLD=[('szczelina pod dokiem 7,1 mm',math.pi*56*7.1*mm,1.),('kratka pod wentylatorem',1539*mm,.75),('komora 13 mm nad wentylatorem',1200*mm,1.),('przejście 56 x 7,2 mm',403*mm,.5,.1264,.032),('tunel 60 x 8 mm i wylot',480*mm,1.13,.136,.14)]
def depth(v,d1,d2):
    if v<46: return d1+(45-d1)*(46-v)/46 if v>0 else 45
    return d1+(d2-d1)*(v-46)/94
def new_dp(Q,d1,d2,feet=11.1,by=True):
    # Q: strumień przez wentylator; zwraca opory i podział strumienia
    win,sl=283*mm,371*mm; kb=1.5/win**2+1.6/sl**2
    r=[('szczelina pod dokiem',KS*DIN(math.pi*81*feet*mm,Q)),('osłona i kołnierz wlotu',KS*.4*DIN(3500*mm,Q))]
    def tun(q):
        W=.073; dp=[('kratka i lej nad wentylatorem',KS*.45*DIN(3720*mm,q))]
        fr=0; n=47
        for i in range(n):
            v=(i+.5)*3; d=depth(v,d1,d2)/1000; A=W*d; fr+=fric(A,2*(W+d),.003,q)*DIN(A,q)
        a1,a2=W*d1/1000,W*d2/1000
        dp+=[('tarcie w tunelu',fr),('rozszerzenie i wylot',KS*(1.05*DIN(a2,q)+.3*(DIN(a1,q)-DIN(a2,q))+.05*DIN(a1,q)))]
        return dp
    if not by: t=tun(Q); return r+t,Q,0
    lo,hi=0,1.
    for _ in range(50):
        m=(lo+hi)/2; p=sum(x[1] for x in tun(m*Q)); pb=KS*.5*RHO*kb*((1-m)*Q)**2
        if p>pb: hi=m
        else: lo=m
    return r+tun(m*Q),m*Q,(1-m)*Q
def new_op(fan,n,d1,d2,**k):
    Qm,pm=FANS[fan][:2]; lo,hi=1e-6,Qm*n
    for _ in range(60):
        Q=(lo+hi)/2
        if sum(x[1] for x in new_dp(Q,d1,d2,**k)[0])>pm*n*n*(1-Q/(Qm*n)): hi=Q
        else: lo=Q
    return Q,*new_dp(Q,d1,d2,**k)
def new_G(q,d1,d2,rc=.005):
    W=.073; C=RHO*CP*q; UA=0
    for i in range(47):
        v=(i+.5)*3; d=depth(v,d1,d2)/1000; A=W*d; hh=h(A,2*(W+d),.14,q); UA+=W*.003/(1/hh+rc)
    return C*(1-math.exp(-UA/C)),UA/(W*.141)
if __name__=='__main__':
    q0=oper('60x15',OLD); G0,U0=cool(q0,.060,.140,.008); print('przed: %.1f m3/h, %.0f%% swobodnego, %.1f Pa, G=%.3f W/K'%(q0*3600,100*q0/FANS['60x15'][0],sum(x[1] for x in path(OLD,q0)),G0))
    for fan in ('60x15','80x15','80x25'):
        for d1,d2 in ((14,14),(16,16),(16,22),(18,18),(18,24),(20,20),(20,26),(22,30)):
            Q,r,q,b=new_op(fan,1,d1,d2); G,U=new_G(q,d1,d2)
            lo,hi=.1,2.
            for _ in range(40):
                m=(lo+hi)/2; lo,hi=(m,hi) if new_G(new_op(fan,m,d1,d2)[2],d1,d2)[0]<G0 else (lo,m)
            print(fan,d1,d2,'went %.1f (%.0f%%) tunel %.1f bok %.1f G=%.3f | równe: %.0f%% obr, %.1f m3/h'%(Q*3600,100*Q/FANS[fan][0],q*3600,b*3600,G,100*m,new_op(fan,m,d1,d2)[2]*3600), '' if not FANS[fan][2] else '%.1f dB'%(FANS[fan][2]+50*math.log10(m)))
