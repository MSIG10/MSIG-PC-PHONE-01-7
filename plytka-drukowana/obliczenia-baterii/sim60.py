# Ładowanie dwóch ogniw: czas i ciepło w jednym modelu (2D, stan nieustalony). Szacunek, nie pomiar.
import numpy as np,scipy.sparse as sp,scipy.sparse.linalg as sl
W,H=80,167;X,Z=np.meshgrid(np.arange(W)-39.5,np.arange(H)+.5)
s=np.array([0,.05,.1,.2,.3,.4,.5,.6,.7,.8,.9,1]);o=np.array([3.0,3.35,3.5,3.62,3.70,3.77,3.85,3.95,4.06,4.18,4.30,4.44])
bat=(abs(X)<36)&(Z>14.5)&(Z<96.9);full=(abs(X)<35.5)&(Z>20)&(Z<144);win=(abs(X)<30.5)&(Z<87.2)
rail=(abs(X)>38)|(Z<2)|(Z>165);gap=((abs(Z-9)<1)|(abs(Z-158)<1))&(abs(X)>38)
soc=(X>-8)&(X<19.5)&(Z>106)&(Z<133)
# miejsca układów
TOP=(X>21)&(X<30)&(Z>111)&(Z<116)           # dzisiejsza ładowarka na płycie głównej
BOT=(abs(X)<13)&(Z>8.3)&(Z<13)              # środek płytki dolnej
SUB=(abs(X)<34)&(Z>3.3)&(Z<13)
kt=np.full((H,W),0.3*0.55e-3+160*0.8e-3*0.5)
kt+=(full&~win)*(5000*0.4e-3+0.1); kt+=bat*0.15; kt+=(rail&~gap)*130*12.5e-3*0.5; kt+=SUB*0.05
g2=((abs(X)>30.5)&(abs(X)<36)&(Z>13)&(Z<87))*0.1; kt+=g2
n=W*H;ix=np.arange(n).reshape(H,W);r=[];c=[];v=[]
for a,b,A,B in((ix[:,:-1],ix[:,1:],kt[:,:-1],kt[:,1:]),(ix[:-1],ix[1:],kt[:-1],kt[1:])):
    g=2*A*B/(A+B);a,b,g=a.ravel(),b.ravel(),g.ravel();r+=[a,b,a,b];c+=[a,b,b,a];v+=[g,g,-g,-g]
G=sp.csr_matrix((np.concatenate(v),(np.concatenate(r),np.concatenate(c))),shape=(n,n))
C=np.full((H,W),1.);C=C/C.sum()*0.5*190;C+=bat/bat.sum()*130;C+=(rail/rail.sum())*50;C+=((Z>98)&(Z<160)&(abs(X)<36))/(((Z>98)&(Z<160)&(abs(X)<36)).sum())*45
print('pojemność cieplna',C.sum().round(),'J/K')
dt=10.
def solver(h):
    L=G+sp.identity(n)*(2*h*1e-6)
    return sl.splu((L+sp.diags(C.ravel()/dt)).tocsc())
LU={10:solver(10)}
def q(P,m): return P*m.ravel()/m.sum()
def run(Pmax,Imax,R,chip,where,Ta=25,Tlim=45,Q=4.8,h=10,work=0.,Rp=.010,Pin=None,Iin=None,ratio=2,n2=2):
    """R: opór jednego ogniwa; chip(P,I): straty układu; n2=2 dwa ogniwa; prąd I na ogniwo"""
    T=np.zeros(n);x=0.;t=0;m={};full60=0;pk=0;Tm=0;loss=[];Tch=0;tt=[]
    while t<4*3600:
        u=np.interp(x,s,o);i=min(Imax,(4.45-u)/R)
        i=min(i,(-u+np.sqrt(u*u+4*R*Pmax/2))/(2*R))
        tb=Ta+T[bat.ravel()].max();i*=np.clip((Tlim-tb)/2.,0.05,1)
        if (x>=.995) or ((4.45-u)/R<.05*Q): break
        P=2*(u+i*R)*i;pc=chip(P,i);pr=Rp*i*i
        S=q(2*R*i*i+pr*.5,bat)+q(pc+pr*.5,where)+q(.3,soc)+(q(work,soc) if work else 0)
        T=LU[h].solve(C.ravel()/dt*T+S);t+=dt;x+=i*dt/3600/Q
        pk=max(pk,P);full60+=dt*(P>=.97*Pmax);Tm=max(Tm,Ta+T[bat.ravel()].max());Tch=max(Tch,Ta+T[where.ravel()].max());loss.append(2*R*i*i+pc+pr)
        for a in(.5,.8):
            if x>=a and a not in m:m[a]=round(t/60)
    return dict(m,pelna=round(t/60),szczyt=round(pk),pelna_moc_min=round(full60/60),bat_max=round(Tm,1),uklad_max=round(Tch,1),straty_max=round(max(loss),1))
buck=lambda P,i:.3+.065*P                  # BQ25798, przetwornica z cewką
sc=lambda P,i:.10+.0035*0+P*(.012+.0016*i) # BQ25980: 98,6% szczyt, ok. 97,5% przy 8 A (założenie)
if __name__=='__main__':
    for R,name in((.025,'ogniwa szybkie 25 mΩ'),(.042,'ogniwa typowe 42 mΩ'),(.06,'ogniwa słabsze 60 mΩ')):
        for Ta in(25,30):
            print('==',name,'otoczenie',Ta)
            print(' 40 W BQ25798 na górze      ',run(44,5,R,buck,TOP,Ta))
            print(' 40 W BQ25798 na dole       ',run(44,5,R,buck,BOT,Ta))
            print(' 50 W pompa ładunku na dole ',run(50,6.5,R,sc,BOT,Ta))
            print(' 60 W przetwornica na dole  ',run(60,8,R,lambda P,i:.4+.045*P,BOT,Ta))
            print(' 60 W pompa ładunku na górze',run(60,8,R,sc,TOP,Ta))
            print(' 60 W pompa ładunku na dole ',run(60,8,R,sc,BOT,Ta))
