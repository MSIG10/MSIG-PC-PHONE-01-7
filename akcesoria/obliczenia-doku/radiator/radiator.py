from ocena import *
R0=pickle.load(open('t0.pkl','rb')); C0=R0['pin']/(R0['q']/3600)**2
NU,KA=1.6e-5,.0262
def seg(V,Dh,L):
    Re=V*Dh/NU; xp=L/Dh/Re; f=max(64/Re, .316/Re**.25 if Re>2300 else 0)*1.0
    fa=f*L/Dh+ (1.2 if Re<2300 else .3)*(1-math.exp(-xp/.02)) # dodatek na rozbieg
    Gz=Re*.71*Dh/L; nl=(5.5**3+(1.85*Gz**(1/3))**3)**(1/3); nt=.0214*(max(Re,1)**.8-100)*.71**.4*(1+(Dh/L)**(2/3)) if Re>1000 else 0
    return fa,max(nl,nt)*KA/Dh
def rad(q,Nf,t,Hf,L=.050,W=.071,depth=.0223,base=.0025):
    De=depth-base; gap=De-Hf; s=(W-Nf*t)/Nf
    A1=Nf*s*Hf; Dh1=4*s*Hf/(2*Hf+s*(2 if gap<=1e-6 else 1)); A2=.073*gap+.002*Hf; Dh2=4*A2/(.073+Nf*0+2*gap) if gap>1e-6 else 1
    def dp1(v): fa,h=seg(v,Dh1,L); return (fa+.35+ (Nf*t/W)**2)*.5*RHO*v*v,h
    def dp2(v): fa,h=seg(v,Dh2,L); return fa*.5*RHO*v*v
    if gap<=1e-6: v=q/A1; d,h=dp1(v); v1=v
    else:
        lo,hi=0.01,q/A1
        for _ in range(50):
            v1=(lo+hi)/2; v2=(q-v1*A1)/A2; d,h=dp1(v1)
            # wspólne ciśnienie: Bernoulli z tej samej głowicy
            if d+.0>dp2(v2): hi=v1
            else: lo=v1
    m=math.sqrt(2*h/(200*t)); eta=math.tanh(m*Hf)/(m*Hf)
    v0=q/(.073*depth); ht=h*(eta*2*Hf*Nf+(W-Nf*t))/W
    # nagrzanie powietrza w szczelinach
    C=1006*RHO*A1*v1; UA=ht*W*L; ht=C*(1-math.exp(-UA/C))/(W*L)
    return d,ht,h,v1
def total(n,Nf,t,Hf,Rk=.0025,**k):
    c=C0
    for _ in range(12):
        Q,q=oper(c,n); d,ht,h,v1=rad(q,Nf,t,Hf); c=C0+max(d-.25*.5*RHO*0,0)/q**2
    f=(q/(R0['q']/3600))**.75
    T=temp2(R0['V'],R0['H']*f,sink=(-35.5,35.5,88,138,Rk,ht),**k)[0]
    return Q*3600,Q/QM/n,d,ht,v1,T
if __name__=='__main__':
    print('bez radiatora',ev('t0')[4],ev('t0',.7)[4])
    for Nf,t,Hf in ((6,.0012,.012),(8,.0012,.012),(10,.001,.012),(12,.001,.012),(8,.0012,.016),(10,.001,.016),(12,.001,.016),(6,.0012,.0198),(8,.0012,.0198),(10,.001,.0198),(12,.001,.0198)):
        a=total(1.,Nf,t,Hf); b=total(.7,Nf,t,Hf); print(Nf,t*1e3,Hf*1e3,'went %.1f (%.0f%%) dp %.2f Pa h* %.0f v %.1f CPU +%.1f | 70%%: +%.1f'%(a[0],100*a[1],a[2],a[3],a[4],a[5],b[5]))
    for Rk in (.0005,.005,.01): print('styk',Rk,total(1.,10,.001,.016,Rk)[5],total(.7,10,.001,.016,Rk)[5])
