import numpy as np
# OCV krzemowo-weglowe ogniwo 4,45 V (przyblizenie), CC 5 A, CV do 0,05C
s=np.array([0,.05,.1,.2,.3,.4,.5,.6,.7,.8,.9,1]);o=np.array([3.0,3.35,3.5,3.62,3.70,3.77,3.85,3.95,4.06,4.18,4.30,4.44])
def run(Q,R,I,V=4.45,cut=.05,n=1,Pmax=1e9):
    q=0;t=0;m={};W=0;pk=0
    while True:
        u=np.interp(q/Q,s,o);i=min(I,(V-u)/R)
        if n*(u+i*R)*i>Pmax: i=Pmax/(n*(u+i*R))
        if i<cut*Q or q>=Q: break
        P=n*(u+i*R)*i;pk=max(pk,P);W+=P*5/3600;q+=i*5/3600;t+=5
        for a in(.5,.8,.95):
            if q/Q>=a and a not in m:m[a]=round(t/60)
    return m,'koniec',round(t/60),'min przy',round(q/Q*100),'% szczyt',round(pk,1),'W',round(W,1),'Wh'
for d in(1,2.0): # efektywny opor (omowy + polaryzacja)
    print('opor x',d)
    print(' 1S 10,0 Ah 5 A',run(10,.020*d,5))
    print(' 2S 4,8 Ah 5 A ',run(4.8,.042*d,5,n=2))
    print(' 2S 4,8 Ah, 27 W do baterii',run(4.8,.042*d,5,n=2,Pmax=27))
