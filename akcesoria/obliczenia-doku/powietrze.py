# Tor powietrza w doku: opory, przepływ, hałas i chłodzenie plecków telefonu. Szacunek 1D ze współczynnikami strat.
import math
RHO,CP,K,NU=1.17,1006.,0.026,1.6e-5
FANS={ # Qmax m3/s, pmax Pa, dB(A), rpm; dane producenta (hałas swobodnego wentylatora)
 '60x15':(23.4/3600,2.43*9.81,19.8,3500),
 '80x15':(38.2/3600,2.35*9.81,None,3000),
 '80x25':(55.5/3600,2.37*9.81,17.7,2200),
 '92x14':(50.5/3600,1.64*9.81,19.9,2200)}
def fric(A,P,L,Q):
    Dh=4*A/P; Re=Q/A*Dh/NU
    f=64/Re if Re<2300 else .316/Re**.25
    f*=1.5 if Re<2300 else 1.1 # szorstki wydruk
    return f*L/Dh
def h(A,P,L,Q):
    Dh=4*A/P; Re=Q/A*Dh/NU
    lam=(7.5**3+(1.849*(Re*.7*Dh/L)**(1/3))**3)**(1/3)*.75 # grzana jedna ściana
    tur=.0214*(max(Re,1)**.8-100)*.7**.4*(1+(Dh/L)**(2/3)) if Re>1000 else 0
    return max(lam,tur)*K/Dh
def path(segs,Q): # segs: (nazwa, A m2, K, [P,L]) 
    r=[]
    for s in segs:
        n,A,k=s[:3]; kk=k+(fric(A,s[3],s[4],Q) if len(s)>3 else 0)
        r.append((n,.5*RHO*(Q/A)**2*kk))
    return r
def oper(fan,segs,n=1.,bypass=None):
    Qm,pm,_,_=FANS[fan]
    lo,hi=1e-6,Qm*n
    for _ in range(80):
        Q=(lo+hi)/2; avail=pm*n*n*(1-Q/(Qm*n))
        if sum(x[1] for x in path(segs,Q))>avail: hi=Q
        else: lo=Q
    return Q
def cool(Q,W,L,d,rc=.005): # przewodność plecki-powietrze W/K, etui 1 mm TPU
    A=W*d; P=2*(W+d); U=1/(1/h(A,P,L,Q)+rc); C=RHO*CP*Q
    return C*(1-math.exp(-U*W*L/C)),h(A,P,L,Q)
