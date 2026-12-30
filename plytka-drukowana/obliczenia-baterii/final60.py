from sim60 import *
NEW=(X>21)&(X<33)&(Z>104.5)&(Z<110.5)
par=lambda P,i:.2+P*.033      # dwa układy 4:1 PCA9485 (96,8% wg NXP przy 8 A), dla porównania połączenia równoległego
def show(n,d): print(f'  {n:46s}',{k:(float(v) if hasattr(v,"item") else v) for k,v in d.items()})
for R in(.025,.042,.06):
    for Ta in(25,30):
        print(f'== opór ogniwa {R*1000:.0f} mΩ, otoczenie {Ta} °C')
        show('teraz: 40 W, BQ25798 na górze',run(44,5,R,buck,TOP,Ta))
        show('teraz, ale układ na dole',run(44,5,R,buck,BOT,Ta))
        show('szeregowo 60 W, BQ25980 na górze',run(60,8,R,sc,NEW,Ta))
        show('szeregowo 60 W, BQ25980 na dole',run(60,8,R,sc,BOT,Ta,Rp=.013))
        show('równolegle 60 W, 2x układ 4:1 na górze',run(60,8,R,par,NEW,Ta,Rp=.020))
        show('równolegle 60 W, 2x układ 4:1 na dole',run(60,8,R,par,BOT,Ta,Rp=.026))
        show('zasilacz PPS 65 W (3,25 A): 50 W, na górze',run(50,6.5,R,sc,NEW,Ta))
        show('zasilacz PPS 45 W (3 A)',run(43,6,R,sc,NEW,Ta))
print('== praca procesora 4 W, otoczenie 25 °C, 42 mΩ')
for n,a in {'teraz':(44,5,.042,buck,TOP),'BQ25980 na górze':(60,8,.042,sc,NEW),'BQ25980 na dole':(60,8,.042,sc,BOT)}.items(): show(n,run(*a,work=4.))
