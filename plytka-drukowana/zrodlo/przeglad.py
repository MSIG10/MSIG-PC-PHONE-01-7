# Przegląd połączeń: każda funkcja ma listę par (element, element), które musi łączyć wspólna sieć inna niż GND.
import sys,re,collections
from parts import C
c={q['ref']:q for q in C}
N=lambda r:set(c[r]['pins'].values())-{'GND'} if r in c else set()
def ma(r,wz): return any(re.search(wz,n) for n in N(r))
def razem(a,b,wz='.'): return any(re.search(wz,n) for n in N(a)&N(b))
R=[('Przyciski zasilania i głośności do EC',[('J6','U50','KLAWISZ_ZAS'),('J6','U50','GLOSNOSC')]),
('EC ma zasilanie przed włączeniem płyty',[('U16','U50','DYZUR'),('U16','U21','DYZUR'),('U16','U1','DYZUR')]),
('EC włącza procesor i zasilacze po kolei',[('U50','U1','START'),('U50','U15','SEKW'),('U50','U10','SEKW'),('U50','U13','SEKW'),('U50','U43','SEKW'),('U50','U42','SEKW'),('U50','U14','SEKW'),('U50','U33','SEKW')]),
('Twardy reset bez udziału EC',[('J6','U20','KLAWISZ_ZAS'),('U20','Q2','KLUCZ_BAT')]),
('Reset dociera do dysku, modemu i Wi-Fi',[('U1','J9','RESET'),('U1','J4','RESET'),('U1','U40','RESET'),('U1','U50','RESET')]),
('UEFI i pola serwisowe',[('U1','U51','SPI_NOR'),('U51','J17','SPI_NOR'),('U50','J17','SERWIS'),('U1','U50','ESPI')]),
('TPM 2.0 dla Windows 11',[('U1','U58','SPI_NOR'),('U1','U58','TPM_CS'),('U1','U58','TPM_PRZERW'),('U1','U58','RESET')]),
('USB 2.0 portu A i B do procesora',[('U1','J2','USB2_A'),('J13','U60','USB2_A'),('U60','J11','USB2_A'),('U1','J8','USB2_B'),('J14','U61','USB2_B'),('U61','J12','USB2_B')]),
('5 V na oba porty',[('U23','U24','V5V'),('U24','J2','VBUS_A'),('U24','J8','VBUS_B'),('U23','U21','V5V'),('U21','U24','KLUCZ_5V_A'),('U21','U24','KLUCZ_5V_B')]),
('USB4: procesor, retimer, gniazdo',[('U1','U30','USB4_A'),('U30','J11','USB4_A'),('U1','U31','USB4_B'),('U31','J12','USB4_B'),('U1','U30','AUX'),('U1','U31','AUX'),('U60','U30','SBU'),('U61','U31','SBU'),('U21','U30','RETIMER'),('U21','U31','RETIMER'),('U21','U1','PMC')]),
('Dysk NVMe',[('U1','J9','PCIE_SSD'),('U14','J9','SSD')]),
('Ekran i dotyk',[('U1','U32','EDP'),('U32','J3','DSI'),('U33','J3','OLED'),('U1','J3','I2C_DOTYK'),('U1','U32','STER_EKR'),('U1','J3','STER_EKR')]),
('Głośniki',[('U1','U52','SOUND'),('U1','U53','SOUND'),('U52','LS1','GLOS'),('U53','LS2','GLOS')]),
('Mikrofony przez suwak',[('S1','MK1','MIKROF'),('S1','J5','MIKROF'),('MK1','U1','DMIC'),('J5','U1','DMIC'),('S1','U50','SUWAK')]),
('Trzy aparaty',[('U1','J5','CSI_GL'),('U1','J5','CSI_SZ'),('U1','J5','CSI_PRZ'),('U18','J5','APARATY'),('S1','U18','APARATY'),('U1','J5','STER_AP')]),
('Lampa LED',[('U19','J16','LAMPA')]),
('Modem 5G i eSIM',[('U1','J4','PCIE'),('J4','U41','UIM'),('U42','J4','MODEM'),('U1','J4','STER_MOD'),('U1','J4','USB2'),('U57','J4','ZBLIZ')]),
('GPS: dwie górne anteny i wyłączanie z systemu',[('J20','J21','GPS_L1'),('J20','J22','GPS_L5'),('U1','J4','GPS_WYL'),('U1','J4','USB2')]),
('Anteny: dolne 5G, dwie Wi-Fi',[('J18','J19','RF_5G_2'),('J18','J19','RF_5G_4'),('U40','J7','WIFI_1'),('U40','J19','WIFI_2')]),
('NFC i ładowanie bezprzewodowe',[('U1','U71','NFC'),('J10','FL71','NFC'),('U70','U20','QI_WYJ'),('U1','U71','STER_NFC')]),
('Czytnik palca',[('U1','J6','PALEC')]),
('Czujniki ruchu i kompas',[('U1','U54','I2C'),('U1','U55','I2C'),('U1','U54','PRZERW')]),
('Czujnik światła i zbliżenia przez złącze J5',[('U1','J5','I2C_CZUJ'),('U1','J5','PRZERWANIA_CZUJ'),('J3','J5','VSYNC'),('U13','J5','V1V8')]),
('Temperatura',[('RT1','U50','TEMP'),('RT2','U50','TEMP'),('RT3','U50','TEMP'),('J1','U20','TERMIST')]),
('Bateria i ładowanie',[('J1','U50','BATERIA'),('J1','Q1','VBAT'),('J15','Q1','VBAT'),('Q1','U25','LAD'),('U22','U25','PD'),('U22','U20','PD'),('U21','U22','KLUCZ')])]
ok=b=0
for t,p in R:
    z=[f'{x}-{y} ({w})' for x,y,w in p if not razem(x,y,w)];ok+=len(p)-len(z);b+=len(z)
    print(('w porządku ' if not z else 'BRAK       ')+t+('' if not z else ': '+', '.join(z)))
print(f'{len(R)} funkcji, {ok} połączeń jest, {b} brakuje')
