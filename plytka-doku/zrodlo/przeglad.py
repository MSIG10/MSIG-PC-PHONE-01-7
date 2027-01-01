# Sprawdza, czy każda funkcja doku ma swoje połączenia. Kondensatory sprzęgające i dławiki traktuje jak przewód.
import re,collections
from parts import *
par={}
def f(n):
    while par.get(n,n)!=n: n=par[n]
    return n
def un(a,b): par[f(a)]=f(b)
for c in P:
    if c['ref'][:2]=='CA':
        for k,n in c['pins'].items():
            if k.startswith('IN'): un(n,c['pins']['OUT'+k[2:]])
    if c['ref'][0]=='L': un(*c['pins'].values())
N=lambda r,w='.':{f(n) for k,n in C[r]['pins'].items() if n!='GND' and (re.search(w,n) or re.search(w,k))}
def razem(a,b,w='.'): return bool(N(a,w)&N(b,w))
# 1. Szybkie pary: dokładnie jeden nadajnik i jeden odbiornik, zachowana biegunowość
OUTP={'U2':r'^(TX[12]|SSRX|DP\d)','U1':r'^(UPTX|P\dTX)','U4':r'^(RX|TX1|TX2)[+-]','U3':r'^(D[012]|CK)[+-]','U5':r'^TX','U22':r'^(TT|RT)'}
INP={'U2':r'^(RX[12]|SSTX)','U1':r'^(UPRX|P\dRX)','U4':r'^(TX|RX1|RX2)[+-]','U3':r'^L\d','U5':r'^RX','U22':r'^(TR|RR)'}
drv=collections.defaultdict(list);rcv=collections.defaultdict(list)
for T,S in((OUTP,drv),(INP,rcv)):
    for r,w in T.items():
        for k,n in C[r]['pins'].items():
            if re.search(w,k): S[f(n)].append((r+'.'+k,k[-1]))
for k,n in list(C['J1']['pins'].items())+list(C['J2']['pins'].items()): # telefon nadaje na TX i odbiera na RX
    if re.match(r'(TEL|EGT)_TX',n): drv[f(n)].append(('telefon '+n,n[-1]))
    if re.match(r'(TEL|EGT)_RX',n): rcv[f(n)].append(('telefon '+n,n[-1]))
TXP={'A2':'+','A3':'-','B2':'+','B3':'-'};RXP={'A11':'+','A10':'-','B11':'+','B10':'-'}
for j in('J3','J6','J9'):
    for k,z in TXP.items(): rcv[f(C[j]['pins'][k])].append((j+'.'+k,z))
    for k,z in RXP.items(): drv[f(C[j]['pins'][k])].append((j+'.'+k,z))
for k,z in(('9','+'),('8','-')): rcv[f(C['J7']['pins'][k])].append(('J7.'+k,z))
for k,z in(('6','+'),('5','-')): drv[f(C['J7']['pins'][k])].append(('J7.'+k,z))
for k,z in zip(('1','3','4','6','7','9','10','12'),'+-'*4): rcv[f(C['J5']['pins'][k])].append(('J5.'+k,z))
zle=[(n,drv.get(n),rcv.get(n)) for n in set(drv)|set(rcv) if len(drv.get(n,[]))!=1 or len(rcv.get(n,[]))!=1 or drv[n][0][1]!=rcv[n][0][1]]
print(f'Szybkie pary: {len(set(drv)|set(rcv))//2} par, każda ma jeden nadajnik i jeden odbiornik, biegunowość zachowana' if not zle else f'BŁĄD w parach: {zle}')
# Strony wtyczki: TX1 i RX1 portu muszą leżeć na stykach A2/A3 i B11/B10, TX2 i RX2 na B2/B3 i A11/A10
for j in('J6','J9'):
    q=C[j]['pins'];ok=q['A2'][:-1].endswith('TX1') and q['B11'][:-1].endswith('RX1') and q['B2'][:-1].endswith('TX2') and q['A11'][:-1].endswith('RX2');print(j,'strony wtyczki','w porządku' if ok else 'BŁĄD')
# 2. Funkcje
R=[('Telefon: USB 3.2 do huba przez rozdzielacz',[('J1','U2','TEL_TX'),('J1','U2','RX'),('U2','U1','UP'),('J1','U1','TEL_D')]),
('Telefon: obraz DisplayPort do HDMI',[('U2','U3','DPT?_'),('U3','U2','DP_HPD'),('U3','U7','DP_HPD'),('U3','J5','HDMI_D'),('U3','J5','HDMI_SCL'),('U3','J5','HDMI_HPD'),('U21','J5','HDMI_5V'),('U23','U3','FH_')]),
('Uzgadnianie USB-C z telefonem',[('J1','U8','TEL_CC'),('U8','U7','PD_CC'),('J1','U8','TEL_SBU'),('U8','U2','P_SBU'),('U7','U2','I2C_')]),
('Ładowanie telefonu 5 do 20 V',[('J4','U9','DCIN_VBUS'),('J4','U9','DCIN_CC'),('U9','U11','VSYS'),('U11','U12','V_LAD'),('U12','W1','TEL_VBUS'),('U7','U11','EN_LAD'),('U7','U12','EN_TEL'),('U7','U11','I2C_')]),
('Dok bez zasilacza, z 5 V telefonu',[('W1','U13','TEL_VBUS'),('U13','U10','V5'),('U13','U9','DCIN_JEST'),('U7','U13','ALARM')]),
('Szyna 5 V i napięcia układów',[('U9','U10','VSYS'),('U10','U18','V5'),('U10','U19','V5'),('U10','U20','V5'),('U18','U7','V3V3'),('U19','U1','V1V15'),('U20','U3','V1V2'),('U7','U19','EN_HUB'),('U7','U20','EN_HDMI')]),
('USB-C z tyłu',[('U1','J6','CT_'),('U1','J6','CT_CC'),('U1','J6','CT_D'),('U15','J6','CT_VBUS'),('U1','U15','CT_EN'),('U1','U15','CT_OC'),('Q1','J6','CT_CC'),('U1','Q1','VC_')]),
('USB-C z boku',[('U1','U4','H2_'),('U4','J9','CB_CC'),('U4','J9','RX'),('U1','J9','CB_D'),('U16','J9','CB_VBUS'),('U1','U16','CB_EN')]),
('USB-A',[('U1','J7','UA_'),('U1','J7','UA_D'),('U14','J7','UA_VBUS'),('U1','U14','UA_EN')]),
('Ethernet',[('U1','U5','P4[TR]|^[TR]X'),('U1','U5','LAN_D_USB'),('U5','J8','LAN_A'),('U5','J8','LAN_D[+-]'),('U5','Y2','X20')]),
('Jack 3,5 mm z mikrofonem',[('U1','U6','DZW'),('U6','C4','DZ_L'),('C4','J10','SL_L'),('C4','J10','SL_P'),('C4','J10','MIK'),('U6','C4','MIK_C')]),
('Port USB4 / eGPU: telefon, układ odnawiający, gniazdo',[('J2','U22','EGT_TX'),('J2','U22','RX1'),('U22','J3','TX1'),('U22','J3','EGR_RX'),('J2','U22','EGT_SBU'),('U22','J3','EGR_SBU'),('J2','J3','EG_CC'),('J2','J3','EG_D'),('U7','J3','EG_CC'),('U7','U22','I2C2'),('U22','U24','FR_')]),
('5 V do 3 A na porcie USB4 / eGPU',[('U10','U17','V5'),('U17','J3','EG_VBUS'),('U7','U17','EN_EGPU')]),
('Wentylator i czujnik temperatury',[('U10','J11','V5'),('U7','J11','WENT_PWM'),('U7','J11','WENT_OBR'),('U7','J12','NTC')]),
('Sterownik: temperatura procesora z systemu i wgrywanie programu',[('U1','U7','MCU_D'),('J13','U7','SWDIO'),('J13','U7','SWCLK'),('J13','U7','BOOT0')]),
('Resety po ustaleniu się napięć',[('U7','U1','RESET_HUB'),('U7','U3','RESET_HDMI'),('U7','U5','RESET_LAN'),('U7','U22','RESET_RT'),('U7','U10','PG_5V')]),
('Ochrona przed wyładowaniami na każdym gnieździe',[('D1','J3','EGR'),('D2','J3','EGR'),('D10','J3','EG_CC'),('D3','J6','CT'),('D4','J6','CT_CC'),('D5','J9','CB'),('D6','J9','CB_CC'),('D7','J7','UA'),('D8','J5','HDMI'),('D9','J5','HDMI')])]
ok=b=0
for t,q in R:
    z=[f'{x}-{y} ({w})' for x,y,w in q if not razem(x,y,w)];ok+=len(q)-len(z);b+=len(z);print(('w porządku ' if not z else 'BRAK       ')+t+('' if not z else ': '+', '.join(z)))
print(f'{len(R)} funkcji, {ok} połączeń jest, {b} brakuje')
# 3. Każdy układ ma masę i zasilanie
bez=[c['ref'] for c in P if c['ref'][0]=='U' and ('GND' not in c['pins'].values() or not any(re.match(r'V5|V3V3$|VSYS|V_LAD|TEL_VBUS|DCIN_VBUS',n) for n in c['pins'].values()))]
print('układy bez masy lub zasilania:',bez or 'brak')
# 4. Bilans prądu szyny 5 V (szacunek, prądy układów z kart producentów, reszta założona)
e=.9;v33=.031+.055+.09+.01+.25+.1+.05 ;hub=.41+4*.179;L=[('hub, rdzeń 1,15 V',hub*1.15/5/e),('HDMI 1,2 V (założone 0,5 A)',.5*1.2/5/e),('układy 3,3 V razem ok. %.2f A, rozdzielacz 0,2 A, USB4 0,25 A (założone)'%(v33+.2),(v33+.2)*3.3/5/e),('dźwięk',.037),('wentylator',.15),('HDMI 5 V',.055)]
s=sum(q for _,q in L);print('Pobór elektroniki z 5 V:');[print(f'  {a}: {q:.2f} A') for a,q in L];print(f'  razem {s:.2f} A, {5*s:.1f} W');T=s+1.5*3+3;print(f'  z portami 3 x 1,5 A i USB4 / eGPU 3 A: {T:.1f} A z 10 A przetwornicy, {5*T:.0f} W')
for z in(45,65,100): print(f'  zasilacz {z} W: dla telefonu zostaje ok. {min(45,max(0,z*.97-5*s/.94)*.96):.0f} W przy pustych portach, {min(45,max(0,z*.97-5*T/.94)*.96):.0f} W przy pełnych')
