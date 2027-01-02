# (ref, nazwa, płyta, strona R=tył/procesor F=przód/ekran, x0,x1,z0,z1, wysokość, pewność, {pin:sieć})
# pewność: P = gabaryt z dokumentacji, Z = gabaryt założony
C=[]
def a(ref,name,b,s,x0,x1,z0,z1,h,q,pins): C.append(dict(ref=ref,name=name,b=b,s=s,x0=x0,x1=x1,z0=z0,z1=z1,h=h,q=q,pins=pins))
M,D='glowna','dolna'
a('U1','Snapdragon X Plus X1P-42-100',M,'R',-36,22,15,73,3.0,'Z',{'DDR 0-3':'LPDDR5X_CH0_3','DDR 4-7':'LPDDR5X_CH4_7','UFS':'UFS4_2L','USB4 A':'USB4_A_SOC','USB4 B':'USB4_B_SOC','eUSB2 A':'EUSB2_A','eUSB2 B':'EUSB2_B','eDP':'EDP_4L','PCIe4':'PCIE4_WIFI','PCIe5':'PCIE5_MODEM','CSI tyl':'CSI_TYL','CSI przod':'CSI_PRZOD','Wybor aparatu':'WYBOR_APARATU','SPI NOR':'SPI_NOR','SPMI':'SPMI','I2C dotyk':'I2C_DOTYK','I2C czujniki':'I2C_CZUJNIKI','I2C retimery':'I2C_RETIMERY','I2C EC':'I2C_EC','SoundWire':'SWR_AMP','DMIC':'DMIC','UART BT':'UART_BT','Zegary':'ZEGARY','VDD rdzenie':'VDD_RDZENIE','VDD DDR/PHY':'VDD_PHY','VDD IO 1V8':'VREG_L15B_1V8','GND':'GND'})
a('U2','LPDDR5X 8 GB x64 (A)',M,'R',23.35,35.75,53.4,67.4,1.1,'P',{'Kanaly':'LPDDR5X_CH0_3','VDD1':'VREG_S4C_1V8','VDD2/Q':'VDD_DDR','GND':'GND'})
a('U3','LPDDR5X 8 GB x64 (B)',M,'R',23.35,35.75,38.6,52.6,1.1,'P',{'Kanaly':'LPDDR5X_CH4_7','VDD1':'VREG_S4C_1V8','VDD2/Q':'VDD_DDR','GND':'GND'})
a('U4','UFS 4.0 512 GB',M,'R',24.1,35.1,24.9,37.9,1.0,'P',{'M-PHY':'UFS4_2L','VCC 2V5':'VREG_L17B_2V5','VCCQ 1V2':'VREG_L2I_1V2','GND':'GND'})
a('J1','Zlacze baterii',M,'R',27,35.3,68.7,73.7,1.05,'Z',{'BAT+':'VBAT','Pomiar':'BAT_POMIAR','GND':'GND'})
# zasilanie rdzeni, pod kartą modemu
def ind(pref,x,z,cols,rows,net):
    n=0
    for i in range(cols):
        for j in range(rows):
            n+=1; a(f'{pref}{n}','Cewka 2,5 x 2,0',M,'F',x+i*2.7,x+i*2.7+2.5,z+j*2.2,z+j*2.2+2.0,1.0,'Z',{'1':net+'_SW','2':net})
a('U10','PMC8380 (d)',M,'F',-26.8,-20.8,48.5,54.5,0.9,'Z',{'VPH':'VPH_PWR','SW':'VDD_RDZENIE_SW','LDO':'VDD_PHY','SPMI':'SPMI','GND':'GND'}); ind('L10',-32.5,48.5,2,3,'VDD_RDZENIE')
a('U11','PMC8380 (e)',M,'F',6.8,12.8,48.5,54.5,0.9,'Z',{'VPH':'VPH_PWR','SW':'VDD_RDZENIE_SW','LDO':'VDD_PHY','SPMI':'SPMI','GND':'GND'}); ind('L11',13.2,48.5,2,3,'VDD_RDZENIE')
a('U12','PMC8380 (f)',M,'F',-10,-4,60.2,66.2,0.9,'Z',{'VPH':'VPH_PWR','SW':'VDD_DDR_SW','LDO':'VDD_PHY','SPMI':'SPMI','GND':'GND'}); ind('L12',-3.6,60.2,2,3,'VDD_DDR')
a('U13','PM8550VE (c)',M,'F',-25.3,-20.8,37,41.5,0.9,'Z',{'VPH':'VPH_PWR','SW':'VREG_S4C_1V8_SW','LDO':'VDD_PHY','SPMI':'SPMI','GND':'GND'}); ind('L13',-30.8,37,2,2,'VREG_S4C_1V8')
a('U14','PM8550VE (i)',M,'F',6.8,11.3,37,41.5,0.9,'Z',{'VPH':'VPH_PWR','SW':'VDD_PHY_SW','UFS 1V2':'VREG_L2I_1V2','SPMI':'SPMI','GND':'GND'}); ind('L14',11.7,37,2,2,'VDD_PHY')
a('U15','PM8550VE (j)',M,'F',-22,-17.5,60.2,64.7,0.9,'Z',{'VPH':'VPH_PWR','SW':'VREG_S5J_1V2_SW','LDO':'VDD_PHY','SPMI':'SPMI','GND':'GND'}); ind('L15',-27.6,60.2,2,2,'VREG_S5J_1V2')
a('C1','Pole kondensatorow procesora',M,'F',-20,6,33,55,0.6,'Z',{'VDD':'VDD_RDZENIE','VDD PHY':'VDD_PHY','GND':'GND'})
a('U16','PM8550',M,'F',3,10,60.2,67.2,0.9,'Z',{'VPH':'VPH_PWR','BOB SW':'VREG_BOB_SW','L15B 1V8':'VREG_L15B_1V8','L17B 2V5':'VREG_L17B_2V5','S4C 1V8':'VREG_S4C_1V8','S5J 1V2':'VREG_S5J_1V2','SPMI':'SPMI','Klawisze':'KLAWISZE_GLOSNOSC','GND':'GND'}); ind('L16',10.4,60.2,1,2,'VREG_BOB')
C[-1]['pins']={'1':'VREG_BOB_SW','2':'VREG_BOB'}; C[-3]['pins']['BOB']='VREG_BOB'
a('U17','PMK8550 (zegar, RTC, wlacznik)',M,'F',-33,-29,67.5,71.5,0.9,'Z',{'VPH':'VPH_PWR','Zegary':'ZEGARY','SPMI':'SPMI','Wlacznik':'KLAWISZ_ZASILANIA','Kwarc':'KWARC','GND':'GND'})
a('Y1','Kwarc',M,'F',-28.6,-26.6,71.4,73.0,0.6,'Z',{'X':'KWARC','GND':'GND'})
a('U18','PM8010 (aparaty)',M,'F',-28,-25,67.5,70.5,0.8,'Z',{'Wejscie':'APARATY_ZASILANIE_ODCINANE','Wyjscia':'APARATY_VDD','SPMI':'SPMI','GND':'GND'})
# ładowanie
for i,(n,z,lz) in enumerate((('A',67.5,64.6),('B',61.8,60.2))):
    a(f'U2{i}',f'SMB2360 ladowarka portu {n}',M,'F',15,20,z,z+5,0.9,'Z',{'VBUS':'VBUS_'+n,'VPH':'VPH_PWR','BAT':'VBAT','CC':'CC_'+n,'SW':f'LAD_{n}_SW','eUSB2':'EUSB2_'+n,'USB2':'USB2_'+n,'SPMI':'SPMI','GND':'GND'})
    a(f'L2{i}','Cewka ladowarki 4 x 4',M,'F',20.5,24.5,lz,lz+4,1.2,'Z',{'1':f'LAD_{n}_SW','2':'VPH_PWR'})
a('Q1','Klucz i pomiar baterii',M,'F',26,32,58.5,62.5,0.8,'Z',{'BAT+':'VBAT','Pomiar':'BAT_POMIAR','VPH':'VPH_PWR','GND':'GND'})
# USB4, ekran
for i,(n,x) in enumerate((('A',-9),('B',12.6))):
    a(f'U3{i}',f'PS8830 retimer USB4 {n}',M,'F',x,x+6,18.4,24.4,1.0,'P',{'Host':f'USB4_{n}_SOC','Port':f'USB4_{n}_PORT','SBU':'SBU_'+n,'I2C':'I2C_RETIMERY','3V3':'V3V3_SYS','Zegar':'ZEGARY','GND':'GND'})
a('J2','Tasma USB4 i zasilania do plytki dolnej',M,'F',-12,12,14.6,18,0.9,'Z',{'USB4 A':'USB4_A_PORT','USB4 B':'USB4_B_PORT','USB2 A':'USB2_A','USB2 B':'USB2_B','SBU A':'SBU_A','SBU B':'SBU_B','CC A':'CC_A','CC B':'CC_B','VBUS A':'VBUS_A','VBUS B':'VBUS_B','Glosnik':'GLOSNIK_DOL','Mikrofon':'DMIC','Mikr. VDD':'MIKROFONY_VDD','I2C':'I2C_CZUJNIKI','1V8':'VREG_L15B_1V8','VPH':'VPH_PWR','GND':'GND'})
a('U32','Mostek eDP na MIPI DSI',M,'F',-19.3,-11.3,20,28,1.0,'Z',{'eDP':'EDP_4L','DSI':'MIPI_DSI','1V8':'VREG_L15B_1V8','GND':'GND'})
a('J3','Zlacze ekranu',M,'F',-2,12,22,25,1.0,'Z',{'DSI':'MIPI_DSI','Dotyk':'I2C_DOTYK','ELVDD':'OLED_ZASILANIE','1V8':'VREG_L15B_1V8','GND':'GND'})
a('U33','Zasilanie OLED',M,'F',0,3,26,28.5,0.8,'Z',{'VPH':'VPH_PWR','SW':'OLED_SW','Wyj':'OLED_ZASILANIE','GND':'GND'})
a('L33','Cewka OLED',M,'F',3.4,5.9,26.2,28.2,1.0,'Z',{'1':'OLED_SW','2':'VPH_PWR'})
# łączność
a('U40','Wi-Fi 7 i Bluetooth (WCN7850)',M,'F',-33,-20,15,28,2.0,'Z',{'PCIe':'PCIE4_WIFI','UART':'UART_BT','3V3':'V3V3_SYS','1V8':'VREG_L15B_1V8','Antena':'ANT_WIFI','GND':'GND'})
a('J4','Gniazdo M.2 klucz B, modem 5G',M,'F',19.1,24.6,33,55,3.85,'Z',{'PCIe':'PCIE5_MODEM','UIM':'UIM_ESIM','3V3':'V3V3_MODEM','GND':'GND'})
a('H9','Slupek mocowania modemu',M,'F',-35.2,-31.4,42,46,1.75,'Z',{'GND':'GND'})
a('U41','eSIM MFF2',M,'F',27,33,32,37,0.9,'P',{'UIM':'UIM_ESIM','GND':'GND'})
a('U42','Przetwornica 3,3 V modemu',M,'F',13,16,25.4,28.4,0.8,'Z',{'VPH':'VPH_PWR','SW':'MODEM_SW','Wyj':'V3V3_MODEM','GND':'GND'})
a('L42','Cewka 4 x 4',M,'F',16.4,20.4,25.4,29.4,1.2,'Z',{'1':'MODEM_SW','2':'V3V3_MODEM'})
a('U43','Przetwornica 3,3 V systemu',M,'F',26.5,29.5,27.5,30.5,0.8,'Z',{'VPH':'VPH_PWR','SW':'SYS33_SW','Wyj':'V3V3_SYS','GND':'GND'})
a('L43','Cewka 2,5 x 2,0',M,'F',29.9,32.4,27.8,29.8,1.0,'Z',{'1':'SYS33_SW','2':'V3V3_SYS'})
# pozostałe
a('U50','Kontroler EC',M,'F',8.6,13.6,67.8,72.8,0.8,'Z',{'I2C':'I2C_EC','VPH':'VPH_PWR','Klawisze':'KLAWISZ_ZASILANIA','Stan suwaka':'SUWAK_STAN','GND':'GND'})
a('U51','SPI NOR 64 MB (UEFI)',M,'F',1.8,7.8,67.8,72.8,0.8,'Z',{'SPI':'SPI_NOR','1V8':'VREG_L15B_1V8','GND':'GND'})
a('U52','Wzmacniacz glosnika dolnego',M,'F',-3,0,68,71,0.6,'Z',{'SWR':'SWR_AMP','VPH':'VPH_PWR','Wyj':'GLOSNIK_DOL','GND':'GND'})
a('U53','Wzmacniacz glosnika gornego',M,'F',-7,-4,68,71,0.6,'Z',{'SWR':'SWR_AMP','VPH':'VPH_PWR','Wyj':'GLOSNIK_GORA','GND':'GND'})
a('U54','Akcelerometr i zyroskop',M,'F',-11,-8,68,70.5,0.86,'P',{'I2C':'I2C_CZUJNIKI','1V8':'VREG_L15B_1V8','GND':'GND'})
a('U55','Magnetometr',M,'F',-15,-13,68,70,0.6,'Z',{'I2C':'I2C_CZUJNIKI','1V8':'VREG_L15B_1V8','GND':'GND'})
a('J5','Tasma aparatow, glosnika i mikrofonu',M,'F',-35.7,-33.3,54.5,66.5,0.7,'Z',{'CSI tyl':'CSI_TYL','Wybor aparatu':'WYBOR_APARATU','CSI przod':'CSI_PRZOD','Aparaty':'APARATY_VDD','Glosnik':'GLOSNIK_GORA','Mikrofon':'DMIC','Mikr. VDD':'MIKROFONY_VDD','I2C':'I2C_CZUJNIKI','GND':'GND'})
a('J6','Tasma przyciskow i czytnika palca',M,'F',33,35.8,65,68,0.15,'Z',{'Zasilanie':'KLAWISZ_ZASILANIA','Glosnosc':'KLAWISZE_GLOSNOSC','I2C':'I2C_CZUJNIKI','1V8':'VREG_L15B_1V8','GND':'GND'})
a('S1','Wylacznik mikrofonow i aparatow',M,'F',33.5,36.4,42,54,3.05,'Z',{'Mikr. wej':'VREG_L15B_1V8','Mikr. wyj':'MIKROFONY_VDD','Apar. wej':'VREG_BOB','Apar. wyj':'APARATY_ZASILANIE_ODCINANE','Stan':'SUWAK_STAN'})
# płytka dolna
for n,x in (('A',-7.5),('B',7.5)):
    a('J1'+('1' if n=='A' else '2'),'Gniazdo USB-C port '+n,D,'R',x-4.4,x+4.4,8.3,9.4,0.3,'Z',{'VBUS':'VBUS_'+n+'_ZLACZE','CC':'CC_'+n+'_ZLACZE','SBU':'SBU_'+n+'_ZLACZE','USB2':'USB2_'+n,'USB4':'USB4_'+n+'_PORT','GND':'GND'})
for n,x in (('A',-18.4),('B',-15.75)):
    a('U6'+('0' if n=='A' else '1'),'Ochrona portu USB-C '+n,D,'R',x,x+2.6,5.8 if n=='A' else 8.9,(5.8 if n=='A' else 8.9)+2.6,0.6,'Z',{'VBUS wej':'VBUS_'+n+'_ZLACZE','VBUS wyj':'VBUS_'+n,'CC wej':'CC_'+n+'_ZLACZE','CC wyj':'CC_'+n,'SBU wej':'SBU_'+n+'_ZLACZE','SBU wyj':'SBU_'+n,'GND':'GND'})
a('U62','Sterownik wibracji',D,'R',-18.4,-16.2,9.2,11.4,0.6,'Z',{'I2C':'I2C_CZUJNIKI','VPH':'VPH_PWR','Wyj':'WIBRACJE','GND':'GND'})
a('MK1','Mikrofon dolny',D,'R',-17,-14,3.5,5.4,1.0,'Z',{'DMIC':'DMIC','VDD':'MIKROFONY_VDD','GND':'GND'})
a('M1','Styki silnika wibracji',D,'R',-24,-21,6,8,0.2,'Z',{'+/-':'WIBRACJE'})
a('LS1','Styki glosnika dolnego',D,'R',20,23,6,8,0.2,'Z',{'+/-':'GLOSNIK_DOL'})
a('J7','Zlacza anten Wi-Fi 2x',M,'F',-19.3,-15.3,15,17,0.9,'Z',{'Antena':'ANT_WIFI','GND':'GND'})

# --- wersja C: płyta w górnej części telefonu, kształt L ---
c={q['ref']:q for q in C}
for q in C:
    if q['b']==M: q['z0']+=72; q['z1']+=72
def mv(r,x0,z0,b=None,s=None):
    q=c[r]; w,h=q['x1']-q['x0'],q['z1']-q['z0']; q.update(x0=x0,x1=x0+w,z0=z0,z1=z0+h)
    if b: q['b']=b
    if s: q['s']=s
mv('U2',23.35,92.6);mv('U3',23.35,107.4);mv('U4',24.1,122.1);mv('J1',27,86.3)
mv('L20',20.5,134.4);mv('L21',20.5,130.2);mv('Q1',26,91.5);mv('J6',33,133.5)
mv('U40',-26.5,87);mv('U32',-11.5,87);mv('J7',-12,97.5);mv('U55',13,92);mv('S1',-36.4,101.5)
mv('U41',4.9,147,s='R');mv('U18',1.5,146,s='R');mv('U53',1.4,150,s='R');mv('U54',1.4,153.5,s='R')
c['J5'].update(x0=-1.6,x1=8,z0=147,z1=149.4,name='Tasma aparatow i mikrofonu gornego')
c['J5']['pins']={'CSI glowny':'CSI_GLOWNY','CSI szeroki':'CSI_SZEROKI','CSI przod':'CSI_PRZOD','Aparaty':'APARATY_VDD','Mikrofon':'DMIC','Mikr. VDD':'MIKROFONY_VDD','I2C':'I2C_CZUJNIKI','GND':'GND'}
a('U56','Przelacznik MIPI 2:1 tylnych aparatow',M,'R',-1.5,1,147,149.5,0.6,'Z',{'Procesor':'CSI_TYL','Glowny':'CSI_GLOWNY','Szeroki':'CSI_SZEROKI','Wybor':'WYBOR_APARATU','1V8':'VREG_L15B_1V8','GND':'GND'})
a('LS2','Styki glosnika gornego',M,'F',8.2,11.2,152,154,0.2,'Z',{'+/-':'GLOSNIK_GORA'})
mv('U30',-19.2,6.7,D,'F');mv('U31',13.2,6.7,D,'F')
J={k:v for k,v in c['J2']['pins'].items() if k not in('USB4 A','USB4 B')}
def side(n,extra):
    p={'USB4':f'USB4_{n}_SOC','USB2':'USB2_'+n,'SBU':'SBU_'+n,'CC':'CC_'+n,'VBUS':'VBUS_'+n,'I2C ret.':'I2C_RETIMERY','Zegar':'ZEGARY','3V3':'V3V3_SYS','GND':'GND'}
    p.update({k:J[k] for k in extra}); return p
PA=side('A',('Mikrofon','Mikr. VDD','I2C','VPH')); PB=side('B',('Glosnik','1V8'))
c['J2'].update(name='Tasma lewa: port A',x0=-35.5,x1=-27,z0=86.2,z1=89.6,pins=PA)
a('J8','Tasma prawa: port B',M,'F',27,35.5,86.2,89.6,0.9,'Z',PB)
a('J13','Tasma lewa: port A',D,'F',-29,-20,9.7,12.9,0.9,'Z',dict(PA))
a('J14','Tasma prawa: port B',D,'F',20,29,9.7,12.9,0.9,'Z',dict(PB))
OUT=[(-36.5,85.6),(36.5,85.6),(36.5,87.35),(35.95,87.35),(35.95,92.65),(36.5,92.65),(36.5,117.35),(35.95,117.35),(35.95,122.65),(36.5,122.65),(36.5,145.2),(11.5,145.2),(11.5,160.3),(-5.3,160.3),(-5.3,145.2),(-36.5,145.2),(-36.5,122.65),(-35.95,122.65),(-35.95,117.35),(-36.5,117.35),(-36.5,92.65),(-35.95,92.65),(-35.95,87.35),(-36.5,87.35)]
HOLES=[(24.3,141.3,1.6),(24.3,88.7,1.6),(31.7,140.5,1.6),(-3.6,151.9,1.6)]

# --- wersja E: Intel Core Ultra 5 226V zamiast Snapdragona, RAM w obudowie procesora ---
RM={'U2','U3','U11','U12','U14','U15','U16','U17','U21','L21','U56','L161','L162'}
C[:]=[q for q in C if q['ref'] not in RM and q['ref'][:3] not in('L11','L12','L14','L15','L16')]
c={q['ref']:q for q in C}
def st(r,**k): c[r].update(k)
S='VSYS'
for q in C:
    for k,v in list(q['pins'].items()):
        q['pins'][k]={'VPH_PWR':S,'VREG_L15B_1V8':'V1V8','VREG_BOB':'V3V3_SYS','UFS4_2L':'UFS_2L','VREG_L17B_2V5':'V2V5_UFS','VREG_L2I_1V2':'V1V2_UFS','PCIE4_WIFI':'CNVIO3','PCIE5_MODEM':'PCIE_MODEM','SPMI':'I2C_ZASILANIE','SWR_AMP':'SOUNDWIRE'}.get(v,v)
st('U1',name='Intel Core Ultra 5 226V z 16 GB RAM',x0=-8,x1=19.5,z0=97,z1=124,h=1.35,q='P',pins={'UFS':'UFS_2L','PCIe SSD':'PCIE_SSD','PCIe modem':'PCIE_MODEM','CNVio3':'CNVIO3','BT':'UART_BT','TBT A':'USB4_A_SOC','TBT B':'USB4_B_SOC','USB2 A':'USB2_A','USB2 B':'USB2_B','eDP':'EDP_4L','CSI glowny':'CSI_GLOWNY','CSI szeroki':'CSI_SZEROKI','CSI przod':'CSI_PRZOD','SPI NOR':'SPI_NOR','eSPI':'ESPI_EC','SVID':'SVID','I2C dotyk':'I2C_DOTYK','I2C czujniki':'I2C_CZUJNIKI','SoundWire':'SOUNDWIRE','DMIC':'DMIC','Kwarce':'KWARC','Zegary':'ZEGARY','VCCCORE':'VCCCORE','VCCSA':'VCCSA','VCCAUX':'VCCAUX','VDD2':'VDD2_RAM','1V8':'V1V8','3V3':'V3V3_SYS','GND':'GND'})
st('U4',name='Miejsce na UFS 11 x 13 mm (zamiast SSD)')
a('J9','Gniazdo M.2 klucz M, SSD 2230',M,'R',-35.2,-12.8,95,99.4,2.9,'Z',{'PCIe':'PCIE_SSD','3V3':'V3V3_SSD','GND':'GND'})
a('H10','Slupek mocowania SSD',M,'R',-26,-22,128.3,132.3,0.6,'Z',{'GND':'GND'})
# zasilanie: jedno ogniwo wprost do PMIC 2,7-4,5 V
st('U10',name='RAA225019 zasilanie procesora',x0=-14.2,x1=-9.16,z0=113,z1=116.74,h=0.53,q='P',pins={'VSYS':S,'SVID':'SVID','SW1':'VCCCORE_SW','SW2':'VCCSA_SW','SW3':'VCCAUX_SW','I2C':'I2C_ZASILANIE','GND':'GND'})
for i,n in enumerate(['VCCCORE']*4+['VCCSA','VCCAUX']): st(f'L10{i+1}',name='Cewka fazy 2,5 x 2,0',x0=-20+2.7*(i//3),x1=-17.5+2.7*(i//3),z0=112+2.2*(i%3),z1=114+2.2*(i%3),pins={'1':n+'_SW','2':n})
st('C1',x0=-5,x1=17,z0=102,z1=120,pins={'VCCCORE':'VCCCORE','VCCSA':'VCCSA','VCCAUX':'VCCAUX','VDD2':'VDD2_RAM','GND':'GND'})
st('U13',name='Zasilanie RAM i 1,8 V',pins={'VSYS':S,'SW':'V1V8_SW','VDD2':'VDD2_RAM','1V8':'V1V8','I2C':'I2C_ZASILANIE','GND':'GND'})
for i in range(1,5): st(f'L13{i}',pins={'1':'V1V8_SW','2':'V1V8' if i<3 else 'VDD2_RAM'})
a('U12','Zasilanie UFS 2,5 V i 1,2 V',M,'F',26,28.5,124,126.5,0.8,'Z',{'3V3':'V3V3_SYS','2V5':'V2V5_UFS','1V2':'V1V2_UFS','GND':'GND'})
a('U14','Klucz zasilania SSD',M,'F',-20,-18,104,106,0.6,'Z',{'Wej':'V3V3_SYS','Wyj':'V3V3_SSD','GND':'GND'})
st('U20',name='BQ25798 ladowarka jednego ogniwa',x0=15,x1=19,z0=139.8,z1=143.8,h=0.8,q='P',pins={'VBUS A':'VBUS_A','VBUS B':'VBUS_B','SYS':S,'BAT':'VBAT','SW':'LAD_SW','I2C':'I2C_ZASILANIE','GND':'GND'})
st('L20',pins={'1':'LAD_SW','2':S})
a('U21','Sterownik USB-C PD dwoch portow (klasa TPS65994)',M,'F',13,19,132.6,138.6,1.0,'Z',{'CC A':'CC_A','CC B':'CC_B','VBUS A':'VBUS_A','VBUS B':'VBUS_B','I2C ret.':'I2C_RETIMERY','I2C':'I2C_ZASILANIE','3V3':'V3V3_SYS','GND':'GND'})
st('U43',name='Przetwornica podwyzszajaco-obnizajaca 3,3 V'); st('U42',name='Przetwornica 3,3 V modemu')
st('Y1',name='Kwarce 38,4 MHz i 32 kHz',x0=9,x1=11,z0=124.8,z1=126.4,pins={'X':'KWARC','GND':'GND'})
st('U18',name='Zasilacz aparatow'); c['U18']['pins'].pop('SPMI',0); c['U18']['pins']['I2C']='I2C_CZUJNIKI'
st('U40',name='Wi-Fi 7 Intel BE201, modul 1216',x0=-26.7,x1=-10.7,z0=87,z1=99,h=1.7,q='P',pins={'CNVio3':'CNVIO3','BT':'UART_BT','3V3':'V3V3_SYS','Antena':'ANT_WIFI','GND':'GND'})
st('U32',x0=-10.4,x1=-2.4); st('J7',x0=-10,x1=-6,z0=97.5,z1=99.5)
st('U30',name='JHL9040R retimer Thunderbolt 4 A'); st('U31',name='JHL9040R retimer Thunderbolt 4 B')
c['U50']['pins']={'eSPI':'ESPI_EC','I2C':'I2C_ZASILANIE','VSYS':S,'Zasilanie':'KLAWISZ_ZASILANIA','Glosnosc':'KLAWISZE_GLOSNOSC','Stan suwaka':'SUWAK_STAN','GND':'GND'}
# --- wersja F: bez UFS, z NFC, ładowaniem indukcyjnym i czytnikiem palca; płyta krótsza o 12,4 mm na rzecz baterii ---
D0=12.4
C[:]=[q for q in C if q['ref'] not in('U4','U12')]
for q in C:
    if q['b']==M and q['s']=='F' and q['z0']<131 and q['ref'] not in('S1','C1'): q['z0']+=D0; q['z1']+=D0
c={q['ref']:q for q in C}
st('S1',z0=103.0,z1=115.0); st('C1',z0=114.1,z1=129.6); st('U1',z0=106,z1=133)
c['U1']['pins'].pop('UFS'); c['U1']['pins'].update({'USB2 palec':'USB2_PALEC','I2C NFC':'I2C_NFC'})
mv('J1',27,86.3+D0); mv('J9',-35.2,98.5); mv('H10',-26,131.8)
# ładowanie: strona tylna, prawa kolumna przy procesorze
mv('U21',12.7,132.6); mv('U20',21,111.5,s='R'); mv('L20',25.6,111.5,s='R')
c['U20']['pins']={'Wejscie 1 (USB-C)':'VBUS_PD','Wejscie 2 (indukcja)':'QI_WYJ','SYS':S,'BAT':'VBAT','SW':'LAD_SW','I2C':'I2C_ZASILANIE','GND':'GND'}
a('U22','Podwojny klucz wejsc USB-C A i B',M,'R',30.2,33.2,111.5,114.5,0.8,'Z',{'VBUS A':'VBUS_A','VBUS B':'VBUS_B','Wyj':'VBUS_PD','Zgoda A':'KLUCZ_A','Zgoda B':'KLUCZ_B','GND':'GND'})
c['U21']['pins'].update({'Zgoda A':'KLUCZ_A','Zgoda B':'KLUCZ_B'})
a('J10','Styki cewki i anteny NFC',M,'R',-12.4,-5.4,99,102,3.47,'Z',{'Cewka 1':'QI_CEWKA_1','Cewka 2':'QI_CEWKA_2','NFC 1':'NFC_ANT_1','NFC 2':'NFC_ANT_2'})
a('U70','NU1675 odbiornik ladowania Qi2 15 W',M,'R',21,24.323,117,119.393,0.5,'P',{'AC1':'QI_AC1','AC2':'QI_CEWKA_2','VRECT':'QI_VRECT','Wyj':'QI_WYJ','I2C':'I2C_ZASILANIE','GND':'GND'})
a('C70','Kondensatory rezonansowe cewki',M,'R',26,31,117,119,0.6,'Z',{'1':'QI_CEWKA_1','2':'QI_AC1'})
a('C71','Kondensatory prostownika',M,'R',26,31,120,121.6,0.8,'Z',{'1':'QI_VRECT','2':'GND'})
a('U71','PN7160A kontroler NFC',M,'R',21,27,123.5,129.5,1.0,'P',{'TX/RX 1':'NFC_TX_1','TX/RX 2':'NFC_TX_2','I2C':'I2C_NFC','1V8':'V1V8','VBAT':S,'GND':'GND'})
a('FL71','Filtr i dopasowanie anteny NFC',M,'R',28,33,123.5,127.5,0.8,'Z',{'TX 1':'NFC_TX_1','TX 2':'NFC_TX_2','Ant 1':'NFC_ANT_1','Ant 2':'NFC_ANT_2','GND':'GND'})
c['J6']['pins']={'Zasilanie':'KLAWISZ_ZASILANIA','Glosnosc':'KLAWISZE_GLOSNOSC','USB2 palec':'USB2_PALEC','3V3':'V3V3_SYS','GND':'GND'}
OUT=[(-36.5,98.0),(36.5,98.0),(36.5,117.35),(35.95,117.35),(35.95,122.65),(36.5,122.65),(36.5,145.2),(11.5,145.2),(11.5,160.3),(-5.3,160.3),(-5.3,145.2),(-36.5,145.2),(-36.5,122.65),(-35.95,122.65),(-35.95,117.35),(-36.5,117.35)]
HOLES=[(27.0,141.3,1.6),(24.3,101.1,1.6),(31.7,140.5,1.6),(-3.6,151.9,1.6)]
# --- wersja G: dwa ogniwa szeregowo (2S); układ wstępny robi z 6-9 V około 3,8 V dla dotychczasowych odbiorników ---
c={q['ref']:q for q in C}
S2='VSYS_2S'
c['J1'].update(name='Zlacze pakietu dwoch ogniw',pins={'BAT+':'VBAT_2S','Srodek':'BAT_SRODEK','Pomiar':'BAT_POMIAR','I2C':'I2C_BATERIA','GND':'GND'})
c['Q1'].update(name='Drugie zabezpieczenie ogniw i czujnik pradu',pins={'BAT+':'VBAT_2S','Srodek':'BAT_SRODEK','Pomiar':'BAT_POMIAR','Wyj':'VBAT_LAD','GND':'GND'})
c['U20'].update(name='BQ25798 ladowarka dwoch ogniw szeregowo'); c['U20']['pins'].update({'SYS':S2,'BAT':'VBAT_LAD'})
c['L20']['pins']['2']=S2
c['U50']['pins']['I2C bateria']='I2C_BATERIA'
a('U15','RAA489301 zasilanie wstepne 3-poziomowe',M,'R',5.3,9.3,134.2,138.2,0.7,'P',{'Wej':S2,'Bramki':'WST_BRAMKI','Wyj':S,'I2C':'I2C_ZASILANIE','GND':'GND'})
a('Q15','Tranzystory gorne zasilania wstepnego',M,'R',1.5,4.8,134.2,137.5,0.8,'Z',{'Wej':S2,'Bramki':'WST_BRAMKI','Kond+':'WST_KOND_P','SW':'WST_SW'})
a('Q16','Tranzystory dolne zasilania wstepnego',M,'R',-2.2,1.1,134.2,137.5,0.8,'Z',{'SW':'WST_SW','Bramki':'WST_BRAMKI','Kond-':'WST_KOND_N','GND':'GND'})
a('C15','Kondensatory zasilania wstepnego',M,'R',-2.2,4.8,138.0,140.6,0.8,'Z',{'Kond+':'WST_KOND_P','Kond-':'WST_KOND_N'})
a('L15','Cewka zasilania wstepnego 5,4 x 5,2',M,'R',-8.2,-2.8,134.2,139.4,1.5,'Z',{'1':'WST_SW','2':S})
# --- wersja H: drugi, szybki układ ładowania (pompa ładunku) do ok. 60 W, obok BQ25798 i złącza pakietu ---
c={q['ref']:q for q in C}
SP={'Wejscie':'VBUS_PD','PMID':'SZYB_PMID','Kond. 1':'SZYB_KOND_1','Kond. 2':'SZYB_KOND_2','Wyj':'VBAT_LAD','Pomiar':'BAT_POMIAR','I2C':'I2C_ZASILANIE','GND':'GND'}
a('U25','BQ25980 szybkie ladowanie 2S, pompa ladunku 8 A',M,'R',21.0,25.08,105.6,108.8,0.625,'P',SP)
a('C25','Kondensatory przelaczane, faza 1 (3 szt.)',M,'R',25.6,28.2,104.6,108.9,1.25,'Z',{'1':'SZYB_KOND_1','2':'SZYB_PMID'})
a('C26','Kondensatory przelaczane, faza 2 (3 szt.)',M,'R',28.6,31.2,104.6,108.9,1.25,'Z',{'1':'SZYB_KOND_2','2':'SZYB_PMID'})
a('C27','Kondensatory wejscia i wyjscia szybkiego ladowania',M,'R',31.6,34.6,104.6,108.9,1.25,'Z',{'Wej':'VBUS_PD','PMID':'SZYB_PMID','Wyj':'VBAT_LAD','GND':'GND'})
c['U22'].update(name='Podwojny klucz wejsc USB-C A i B, 5 A')
c['U21'].update(name='Sterownik USB-C PD z PPS dla dwoch portow (klasa TPS65994)')
# --- wersja J: druga taśma i drugie złącze pakietu, równolegle do pierwszego; ogniwa dalej szeregowo (litera I pominięta) ---
c={q['ref']:q for q in C}
c['J1'].update(name='Zlacze pakietu ogniw 1, moc i pomiar'); c['J1']['pins']['Obecnosc']='BAT_ZLACZE_1'
a('J15','Zlacze pakietu ogniw 2, moc',M,'R',13.2,21.5,98.7,103.7,1.05,'Z',{'BAT+':'VBAT_2S','Obecnosc':'BAT_ZLACZE_2','GND':'GND'})
c['U50']['pins'].update({'Zlacze 1':'BAT_ZLACZE_1','Zlacze 2':'BAT_ZLACZE_2'})
# --- wersja K: przegląd całej płyty; 5 V dla portów, stałe zasilanie, sygnały startu i resetu, sterowanie układów, tory anten ---
c={q['ref']:q for q in C}
def pin(r,**k):
    for a_,b_ in k.items(): c[r]['pins'][a_.replace('_',' ')]=b_
# 5 V na pendrive, klawiaturę i VCONN
a('U23','Przetwornica 5 V 6 A dla portow USB-C (np. TPS56637)',M,'F',25.4,28.4,132.3,135.3,1.0,'Z',{'Wej':S2,'SW':'USB5_SW','Wyj':'V5V_USB','Sekwencja':'SEKWENCJA_ZASILANIA','GND':'GND'})
a('L23','Cewka przetwornicy 5 V, 4 x 4',M,'F',28.8,32.8,129.2,133.2,1.2,'Z',{'1':'USB5_SW','2':'V5V_USB'})
a('C23','Kondensatory przetwornicy 5 V',M,'F',25.4,28.4,129.4,131.9,0.8,'Z',{'Wej':S2,'Wyj':'V5V_USB','GND':'GND'})
a('U24','Podwojny klucz 5 V na porty A i B',M,'F',25.4,28.4,135.7,138.6,0.8,'Z',{'5V':'V5V_USB','VBUS A':'VBUS_A','VBUS B':'VBUS_B','Zgoda 5V A':'KLUCZ_5V_A','Zgoda 5V B':'KLUCZ_5V_B','GND':'GND'})
# stałe zasilanie kontrolera przycisków, układu USB-C i zegara
a('U16','Zasilacz dyzurny 3,3 V',M,'F',14.1,16.1,141.5,143.3,0.6,'Z',{'Wej':S2,'Wyj':'V3V3_DYZUR','GND':'GND'})
a('Q2','Tranzystor odlaczajacy baterie',M,'R',21.0,24.3,109.1,111.2,0.8,'Z',{'Bateria':'VBAT_LAD','Ladowarka':'BAT_ZA_KLUCZEM','Bramka':'KLUCZ_BATERII'})
pin('U20',BAT='BAT_ZA_KLUCZEM',Klucz_baterii='KLUCZ_BATERII',Wlacznik='KLAWISZ_ZASILANIA',Termistor='BAT_TERMISTOR',Przerwanie='PRZERWANIA_ZASILANIA')
pin('J1',Termistor='BAT_TERMISTOR')
c['U21']['name']='Sterownik USB-C PD dwoch portow (np. Infineon CYPD8225)'
pin('U21',**{'3V3':'V3V3_DYZUR','5V':'V5V_USB','Zgoda_5V_A':'KLUCZ_5V_A','Zgoda_5V_B':'KLUCZ_5V_B','I2C_PMC':'I2C_PMC','Ster_ret_A':'RETIMER_A_STER','Ster_ret_B':'RETIMER_B_STER','Przerwanie':'PRZERWANIA_ZASILANIA'})
c['U50']['pins'].pop('VSYS')
pin('U50',**{'3V3_dyzurne':'V3V3_DYZUR','1V8':'V1V8','Start':'START_PROCESORA','Sekwencja':'SEKWENCJA_ZASILANIA','Reset':'RESET_PLATFORMY','PROCHOT':'PROCHOT','Przerwania':'PRZERWANIA_ZASILANIA','Temperatury':'TEMPERATURY','Serwis':'EC_SERWIS'})
for r in('U10','U13','U14','U15','U33','U42','U43'): pin(r,Sekwencja='SEKWENCJA_ZASILANIA')
for r in('U25','U70','U15'): pin(r,Przerwanie='PRZERWANIA_ZASILANIA')
pin('U10',PROCHOT='PROCHOT')
# procesor: start, reset, sterowanie
pin('U1',**{'3V3_RTC':'V3V3_DYZUR','Start':'START_PROCESORA','Reset':'RESET_PLATFORMY','PROCHOT':'PROCHOT','I2C_PMC':'I2C_PMC','AUX_LSx_A':'AUX_LSX_A','AUX_LSx_B':'AUX_LSX_B','USB2_modem':'USB2_MODEM','Ster_modemu':'STER_MODEMU','Ster_ekranu':'STER_EKRANU','Ster_aparatow':'STER_APARATOW','Przerw_czujnikow':'PRZERWANIA_CZUJNIKOW','Ster_NFC':'STER_NFC'})
for r in('J9','J4','U40'): pin(r,Reset='RESET_PLATFORMY')
# retimery: AUX i LSx z procesora, SBU tylko na płytce dolnej
for n,js,u in(('A',('J2','J13'),'U30'),('B',('J8','J14'),'U31')):
    for j in js:
        c[j]['pins'].pop('SBU'); pin(j,**{'AUX_LSx':'AUX_LSX_'+n,'Ster_ret':f'RETIMER_{n}_STER'})
    pin(u,**{'AUX_LSx':'AUX_LSX_'+n,'Sterowanie':f'RETIMER_{n}_STER'})
# ekran, dotyk, modem, aparaty, czujniki
pin('U32',I2C='I2C_DOTYK',Sterowanie='STER_EKRANU'); pin('J3',Sterowanie='STER_EKRANU')
pin('J4',USB2='USB2_MODEM',Sterowanie='STER_MODEMU',DPR='ZBLIZENIE_DLONI')
pin('J5',Sterowanie='STER_APARATOW'); pin('U18',Sterowanie='STER_APARATOW')
pin('U54',Przerwanie='PRZERWANIA_CZUJNIKOW'); pin('U55',Przerwanie='PRZERWANIA_CZUJNIKOW'); pin('U71',Sterowanie='STER_NFC')
mv('U55',-4.6,157.0,s='R')   # z dala od cewek zasilania i magnesów Qi2
for r,t in(('U52','dolnego'),('U53','gornego')): c[r]['name']=f'Wzmacniacz glosnika {t} (klasa CS35L56 lub RT1320)'
a('U19','Sterownik lampy LED',M,'R',5.4,7.2,155.0,156.8,0.6,'Z',{'Wej':S,'Wyj':'LAMPA_LED','I2C':'I2C_CZUJNIKI','Blysk':'STER_APARATOW','GND':'GND'})
a('J16','Styki lampy LED',M,'R',8.4,9.6,157.0,158.0,0.05,'Z',{'+/-':'LAMPA_LED'})
a('U57','Czujnik zblizenia dloni, SAR (np. SX9324)',D,'R',4.0,6.2,10.2,12.2,0.6,'Z',{'Elektrody':'RF_5G_2','I2C':'I2C_CZUJNIKI','Wyj':'ZBLIZENIE_DLONI','1V8':'V1V8','GND':'GND'})
pin('J2',Zblizenie='ZBLIZENIE_DLONI'); pin('J13',Zblizenie='ZBLIZENIE_DLONI')
# temperatura: procesor, ładowarka, porty
for r,t,b_,x,z in(('RT1','procesora',M,-11.4,119.5),('RT2','ladowarki',M,33.7,112.6),('RT3','portow USB-C',D,1.9,10.4)):
    a(r,'Czujnik temperatury '+t,b_,'R',x,x+1.0,z,z+0.5,0.5,'Z',{'1':'TEMPERATURY','2':'GND'})
pin('J8',Temperatury='TEMPERATURY'); pin('J14',Temperatury='TEMPERATURY')
# ochrona linii danych portów
for n,u,j,x in(('A','U60','J11',-9.6),('B','U61','J12',5.4)):
    c[j]['pins']['USB2']=f'USB2_{n}_ZLACZE'; pin(u,USB2_wej=f'USB2_{n}_ZLACZE',USB2_wyj='USB2_'+n)
    a('D6'+('0' if n=='A' else '1'),f'Ochrona linii 40 Gb/s portu {n}',D,'F',x,x+4.2,8.9,10.1,0.5,'Z',{'Linie':f'USB4_{n}_PORT','GND':'GND'})
# tory dolnych anten i pola serwisowe
c['U40']['pins'].pop('Antena'); pin('U40',Antena_1='ANT_WIFI_1',Antena_2='ANT_WIFI_2')
c['J7'].update(name='Zlacze gornej anteny Wi-Fi'); c['J7']['pins']['Antena']='ANT_WIFI_1'
a('J18','Zlacza koncentryczne modemu, dolne anteny 2x',M,'F',-32.8,-28.3,103.0,105.0,0.9,'Z',{'Antena 2':'RF_5G_2','Antena 4':'RF_5G_4','GND':'GND'})
for j in('J2','J13'): pin(j,RF_5G='RF_5G_2',RF_Wi_Fi='ANT_WIFI_2')
for j in('J8','J14'): pin(j,RF_5G='RF_5G_4')
a('J19','Styki dolnych anten',D,'R',-9.0,-3.0,10.4,12.2,0.2,'Z',{'5G 2':'RF_5G_2','5G 4':'RF_5G_4','Wi-Fi 2':'ANT_WIFI_2','GND':'GND'})
a('J17','Pola serwisowe: UEFI i EC',M,'R',-34.0,-26.0,138.5,142.0,0.05,'Z',{'SPI':'SPI_NOR','EC':'EC_SERWIS','3V3':'V3V3_DYZUR','1V8':'V1V8','Reset':'RESET_PLATFORMY','GND':'GND'})
C.sort(key=lambda q:0)
for q in C:
    for k_,v_ in q['pins'].items():
        if v_=='UART_BT': q['pins'][k_]='CNVI_BT'
# --- wersja L: osobny układ TPM 2.0 na szynie SPI0 procesora, obok pamięci UEFI; domyślnie działa TPM w procesorze ---
a('U58','TPM 2.0 Infineon SLB 9672, zapasowy',M,'F',-9.0,-4.0,137.5,142.5,0.6,'P',{'SPI':'SPI_NOR','Wybor':'TPM_CS','Przerwanie':'TPM_PRZERWANIE','Reset':'RESET_PLATFORMY','1V8':'V1V8','GND':'GND'})
c={q['ref']:q for q in C}
c['U1']['pins'].update({'TPM CS':'TPM_CS','TPM przerw.':'TPM_PRZERWANIE'})

# --- wersja M: czujnik światła i zbliżenia TMD3721 pod ekranem, na taśmie aparatów (złącze J5); zasilanie stałe, poza suwakiem prywatności ---
c['J5']['name']='Zlacze tasmy aparatow, mikrofonu i czujnika swiatla'
c['J5']['pins'].update({'Czujnik 1V8':'V1V8','Czujnik przerw.':'PRZERWANIA_CZUJNIKOW','Czujnik VSYNC':'VSYNC_EKRANU'})
c['J3']['pins']['VSYNC']='VSYNC_EKRANU'

# --- wersja N: GPS. Odbiornik jest w modemie (zamówić wersję z GNSS): L1 wchodzi gniazdem ANT3, L5 gniazdem ANT1. Oba idą do górnych anten, dwa nadajniki (ANT0, ANT2) zostają na dole ---
G1,G5='RF_5G_1_GPS_L1','RF_5G_3_GPS_L5'
c['J4']['name']='Gniazdo M.2 klucz B, modem 5G z odbiornikiem GPS'
pin('J4',GPS='GPS_WYLACZNIK'); pin('U1',GPS='GPS_WYLACZNIK')
a('J20','Zlacza koncentryczne modemu, gorne anteny 2x',M,'F',2.6,7.1,150.3,152.3,0.9,'Z',{'ANT3 5G i GPS L1':G1,'ANT1 5G i GPS L5':G5,'GND':'GND'})
a('J21','Styk gornej anteny, 5G i GPS L1',M,'R',-2.2,-0.2,158.0,159.6,0.2,'Z',{'Antena':G1,'GND':'GND'})
a('J22','Styk anteny w rogu, 5G i GPS L5',M,'R',8.0,10.0,152.3,153.8,0.2,'Z',{'Antena':G5,'GND':'GND'})
c={q['ref']:q for q in C}
c['J18']['name']='Zlacza koncentryczne modemu, dolne anteny 2x (ANT0, ANT2)'
# --- wersja R: mocniejsze porty. Mostek portów ściska płytkę dolną trzema śrubami, płytka ma tylko otwory 1,6 mm; U61, D60, D61 i RT3 odsunięte od śrub ---
c['J11']['name']='Gniazdo USB-C port A, klasa IP68 z uszczelka'; c['J12']['name']='Gniazdo USB-C port B, klasa IP68 z uszczelka'
SRUBY=[(-11.4,11.6),(0.0,11.6),(11.4,11.6)]
