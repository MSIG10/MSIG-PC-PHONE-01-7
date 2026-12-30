exec(open('heat.py').read().split("for keff in(3000,8000):")[0])
bat=(abs(X)<36)&(Z>14.5)&(Z<96.9); chg=(X>21)&(X<30)&(Z>111)&(Z<116)
for keff in(3000,8000):
    kc=keff*0.4e-3; new=(full&~win)*(kc+gr)
    for n,ps in {'1S 20 W':[(2.4,chg),(0.5,bat)],'2S 40 W':[(2.9,chg),(1.7,bat)],'2S 40 W + praca 4 W':[(2.9,chg),(1.7,bat),(4.1,soc1)],'2S 28 W + praca 4 W':[(1.9,chg),(0.8,bat),(4.1,soc1)],'praca 6 W':[(6.1,soc1)]}.items():
        T=run(new,ps); print(keff,n,'maks',T.max().round(1),'bateria sr',T[bat].mean().round(1),'maks',T[bat].max().round(1))
print('--- ile ladowania przy pracy 4 W, bateria maks +20')
kc=5000*0.4e-3; new=(full&~win)*(kc+gr)
for P in(0,5,10,15,20,28):
    I=P/7.7; T=run(new,[(0.3*(P>0)+.065*P,chg),(I*I*.068,bat),(4.1,soc1)]); print(P,'W',T[bat].mean().round(1),T[bat].max().round(1))
