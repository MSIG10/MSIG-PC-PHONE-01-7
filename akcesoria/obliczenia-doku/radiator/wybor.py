from radiator import *
import sys
# żebro podpory: v 46-85, grubość 2 mm, opór tarcia i kształtu dodany do C
def tot(n,Nf,t,Hf,Rk,hk=1.,**k):
    c=C0
    for _ in range(12):
        Q,q=oper(c,n); d,ht,h,v1=rad(q,Nf,t,Hf,base=.0025); v=q/(.073*.019); rib=.02*2*.040/.037*.5*RHO*v*v*.5+.05*(2/73)*.5*RHO*v*v+.5*RHO*v*v*((73/71)**2-1)*.2
        c=C0+(d+rib)/q**2
    f=(q/(R0['q']/3600))**.75
    T=temp2(R0['V'],R0['H']*f,sink=(-35.5,35.5,86,136,Rk,ht*hk),**k)[0]
    return Q*3600,Q/QM/n,d,rib,T
def eq(Ttar,*a,**k):
    lo,hi=.15,1.
    for _ in range(9):
        m=(lo+hi)/2
        if tot(m,*a,**k)[4]>Ttar: lo=m
        else: hi=m
    return hi
if __name__=='__main__':
    T0=ev('t0')[4]; T7=ev('t0',.7)[4]; print('t0',T0,T7)
    for Nf,t,Hf in ((11,.001,.010),(11,.001,.012),(11,.001,.014),(11,.001,.016),(15,.001,.012)):
        a=tot(1,Nf,t,Hf,.004); b=tot(.7,Nf,t,Hf,.004); print(Nf,Hf,'went %.1f %.0f%% rad %.2f Pa żebro %.2f Pa T %.1f | 70%% %.1f'%(a[0],100*a[1],a[2],a[3],a[4],b[4]),'| zły styk %.1f %.1f'%(tot(1,Nf,t,Hf,.01)[4],tot(.7,Nf,t,Hf,.01)[4]),'| h/2 %.1f'%tot(1,Nf,t,Hf,.004,.5)[4], '| bez etui %.1f vs %.1f'%(tot(1,Nf,t,Hf,.004,rcase=0)[4],temp2(R0['V'],R0['H']*(oper(C0,1)[1]*3600/R0['q'])**.75,rcase=0)[0]))
