# Płytka portów MSIG Dock: wspólna lista części, położeń i połączeń. Z niej powstają KiCad, schematy, lista części i model 3D.
# Układ współrzędnych jak w modelu doku: x w prawo, y do tyłu (mm), widok z góry. Wszystkie elementy po górnej stronie.
OUT=[(-48.7,32),(59.3,32),(59.3,57.1),(48.4,57.1),(48.4,66.8),(49.3,66.8),(49.3,83.4),(-49.3,83.4),(-49.3,66.8),(-48.7,66.8)]
HOLES=[(-43,44,2.8),(-43,70,2.8),(42.5,37,2.8),(42.5,52.4,2.8),(24,64,2.8),(-8,36,2.8)] # 4 wkręty M2,5 i 2 kołki
KEEP=[3,3,3,3,1.9,1.9]
P=[]
def add(ref,name,kind,x,y,w,h,z,sh,pins,src='',fp=None,rot=0,note=''):
    d=dict(ref=ref,name=name,kind=kind,x=x,y=y,w=w,h=h,z=z,sh=sh,pins=pins,src=src,fp=fp,rot=rot,note=note);P.append(d)
def G(t,net=None): # 'A B C' albo 'A=NET' -> słownik; 'X+-' to para różnicowa
    o={}
    for q in t.split():
        a,_,b=q.partition('=')
        b=b or a
        if a.endswith('+-'):
            bb=b[:-2] if b.endswith('+-') else b
            o[a[:-2]+'+']=bb+'+';o[a[:-2]+'-']=bb+'-'
        else: o[a]=b
    return o
def usbc(tx1,rx1,tx2,rx2,d,vb,c1,c2,s1='',s2=''):
    o={'A1':'GND','A12':'GND','B1':'GND','B12':'GND','S1':'GND','A4':vb,'A9':vb,'B4':vb,'B9':vb,'A5':c1,'B5':c2,'A8':s1,'B8':s2}
    o['A6']=o['B6']=d+'+' if d else '';o['A7']=o['B7']=d+'-' if d else ''
    for (a,b),n in {('A2','A3'):tx1,('B11','B10'):rx1,('B2','B3'):tx2,('A11','A10'):rx2}.items(): o[a]=n+'+' if n else '';o[b]=n+'-' if n else ''
    return o
CNC=('Connector_USB','USB_C_Receptacle_CNCTech_C-ARA1-AK51X')
Z,U,A,E='Zasilanie','USB i porty USB','HDMI, LAN i dźwięk','USB4 / eGPU, sterownik i wentylator'
yr=85.8;xr=61.8 # wloty gniazd: tylna i prawa ścianka
# ---------------------------------------------------------------- gniazda
add('J1','Złącze przewodu od wtyku portów, 20 styków','I-PEX CABLINE-CA II 20P lub podobne',8,35,15,3.9,1.1,U,
    dict(zip(map(str,range(1,14)),['TEL_TX1+','TEL_TX1-','TEL_RX1+','TEL_RX1-','TEL_SBU1','TEL_SBU2','TEL_CC','TEL_D+','TEL_D-','TEL_TX2+','TEL_TX2-','TEL_RX2+','TEL_RX2-']))|{'SH':'GND'},
    'i-pex.com/product/cabline-ca-II',note='mikrokoncentryczne żyły, ekrany do masy; numeracja styków umowna')
add('W1','Pole lutownicze przewodu VBUS telefonu','pole 3 x 3 mm',19,35,3,3.4,.1,Z,{'1':'TEL_VBUS'},note='przewód 20 AWG, do 3 A')
add('W2','Pole lutownicze masy telefonu','pole 3 x 3 mm',23,35,3,3.4,.1,Z,{'1':'GND'},note='przewód 20 AWG')
add('J2','Złącze przewodu od wtyku USB4 / eGPU, 20 styków','I-PEX CABLINE-CA II 20P lub podobne',-40.4,35,15,3.9,1.1,E,
    dict(zip(map(str,range(1,16)),['EGT_TX1+','EGT_TX1-','EGT_RX1+','EGT_RX1-','EGT_SBU1','EGT_SBU2','EG_CC1','EG_CC2','EG_D+','EG_D-','EGT_VBUS','EGT_TX2+','EGT_TX2-','EGT_RX2+','EGT_RX2-']))|{'SH':'GND'},
    'i-pex.com/product/cabline-ca-II',note='klasa 20 Gb/s na parę; numeracja styków umowna')
add('J3','Gniazdo USB4 / eGPU, tył','USB-C klasy USB4 Gen 3, np. Amphenol 12402143E512A',-44,yr,9,10.6,3.3,E,usbc('EGR_TX1','EGR_RX1','EGR_TX2','EGR_RX2','EG_D','EG_VBUS','EG_CC1','EG_CC2','EGR_SBU1','EGR_SBU2'),
    'digikey.co.uk 17028569',CNC,180,'pola lutownicze zastępcze (CNC Tech), do podmiany na rysunek wybranego gniazda')
add('J4','Gniazdo DC IN, tył','USB-C 5 A, np. CNC Tech C-ARA1-AK512',-30,yr,9,10.6,3.3,Z,usbc('','','','','','DCIN_VBUS','DCIN_CC1','DCIN_CC2'),'digikey.co.uk 25894935',CNC,180,'samo zasilanie, bez danych')
add('J5','Gniazdo HDMI typu A, tył','Amphenol 10029449-x01RLF',-12,yr,15.1,10.5,5.9,A,
    {'1':'HDMI_D2+','3':'HDMI_D2-','4':'HDMI_D1+','6':'HDMI_D1-','7':'HDMI_D0+','9':'HDMI_D0-','10':'HDMI_CK+','12':'HDMI_CK-','13':'HDMI_CEC','14':'','15':'HDMI_SCL','16':'HDMI_SDA','18':'HDMI_5V','19':'HDMI_HPD','2':'GND','5':'GND','8':'GND','11':'GND','17':'GND','SH':'GND'},
    'cdn.amphenol-icc.com/media/wysiwyg/files/drawing/10029449.pdf',('Connector_HDMI','HDMI_A_Amphenol_10029449-x01xLF_Horizontal'),180)
add('J6','Gniazdo USB-C danych, tył','USB-C, np. CNC Tech C-ARA1-AK512',6,yr,9,10.6,3.3,U,usbc('CT_TX1','CT_RX1','CT_TX2','CT_RX2','CT_D','CT_VBUS','CT_CC1','CT_CC2'),'digikey.co.uk 25894935',CNC,180,'prędkość 10 Gb/s potwierdzić u producenta')
add('J7','Gniazdo USB-A 3.2, tył','Würth 692122030100 (albo wersja bez kołnierza)',22,yr,14.5,17.2,6.9,U,
    {'1':'UA_VBUS','2':'UA_D-','3':'UA_D+','4':'GND','5':'UA_RX-','6':'UA_RX+','7':'GND','8':'UA_TX-','9':'UA_TX+','10':'GND'},'footprint KiCad',('Connector_USB','USB3_A_Receptacle_Wuerth_692122030100'),180,'kołnierz ma ok. 15,2 mm, otwór w doku 14 mm: wybrać wersję bez kołnierza')
add('J8','Gniazdo Ethernet RJ45 z transformatorem, tył','Würth 7499111446',40,yr,16,22,13.5,A,
    {'1':'LAN_CT','2':'LAN_A+','3':'LAN_A-','4':'LAN_B+','5':'LAN_B-','6':'LAN_C+','7':'LAN_C-','8':'LAN_D+','9':'LAN_D-','10':'GND','11':'LAN_LED1','12':'V3V3','13':'LAN_LED2','14':'V3V3','SH':'GND'},'footprint KiCad',('Connector_RJ','RJ45_Wuerth_7499111446_Horizontal'),180,'kolejność styków 1 do 14 NIEPOTWIERDZONA, sprawdzić w karcie')
add('J9','Gniazdo USB-C danych, bok','USB-C, np. CNC Tech C-ARA1-AK512',xr,40.4,10.6,9,3.3,U,usbc('CB_TX1','CB_RX1','CB_TX2','CB_RX2','CB_D','CB_VBUS','CB_CC1','CB_CC2'),'digikey.co.uk 25894935',CNC,90,'prędkość 10 Gb/s potwierdzić u producenta')
add('J10','Gniazdo Jack 3,5 mm czterostykowe, bok','PJ-320D',xr,52,13.9,5.9,5,A,{'T':'SL_L','R1':'SL_P','R2':'GND','S':'MIK'},'footprint KiCad',('Connector_Audio','Jack_3.5mm_PJ320D_Horizontal'),180,'układ CTIA, mikrofon na tulei')
add('J11','Złącze wentylatora','JST B4B-PH-K',20,47.3,9.9,4.5,8,E,{'1':'GND','2':'V5','3':'WENT_OBR','4':'WENT_PWM'},'footprint KiCad',('Connector_JST','JST_PH_B4B-PH-K_1x04_P2.00mm_Vertical'),0,'wysokość z wtyczką ok. 8 mm; zwykły wtyk 2,54 mm jest za wysoki, więc krótka przejściówka z przedłużacza NA-EC1')
add('J12','Złącze czujnika temperatury radiatora','JST BM02B-SRSS-TB',-15.5,39,5.2,4.6,3.5,E,{'1':'NTC','2':'GND','MP':'GND'},'footprint KiCad',('Connector_JST','JST_SH_BM02B-SRSS-TB_1x02-1MP_P1.00mm_Vertical'),0)
add('J13','Pola programowania sterownika','6 pól testowych',-30.3,37.3,3.2,4.6,.1,E,G('V3V3 SWDIO SWCLK RESET_MCU BOOT0 GND'))
# ---------------------------------------------------------------- zasilanie
add('U9','Sterownik USB-C PD wejścia 20 V','TI TPS25730D',-30,71.6,6,4,.8,Z,G('VBUS=DCIN_VBUS CC1=DCIN_CC1 CC2=DCIN_CC2 PPHV=VSYS LDO=V3V3_PD SDA=I2C_SDA SCL=I2C_SCL PLUG=DCIN_JEST GND'),'ti.com/product/TPS25730')
add('U10','Przetwornica 5 V 10 A','TI TPS56A37',-35.3,64.8,3,3,1,Z,G('VIN=VSYS SW=SW5 FB=V5 EN=EN_5V PG=PG_5V GND'),'ti.com/product/TPS56A37')
add('L1','Dławik 5 V','1,0 do 1,5 uH, 15 A, 7 x 7 mm',-28,63.6,7.2,7.2,5,Z,{'1':'SW5','2':'V5'})
add('C1','Kondensator główny 5 V','polimerowy 220 do 330 uF 6,3 V, 7343',-20.6,64.3,4.3,7.3,2.8,Z,{'+':'V5','-':'GND'})
add('C2','Kondensatory wejściowe','6 x 10 uF 35 V 1206',-35.4,59.8,5,3.6,1.8,Z,{'+':'VSYS','-':'GND'})
add('U11','Przetwornica ładowania telefonu 5 do 20 V','TI TPS55289',-35.3,53.6,3,5,1,Z,G('VIN=VSYS SW1=SWT1 SW2=SWT2 VOUT=V_LAD SDA=I2C_SDA SCL=I2C_SCL EN=EN_LAD INT=ALARM GND'),'ti.com/product/TPS55289')
add('L2','Dławik ładowania','3,3 do 4,7 uH, 8 A, 8 x 8 mm',-28.2,54.4,8.2,8.2,4.5,Z,{'1':'SWT1','2':'SWT2'})
add('C3','Kondensatory wyjścia ładowania','4 x 22 uF 35 V 1210',-20.6,55.9,5,5,2.5,Z,{'+':'V_LAD','-':'GND'})
add('U12','Klucz: 5 do 20 V do telefonu','TI TPS25947',-35.3,48.7,2,2,.8,Z,G('IN=V_LAD OUT=TEL_VBUS EN=EN_TEL FLT=ALARM GND'),'ti.com/product/TPS25947')
add('U13','Klucz: 5 V z telefonu do doku','TI TPS25947',-31.5,48.4,2,2,.8,Z,G('IN=TEL_VBUS OUT=V5 BLOK=DCIN_JEST FLT=ALARM GND'),'ti.com/product/TPS25947',note='próg odcięcia ok. 5,8 V; wyłączony na stałe, gdy jest zasilacz')
add('U18','Przetwornica 3,3 V 3 A','TI TPS62826',-16.6,49.6,1.5,1.5,1,Z,G('VIN=V5 SW=SW33 FB=V3V3 EN=V5 PG=PG_3V3 GND'),'ti.com/product/TPS62826')
add('L3','Dławik 3,3 V','470 nH 2520',-13.2,49.6,2.5,2,1.2,Z,{'1':'SW33','2':'V3V3'})
add('U19','Przetwornica 1,15 V huba','TI TPS62826',-16.6,46.2,1.5,1.5,1,Z,G('VIN=V5 SW=SW115 FB=V1V15 EN=EN_HUB PG=PG_1V15 GND'),'ti.com/product/TPS62826')
add('L4','Dławik 1,15 V','470 nH 2520',-13.2,46.2,2.5,2,1.2,Z,{'1':'SW115','2':'V1V15'})
add('U20','Przetwornica 1,2 V HDMI','TI TPS62826',-16.6,53.4,1.5,1.5,1,Z,G('VIN=V5 SW=SW12 FB=V1V2 EN=EN_HDMI PG=PG_1V2 GND'),'ti.com/product/TPS62826')
add('L5','Dławik 1,2 V','470 nH 2520',-13.2,53.4,2.5,2,1.2,Z,{'1':'SW12','2':'V1V2'})
add('U14','Klucz 5 V USB-A','TI TPS25947',29.2,66.6,2,2,.8,Z,G('IN=V5 OUT=UA_VBUS EN=UA_EN FLT=UA_OC GND'),'ti.com/product/TPS25947')
add('U15','Klucz 5 V USB-C z tyłu','TI TPS25947',12.1,73.9,2,2,.8,Z,G('IN=V5 OUT=CT_VBUS EN=CT_EN FLT=CT_OC GND'),'ti.com/product/TPS25947')
add('U16','Klucz 5 V USB-C z boku','TI TPS25947',44.1,47.2,2,2,.8,Z,G('IN=V5 OUT=CB_VBUS EN=CB_EN FLT=CB_OC GND'),'ti.com/product/TPS25947')
add('U17','Klucz 5 V portu USB4 / eGPU','TI TPS25947',-36.9,73.6,2,2,.8,Z,G('IN=V5 OUT=EG_VBUS EN=EN_EGPU FLT=ALARM GND'),'ti.com/product/TPS25947',note='do 3 A, bez prądu wstecznego')
# ---------------------------------------------------------------- USB
add('U8','Ochrona CC i SBU wtyku telefonu','TI TPD6S300A',-3,40.8,3,3,.8,U,G('C_CC1=TEL_CC C_SBU1=TEL_SBU1 C_SBU2=TEL_SBU2 RPD=TEL_CC CC1=PD_CC SBU1=P_SBU1 SBU2=P_SBU2 D1=TEL_D+ D2=TEL_D- VPWR=V3V3 VM=V5 FLT=ALARM GND'),'ti.com/product/TPD6S300A',note='24 V na CC i SBU; Rd działa bez zasilania')
add('U2','Rozdzielacz USB 3.2 i DisplayPort','TI TUSB1064',8,44,6,4,.8,U,G('RX1+-=TEL_TX1+- TX1+-=TELC_RX1+- RX2+-=TEL_TX2+- TX2+-=TELC_RX2+- SBU1=P_SBU1 SBU2=P_SBU2 SSTX+-=UPC_RX+- SSRX+-=UPT+- DP0+-=DPT_0+- DP1+-=DPT_1+- DP2+-=DPT_2+- DP3+-=DPT_3+- AUX+-=AUXT+- HPDIN=DP_HPD SDA=I2C_SDA SCL=I2C_SCL VCC=V3V3 GND'),'ti.com/product/TUSB1064')
add('CA1','Kondensatory sprzęgające do telefonu','4 x 220 nF 0201',8,39.8,3.2,1.4,.4,U,G('IN1+-=TELC_RX1+- OUT1+-=TEL_RX1+- IN2+-=TELC_RX2+- OUT2+-=TEL_RX2+-'))
add('CA2','Kondensatory sprzęgające tor huba','4 x 100 nF 0201',5.4,49.1,3.2,1.4,.4,U,G('IN1+-=UP_TX+- OUT1+-=UPC_RX+- IN2+-=UPT+- OUT2+-=UP_RX+-'))
add('U1','Hub USB 3.2 Gen 2, 6 portów','Microchip USB7216C',5,58,12,12,.9,U,G('UPTX+-=UP_TX+- UPRX+-=UP_RX+- UPD+-=TEL_D+- VBUS_DET=TEL_JEST P1TXA+-=H1_TXA+- P1RXA+-=CT_RX1+- P1TXB+-=H1_TXB+- P1RXB+-=CT_RX2+- P1D+-=CT_D+- P1CC1=CT_CC1 P1CC2=CT_CC2 P1VC1=VC_1 P1VC2=VC_2 P1EN=CT_EN P1OC=CT_OC P2TX+-=H2_TX+- P2RX+-=H2_RX+- P2D+-=CB_D+- P2EN=CB_EN P2OC=CB_OC P3TX+-=H3_TX+- P3RX+-=UA_RX+- P3D+-=UA_D+- P3EN=UA_EN P3OC=UA_OC P4TX+-=H4_TX+- P4RX+-=H4_RX+- P4D+-=LAN_D_USB+- P5D+-=DZW_D+- P6D+-=MCU_D+- X1=X25_1 X2=X25_2 RESET=RESET_HUB SDA=I2C_SDA SCL=I2C_SCL VDD33=V3V3 VCORE=V1V15 GND'),'microchip.com/en-us/product/usb7216')
add('Y1','Kwarc 25 MHz','3225',-3.7,61.8,2.5,3.2,.8,U,{'1':'X25_1','2':'X25_2','G':'GND'})
add('CA3','Kondensatory sprzęgające USB-C z tyłu','4 x 220 nF 0201',6,68.3,3.2,1.4,.4,U,G('IN1+-=H1_TXA+- OUT1+-=CT_TX1+- IN2+-=H1_TXB+- OUT2+-=CT_TX2+-'))
add('D3','Ochrona szybkich par USB-C z tyłu','2 x TI TPD4E02B04',6,71,5.4,1.2,.5,U,G('1+-=CT_TX1+- 2+-=CT_RX1+- 3+-=CT_TX2+- 4+-=CT_RX2+- GND'),'ti.com/product/TPD4E02B04')
add('D4','Ochrona CC i danych USB-C z tyłu','TI TPD4E05U06',12.4,71,2.5,1.2,.5,U,G('1=CT_CC1 2=CT_CC2 3=CT_D+ 4=CT_D- GND'),'ti.com/product/TPD4E05U06')
add('Q1','Zasilanie VCONN USB-C z tyłu','2 x P-MOS 20 V SOT-563',-.6,71,2.4,2,.6,U,G('S=V5 G1=VC_1 G2=VC_2 D1=CT_CC1 D2=CT_CC2'),note='typ do dobrania')
add('CA5','Kondensatory sprzęgające USB-A','2 x 100 nF 0201',17,60.4,1.8,1.4,.4,U,G('IN+-=H3_TX+- OUT+-=UA_TX+-'))
add('D7','Ochrona USB-A','TPD4E02B04 i TPD2E2U06',18,66.4,4.6,1.2,.5,U,G('1+-=UA_TX+- 2+-=UA_RX+- 3+-=UA_D+- GND'),'ti.com/product/TPD4E02B04')
add('U4','Przełącznik stron USB-C z boku','TI HD3SS3220',46.7,43.9,4.5,2.5,.8,U,G('TX+-=H2_TX+- RX+-=H2_RX+- TX1+-=BC_TX1+- TX2+-=BC_TX2+- RX1+-=CB_RX1+- RX2+-=CB_RX2+- CC1=CB_CC1 CC2=CB_CC2 VCONN=V5 VDD5=V5 VCC33=V3V3 GND'),'ti.com/product/HD3SS3220')
add('CA4','Kondensatory sprzęgające USB-C z boku','4 x 220 nF 0201',47.8,40.4,1.4,3.2,.4,U,G('IN1+-=BC_TX1+- OUT1+-=CB_TX1+- IN2+-=BC_TX2+- OUT2+-=CB_TX2+-'))
add('D5','Ochrona szybkich par USB-C z boku','2 x TI TPD4E02B04',50,40.4,1.2,5.4,.5,U,G('1+-=CB_TX1+- 2+-=CB_RX1+- 3+-=CB_TX2+- 4+-=CB_RX2+- GND'),'ti.com/product/TPD4E02B04')
add('D6','Ochrona CC i danych USB-C z boku','TI TPD4E05U06',48.6,35.3,2.5,1.2,.5,U,G('1=CB_CC1 2=CB_CC2 3=CB_D+ 4=CB_D- GND'),'ti.com/product/TPD4E05U06')
# ---------------------------------------------------------------- HDMI, LAN, dźwięk
add('CA6','Kondensatory sprzęgające DisplayPort','10 x 100 nF 0201',-2.2,49.2,5.6,1.4,.4,A,G('IN0+-=DPT_0+- OUT0+-=DP_0+- IN1+-=DPT_1+- OUT1+-=DP_1+- IN2+-=DPT_2+- OUT2+-=DP_2+- IN3+-=DPT_3+- OUT3+-=DP_3+- INA+-=AUXT+- OUTA+-=DP_AUX+-'))
add('U3','Zamiana DisplayPort na HDMI 2.0','Parade PS186',-12.6,62.2,7,7,.9,A,G('L0+-=DP_0+- L1+-=DP_1+- L2+-=DP_2+- L3+-=DP_3+- AUX+-=DP_AUX+- DPHPD=DP_HPD D2+-=HDMI_D2+- D1+-=HDMI_D1+- D0+-=HDMI_D0+- CK+-=HDMI_CK+- SCL=HDMI_SCL SDA=HDMI_SDA CEC=HDMI_CEC HPD=HDMI_HPD RESET=RESET_HDMI SPI_CS=FH_CS SPI_CK=FH_CK SPI_DO=FH_DO SPI_DI=FH_DI VDD33=V3V3 VDD12=V1V2 GND'),'paradetech.com/products/ps186')
add('U23','Pamięć programu HDMI','SPI NOR 4 Mb, USON 2 x 3 mm',-18.3,70.8,2,3,.6,A,G('CS=FH_CS CK=FH_CK DO=FH_DO DI=FH_DI VCC=V3V3 GND'))
add('D8','Ochrona szybkich par HDMI','2 x TI TPD4E02B04',-12.2,73.2,5.4,1.2,.5,A,G('1+-=HDMI_D2+- 2+-=HDMI_D1+- 3+-=HDMI_D0+- 4+-=HDMI_CK+- GND'),'ti.com/product/TPD4E02B04')
add('D9','Ochrona wolnych linii HDMI','TI TPD4E05U06',-6.6,73.2,2.5,1.2,.5,A,G('1=HDMI_SCL 2=HDMI_SDA 3=HDMI_CEC 4=HDMI_HPD GND'),'ti.com/product/TPD4E05U06')
add('U21','Klucz 5 V HDMI 0,2 A','Diodes AP2331',-6.2,69.9,2.9,2.4,1.1,A,G('IN=V5 OUT=HDMI_5V GND'),'diodes.com/part/view/AP2331')
add('U5','Karta sieciowa 1 Gb/s na USB 3','ASIX AX88179B',33.5,58.6,5,5,.9,A,G('TX+-=LN_TX+- RX+-=LN_RX+- D+-=LAN_D_USB+- A+-=LAN_A+- B+-=LAN_B+- C+-=LAN_C+- DD+-=LAN_D+- CT=LAN_CT LED1=LAN_LED1 LED2=LAN_LED2 X1=X20_1 X2=X20_2 SW=SWL V11=VL11 RESET=RESET_LAN VCC=V3V3 GND'),'asix.com.tw, AX88179B')
add('L6','Dławik 1,1 V karty sieciowej','2,2 uH 2520',38.3,58.6,2,2.5,1.2,A,{'1':'SWL','2':'VL11'})
add('Y2','Kwarc 20 MHz','3225',28.2,59.6,3.2,2.5,.8,A,{'1':'X20_1','2':'X20_2','G':'GND'})
add('CA7','Kondensatory sprzęgające Ethernet','4 x 100 nF 0201',24.5,57,3.2,1.4,.4,A,G('IN1+-=H4_TX+- OUT1+-=LN_RX+- IN2+-=LN_TX+- OUT2+-=H4_RX+-'))
add('U6','Karta dźwiękowa USB','C-Media HS-100B',33.3,40.6,9,9,1.6,A,G('D+-=DZW_D+- VDD=V5 V33=V33_DZW HPL=DZ_L HPR=DZ_P MIC=MIK_C BIAS=MIK_ZAS MUTE=DZ_CISZA GND'),'cmedia.com.tw, HS-100B')
add('C4','Filtr wyjścia słuchawek i mikrofonu','2 x 220 uF, 1 uF, dławiki i ochrona',34,48.6,5.4,3.4,1.9,A,G('IL=DZ_L IP=DZ_P OL=SL_L OP=SL_P MIK MC=MIK_C BIAS=MIK_ZAS GND'))
# ---------------------------------------------------------------- USB4 / eGPU, sterownik, wentylator
add('U22','Układ odnawiający USB4','Intel JHL9040R',-43,57,6,6,.9,E,G('TT1+-=EGTC_RX1+- TR1+-=EGT_TX1+- TT2+-=EGTC_RX2+- TR2+-=EGT_TX2+- RT1+-=EGRC_TX1+- RR1+-=EGR_RX1+- RT2+-=EGRC_TX2+- RR2+-=EGR_RX2+- TS1=EGT_SBU1 TS2=EGT_SBU2 RS1=EGR_SBU1 RS2=EGR_SBU2 SDA=I2C2_SDA SCL=I2C2_SCL INT=RT_INT RESET=RESET_RT SPI_CS=FR_CS SPI_CK=FR_CK SPI_DO=FR_DO SPI_DI=FR_DI VCC=V3V3 GND'),'intel.com, JHL9040R')
add('U24','Pamięć programu układu USB4','SPI NOR 8 Mb, USON 2 x 3 mm',-46.9,49.6,2,3,.6,E,G('CS=FR_CS CK=FR_CK DO=FR_DO DI=FR_DI VCC=V3V3 GND'))
add('CA8','Kondensatory sprzęgające do telefonu (USB4)','4 x 220 nF 0201',-41.6,51.6,3.2,1.4,.4,E,G('IN1+-=EGTC_RX1+- OUT1+-=EGT_RX1+- IN2+-=EGTC_RX2+- OUT2+-=EGT_RX2+-'))
add('CA9','Kondensatory sprzęgające do gniazda USB4','4 x 220 nF 0201',-43,62.2,3.2,1.4,.4,E,G('IN1+-=EGRC_TX1+- OUT1+-=EGR_TX1+- IN2+-=EGRC_TX2+- OUT2+-=EGR_TX2+-'))
add('D1','Ochrona szybkich par USB4, lewa','TI TPD4E02B04',-47.3,70.6,1.2,2.6,.5,E,G('1+-=EGR_TX2+- 2+-=EGR_RX1+- GND'),'ti.com/product/TPD4E02B04',note='pojemność przy 20 Gb/s sprawdzić symulacją')
add('D2','Ochrona szybkich par USB4, prawa','TI TPD4E02B04',-38.7,70.6,1.2,2.6,.5,E,G('1+-=EGR_TX1+- 2+-=EGR_RX2+- GND'),'ti.com/product/TPD4E02B04',note='pojemność przy 20 Gb/s sprawdzić symulacją')
add('D10','Ochrona CC i SBU portu USB4','TI TPD4E05U06',-38.5,66.6,1.2,2.5,.5,E,G('1=EG_CC1 2=EG_CC2 3=EGR_SBU1 4=EGR_SBU2 GND'),'ti.com/product/TPD4E05U06')
add('U7','Sterownik: USB-C PD, wentylator, kolejność włączania','ST STM32G0B1CBU6',-24.2,42.7,7,7,.6,E,G('CC_TEL=PD_CC CC_EG1=EG_CC1 CC_EG2=EG_CC2 HPD=DP_HPD SDA=I2C_SDA SCL=I2C_SCL SDA2=I2C2_SDA SCL2=I2C2_SCL RT_INT RESET_RT USB+-=MCU_D+- PWM=WENT_PWM OBR=WENT_OBR NTC ALARM DCIN_JEST TEL_JEST EN_5V EN_LAD EN_TEL EN_EGPU EN_HUB EN_HDMI PG_5V PG_3V3 PG_1V15 PG_1V2 RESET_HUB RESET_HDMI RESET_LAN VBUS_TEL=TEL_VBUS VBUS_EGT=EGT_VBUS SWDIO SWCLK RESET=RESET_MCU BOOT0 DZ_CISZA VDD=V3V3 GND'),'st.com, STM32G0B1',note='program trzeba napisać')
C={c['ref']:c for c in P}
for c in P: c['pins']={k:v for k,v in c['pins'].items() if v}
