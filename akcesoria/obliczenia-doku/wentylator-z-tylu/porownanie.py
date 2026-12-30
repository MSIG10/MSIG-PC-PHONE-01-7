# Nowy dok z wentylatorem z tyłu kontra dotychczasowy: przepływ, podział powietrza, temperatura procesora
# Najpierw uruchom w tym katalogu tyl.py (wymaga OpenFOAM), powstaną pliki .pkl
import sys,os; TU=os.path.dirname(os.path.abspath(__file__))+os.sep; sys.path.insert(0,os.path.join(TU,'..','radiator'))
import wybor as W0
from radiator import *
K2=.5*RHO
HF=.014 # wysokość żeber
A_FAN=math.pi/4*(76e-3**2-30e-3**2)
def nowy(name,n=1.,Rk=.004,P=8.,slit=300e-6,der=.9,hk=1.,sink=True,**k):
    r=pickle.load(open(TU+name+'.pkl','rb')); D,DE=r['D'],r['DE']; q0=r['Q']; qu0=.85*q0
    c2d=float(r['pin'])/qu0**2*1.1+K2*.45/(.073*.090)**2*0 # 10% zapasu na tarcie bocznych ścian
    cin=K2*.6/A_FAN**2+K2*.25/A_FAN**2 # osłona z tyłu i kratka z przodu
    cdn=K2*(1.8/slit**2+1.5/(.0225*.070)**2) # okno w skrzynce i szczeliny przy hubie
    d=0.; q=qu0
    for _ in range(30):
        cu=c2d+d/q**2; cp=1/(1/math.sqrt(cu)+1/math.sqrt(cdn))**2; ct=cp+cin
        a,b,cc=ct,der*PM*n/QM,-der*PM*n*n; Q=(-b+math.sqrt(b*b-4*a*cc))/2/a
        q=Q*math.sqrt(cp/cu); qd=Q-q
        dd,ht,h,v1=rad(q*.88,11,.001,HF,depth=(D+.4*(DE-D))/1000,base=.0028); d=dd
        if not sink: d=0
    f=(Q/q0)**.75
    T=temp2(r['V'],r['H']*f,P=P,sink=(-35.5,35.5,86,136,Rk,ht*hk) if sink else None,**k)
    return dict(Q=Q*3600,up=q*3600,dn=qd*3600,proc=Q/QM/n,dp=dd,T=T[0],Tmax=T[1],ht=ht,wyl=q/(.073*DE/1000))
if __name__=='__main__':
    s=lambda e:' '.join(f'{k}={v:.2f}' for k,v in e.items())
    a=W0.tot(1,11,.001,.014,.004); b=W0.tot(.7,11,.001,.014,.004); c=W0.tot(1,11,.001,.014,.01)
    print('obecny: went %.1f m3/h, +%.1f, 70%% +%.1f, słaby styk +%.1f'%(a[0],a[4],b[4],c[4]))
    for m in ('a18','a22','a26','a30'):
        print(m,s(nowy(m))); print('   70%',s(nowy(m,.7)))
        print('   słaby styk +%.1f, h/2 +%.1f, bez radiatora +%.1f, bez etui +%.1f, wąskie szczeliny 150 mm2 +%.1f'%(nowy(m,Rk=.01)['T'],nowy(m,hk=.5)['T'],nowy(m,sink=False)['T'],nowy(m,rcase=0)['T'],nowy(m,slit=150e-6)['T']))
