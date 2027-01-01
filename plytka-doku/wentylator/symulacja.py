# Uproszczony model ciepła: procesor i telefon (200 J/K), radiator (43 J/K), powietrze 25 °C. Kalibracja: 8 W i pełne obroty dają plecki ok. +19 °C.
import ctypes as c,subprocess,os,sys
d=os.path.dirname(os.path.abspath(__file__));so='/tmp/libwent.so';subprocess.check_call(['gcc','-O2','-Wall','-Wextra','-Werror','-shared','-fPIC','-o',so,d+'/wentylator.c'])
class We(c.Structure): _fields_=[('t',c.c_float),('ok',c.c_int),('cpu',c.c_float),('sys',c.c_int),('rpm',c.c_float)]
class St(c.Structure): _fields_=[('k',c.c_int),('czas',c.c_uint32),('bo',c.c_uint32),('aw',c.c_int),('pwm',c.c_float)]
L=c.CDLL(so);L.went_krok.restype=c.c_float
def sim(P,N,Ta=25.,sysok=1,ntc=lambda t:1,zablok=lambda t:0,zawsze=None):
    s=St();L.went_start(c.byref(s));tel=rad=Ta;rpm=0;o=[]
    for t in range(N):
        p=P(t);cpu=tel+2.2*p
        w=We(rad,ntc(t),cpu,sysok,rpm);u=L.went_krok(c.byref(s),c.byref(w)) if zawsze is None else zawsze
        cel=0 if u<.1 or zablok(t) else 2200*max(.18,u);rpm+=(cel-rpm)*.4
        G=.10+.45*(rpm/2200)**.8
        q=(tel-rad)/1.6;tel+=(p-q-.13*(tel-Ta))/200;rad+=(q-G*(rad-Ta))/43
        o.append((t,p,tel,rad,cpu,u,rpm,s.aw))
    return o
ile=lambda o:sum(1 for a,b in zip(o,o[1:]) if b[5]>0 and a[5]==0)
def opis(n,o): print(f"{n}: wentylator stoi {100*sum(1 for q in o if q[5]==0)/len(o):.0f}% czasu, włączeń {ile(o)}, plecki najwyżej {max(q[2] for q in o):.0f} °C, radiator {max(q[3] for q in o):.0f} °C, średnie PWM w pracy {100*sum(q[5] for q in o)/max(1,sum(1 for q in o if q[5]>0)):.0f}%")
lekka=lambda t:2.+(6. if t%300<15 else 0)          # przeglądarka i tekst: 2 W, co 5 minut krótki skok do 8 W
dzien=lambda t:lekka(t) if t<2400 or t>=4800 else 10. # 40 min lekko, 40 min mocno, 40 min lekko
if __name__=='__main__':
    opis('Lekka praca, 2 godziny, pokój 25 °C',sim(lekka,7200));opis('Lekka praca, pokój 30 °C',sim(lekka,7200,30.))
    for p in(4,6,8,10): opis(f'Stałe {p} W przez 2 godziny',sim(lambda t:p,7200))
    g=sim(dzien,7200);opis('Lekko, 40 minut po 10 W, znów lekko',g);opis('To samo bez odczytu z systemu',sim(dzien,7200,sysok=0))
    a=sim(lambda t:8.,1200,ntc=lambda t:t<600);print('Odłączony czujnik: po 600 s PWM',a[601][5]);b=sim(lambda t:8.,2400,zablok=lambda t:1200<t<1260);print('Zablokowane śmigło: alarm',any(q[7] for q in b[1200:1270]),'po ruszeniu znika',not b[-1][7])
    import matplotlib;matplotlib.use('Agg');import matplotlib.pyplot as plt
    f,(x,y)=plt.subplots(2,1,figsize=(11,5.6),sharex=True,height_ratios=[2,1]);T=[q[0]/60 for q in g]
    x.plot(T,[q[2] for q in g],color='#c8643a',lw=2);x.plot(T,[q[3] for q in g],color='#3b6ea5',lw=2);x.axhline(38,color='#999',lw=.8,ls='--');x.axhline(33,color='#999',lw=.8,ls='--')
    x.text(119,38.4,'start 38 °C',ha='right',fontsize=10,color='#666');x.text(1,33.4,'stop 33 °C',fontsize=10,color='#666');i=3600;x.text(60,g[i][2]+1,'plecki telefonu przy procesorze',color='#c8643a',fontsize=11,ha='center',va='bottom');x.text(60,g[i][3]-1.3,'radiator',color='#3b6ea5',fontsize=11,ha='center',va='top')
    x.set_ylabel('temperatura (°C)');y.fill_between(T,[q[6] for q in g],color='#8fb3c9');y.set_ylabel('obroty na minutę');y.set_xlabel('czas (min)');y.set_xlim(0,120);y.set_ylim(0,2300)
    for t,a,b in(('lekka praca',0,40),('10 W',40,80),('lekka praca',80,120)): y.text((a+b)/2,2050,t,ha='center',fontsize=10.5,color='#444')
    for q in(x,y): [q.spines[k].set_visible(False) for k in('top','right')]
    plt.tight_layout();plt.savefig(sys.argv[1] if len(sys.argv)>1 else 'wentylator.png',dpi=120)
