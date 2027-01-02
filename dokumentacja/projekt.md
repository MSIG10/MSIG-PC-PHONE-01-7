# Telefon-PC 7 cali: projekt i komponenty

Stan na 2 stycznia 2027. To projekt wstępny, nie do produkcji. Najpierw przeczytaj [BEZPIECZENSTWO.md](../BEZPIECZENSTWO.md).

Projekt opiera się na procesorze Intel Core Ultra 5 226V (x86-64) z 16 GB RAM w jednej obudowie. Działa z nim zwykły Windows 11 i zwykły Linux. Ceną jest grubość: 12,5 mm wobec 8,25 mm w Xiaomi 17T Pro. Dane są na wymiennym dysku SSD, bez pamięci UFS. Telefon ma też NFC, ładowanie bezprzewodowe z magnesami Qi2, czytnik linii papilarnych i dwa ogniwa baterii po około 4800 mAh, ładowane w spoczynku do około 60 W.

## Procesor decyduje o wszystkim

Zwykły flagowy układ telefoniczny nie wystarczy, bo nie znalazłem dla niego oficjalnej obsługi Windows. Ta tabela pokazuje układy ARM, od których zaczął się projekt. Wybrany procesor x86-64 opisuje część niżej.

| Układ | Windows 11 | Linux | Pamięć | Ocena |
| --- | --- | --- | --- | --- |
| **Snapdragon X Plus (X1P-42-100)** | Tak, np. [Asus VivoBook S 15](https://www.notebookcheck.net/Qualcomm-Snapdragon-X-Plus-8-core-analysis-The-X1P-42-100-is-smaller-and-cheaper-but-not-very-efficient.883714.0.html) | Działa częściowo | [UFS 4.0](https://qualcomm.com/content/dam/qcomm-martech/dm-assets/documents/Snapdragon-X-Plus-Product-Brief.pdf) | Poprzedni wybór, za duży |
| Snapdragon X (X1-26-100) | Tak, [Galaxy Book4 Edge z eUFS](https://www.samsung.com/us/computing/galaxy-books/galaxy-book4-edge/buy/galaxy-book4-edge-14-qualcomm-snapdragon-x-elite-512gb-sapphire-blue-np940xma-kb1us/) | Działa częściowo | [Karta układu](https://docs.qualcomm.com/doc/87-86493-1/87-86493-1_REV_C_Snapdragon_X_Platform_Product_Brief.pdf) nie wymienia UFS | Tańszy zamiennik, jeśli Qualcomm potwierdzi UFS 4 |
| Snapdragon X2 Plus | Tak, układ do laptopów | Wczesny etap | [UFS 4.0](https://www.cnx-software.com/2026/01/07/snapdragon-x2-plus-6-core-and-10-core-processors-target-low-power-windows-copilot-pcs/) | Następca, gdy Linux dojrzeje |
| Dragonwing QCM6490 | Tak, [Windows 11 IoT](https://learn.microsoft.com/he-il/windows/iot/iot-enterprise/hardware/supported/win11_ltsc_2024_qualcomm_processors) | Tak | [Tylko UFS 3.1](https://docs.qualcomm.com/doc/87-28733-1/87-28733-1_REV_F_QUALCOMM_QCS6490_QCM6490_Processors_Product_Brief.pdf) | Najłatwiejszy i mały, ale nie spełnia wymogu UFS 4 |
| Snapdragon 8 Gen 3 | Brak na liście Microsoftu | [Szeroka obsługa](https://archive.fosdem.org/2026/events/attachments/SXNNMZ-snapdragon_8_gen_3_mainline_from_day-1_patches_to_product_reality/slides/267187/fosdem_20_bqxykvk.pdf) | UFS 4.0 | Dobry tylko dla Linuksa |

**UFS 5:** [Samsung](https://news.samsung.com/global/samsung-unveils-industrys-fastest-ufs-5-0-solution) i [Kioxia](https://www.kioxia.com/en-jp/business/news/2026/20260729-2.html) już je pokazały, ale nie znalazłem układu, który łączy UFS 5 z oficjalnym Windows. Wybrany projekt nie używa UFS, tylko dysku SSD.

### Mniejszy procesor x86-64

Wybrany jest Intel Core Ultra 5 226V. Ma 16 GB RAM w tej samej obudowie, więc procesor z pamięcią zajmuje około 5 razy mniej płyty niż Snapdragon. Płyta i model 3D są już przeprojektowane.

| Układ | Miejsce z RAM | Moc według producenta | Dysk | USB4 i aparaty | Zakup |
| --- | --- | --- | --- | --- | --- |
| Snapdragon X1P-42-100 (poprzedni) | ok. 3700 mm² (założone 58 x 58 mm i dwie kości RAM) | brak danych dla trybu ok. 6 W | UFS 4.0 | USB4, dwa wejścia aparatów | Umowa z Qualcommem |
| **Intel Core Ultra 5 226V** (wybrany) | ok. 740 mm², [27,5 x 27 mm](https://ark.intel.com/content/www/us/en/ark/products/240955/intel-core-ultra-5-processor-228v-8m-cache-up-to-4-50-ghz.html) razem z RAM | 17 W, minimum 8 W | Ma [kontroler UFS](https://github.com/pciutils/pciids/blob/master/pci.ids), wersja do potwierdzenia. Pewny jest SSD NVMe | Thunderbolt 4. [Sterownik Linux](https://github.com/torvalds/linux/blob/master/drivers/staging/media/ipu7/ipu7.c) obsługuje cztery wejścia aparatów | Intel nie oferuje wersji do urządzeń wbudowanych. Gotowy [moduł do testów](https://www.dfrobot.com/product-3147.html) kosztuje 599 USD |
| Intel Core 5 320 | ok. 1050 mm², [35 x 25 mm](https://www.intel.com/content/www/us/en/products/sku/246018/intel-core-5-processor-320-6m-cache-up-to-4-60-ghz/specifications.html) i osobny RAM | 15 W, minimum 10 W | [UFS](https://www.mouser.com/catalog/specsheets/Intel_913965_001.pdf), wersja do potwierdzenia | Thunderbolt 4. Nie znalazłem wejść dla aparatów | Dostępny do urządzeń wbudowanych |
| Intel N150 | ok. 1010 mm², [35 x 24 mm](https://www.intel.com/content/www/us/en/products/sku/241636/specifications.html) i osobny RAM | 6 W | Ma kontroler UFS, wersja do potwierdzenia | Bez USB4. Ma układ obrazu dla aparatów | Dostępny do urządzeń wbudowanych, najwolniejszy |
| AMD Ryzen AI 5 330 | nie sprawdzałem, odpada przez moc | [28 W, minimum 15 W](https://www.amd.com/en/products/processors/laptop/ryzen/ai-300-series/amd-ryzen-ai-5-330.html) | nie sprawdzałem | Dwa porty USB4 | nie sprawdzałem |

Miejsce osobnego RAM w układach Core 5 i N150 liczę jako jedną kość 12,4 x 14 mm.

Co daje i co kosztuje ten wybór:

- **Zysk:** Windows i Linux instaluje się jak na zwykłym laptopie, a programy x86 działają bez emulacji. Zwolnione miejsce dostała bateria.
- **Ciepło:** obudowa bez wentylatora odda na stałe około 5–6 W (szacunek), a Intel podaje minimum 8 W. Krótkie zadania pójdą szybko, przy długich procesor zwolni.
- **Dysk:** telefon ma mały wymienny dysk NVMe. Pamięć UFS usunąłem, bo nie udało się potwierdzić jej wersji w tym procesorze.
- **RAM:** jest na stałe w procesorze, bez możliwości rozbudowy.
- **Dostępność:** układ jest z 2024 roku, a [Intel zapowiedział](https://www.tomshardware.com/pc-components/cpus/lunar-lakes-integrated-memory-is-an-expensive-one-off-intel-rejects-the-approach-for-future-cpus-due-to-margin-impact), że nie powtórzy procesora z RAM w obudowie. Przed projektem płyty trzeba sprawdzić, czy da się go kupić w małej liczbie.
- **Prototyp:** do prób na biurku polecam laptop z tym procesorem, nie moduł LattePanda. Moduł nie wyprowadza USB4 według karty sprzedawcy i wymaga dokupienia dysku, zasilacza i ekranu.

## Proponowane komponenty

| Element | Propozycja | Uwagi |
| --- | --- | --- |
| Procesor | Intel Core Ultra 5 226V, 8 rdzeni x86-64 | 27,5 x 27 mm. Trzeba sprawdzić, czy da się go kupić w małej liczbie |
| RAM | 16 GB LPDDR5X, minimum 8 GB | W obudowie procesora, bez rozbudowy |
| Pamięć | SSD NVMe M.2 2230, na przykład 512 GB lub 1 TB | Wymienny po zdjęciu klapki. Bez pamięci UFS |
| Ekran | OLED 7,0 cala, 19,5:9, ok. 1280 x 2772, 120 Hz | Panel na zamówienie; gotowy [panel 7 cali 1080 x 1920](https://www.displaymodule.com/products/7-0inch-amoled-display-1080x1920-dmkdo0700fhca) kosztuje 149 USD, ale ma 89 mm szerokości |
| Mostek ekranu | Lontium LT7911EXC, eDP na MIPI DSI | Procesor wyprowadza eDP, a panele telefonów używają MIPI |
| Łączność 5G | Moduł klasy [Quectel RM520N](https://www.quectel.com/product/5g-rm520n-series/), 30 x 52 x 2,3 mm | Sterownik Windows x64 trzeba dobrać razem z dostawcą |
| GPS i nawigacja | Odbiornik w modemie 5G: GPS, Galileo, GLONASS, BeiDou i QZSS | Zamówić wersję modemu z odbiornikiem. Sygnał łapią górne anteny |
| eSIM | Osobny układ eUICC w obudowie MFF2 | Bez tacki SIM |
| Wi-Fi i Bluetooth | Wi-Fi 7 i Bluetooth, moduł [Intel BE201](https://www.intel.com/content/www/us/en/products/sku/230079/intel-wi-fi-7-be201.html) | Moduł do wlutowania 12 x 16 x 1,7 mm |
| Bateria | 2 ogniwa po ok. 4800 mAh połączone szeregowo, krzemowo-węglowe, razem ok. 37,5 Wh | Pakiet na zamówienie. Ma tyle energii, co jedno ogniwo ok. 9600 mAh |
| Porty | Tylko 2x USB-C | Oba na dole, 15 mm od siebie. Każdy: USB4 40 Gb/s, monitor i ładowanie |
| Ładowanie | USB PD z PPS, do baterii ok. 60 W w spoczynku | [BQ25980](https://www.ti.com/product/BQ25980) ładuje szybko, a [BQ25798](https://www.ti.com/product/BQ25798) zaczyna i kończy ładowanie. Pełne 60 W wymaga zasilacza PPS 100 W |
| Ładowanie bezprzewodowe | Do 15 W, cewka z magnesami Qi2, odbiornik NuVolta NU1675 | Karta układu podaje zgodność z Qi2. Trzeba potwierdzić jego dostępność, a telefon musi przejść własny certyfikat |
| NFC | NXP PN7160, antena 59 x 59 mm wokół magnesów | Sterownik Windows trzeba napisać |
| Czytnik linii papilarnych | W przycisku zasilania, gabaryt Goodix GF3956 | Dostawca musi potwierdzić działanie w Windows i Linuksie |
| Chłodzenie | Miedziana płytka na procesorze, komora parowa 71 x 124 x 0,4 mm z wycięciem na cewkę i grafit | Bez wentylatora |
| Aparaty | Tył: główny 50 MP i szerokokątny 50 MP, przód 32 MP | Obsługa aparatu to najsłabszy punkt Linuksa |
| Obudowa | Rama z aluminium 7075, przykręcana klapka z poliwęglanu z włóknem szklanym | 80 x 167 x 12,5 mm |

Nie ma gniazda Jack 3,5 mm, tacki SIM ani czytnika kart.

## Model 3D i wymiary

Źródła modelu są w katalogu [model-3d](../model-3d/).

Model ma 121 części w skali 1:1, które się nie przenikają. Układ od góry: aparaty z ramieniem płyty głównej, płyta główna z procesorem, dwa ogniwa baterii obok siebie, a na dole płytka z dwoma portami USB-C i głośnikiem. Porty, przyciski, głośniki i mikrofony leżą w jednej linii na środku grubości telefonu. Na klapce w kremowym kolorze akcesoriów są kod QR i nazwa MSIG PC-PHØNE 01. Ekran pokazuje menu w stylu Fedora KDE Plasma Mobile bez dolnej belki z przyciskami; ikony są uproszczone.

Rogi obrazu mają promień 5,2 mm zamiast 9,2 mm, a rogi obudowy 8 mm zamiast 12 mm. Zaokrąglenia zasłaniają teraz łącznie około 23 mm² obrazu zamiast 73 mm², a elektronika ma więcej miejsca w narożach. Porty USB-C są osadzone w wycięciach płytki dolnej, dzięki czemu trafiają na środek grubości.

| Cecha | Ten projekt | [Xiaomi 17T Pro](https://www.mi.com/global/xiaomi-17t-pro/specs/) |
| --- | --- | --- |
| Ekran | 7,0 cala | 6,83 cala |
| Wysokość x szerokość | 167 x 80 mm | 162,2 x 77,5 mm |
| Grubość | 12,5 mm, z aparatem 14,7 mm | 8,25 mm |
| Masa | ok. 370 g, szacunek | 219 g |
| Bateria | 2 x 4800 mAh szeregowo, ok. 37,5 Wh, szacunek | 7000 mAh |

Procesor ma w modelu 27,5 x 27 x 1,35 mm, zgodnie z kartą Intela. Wolne miejsce po większym procesorze i pamięci UFS dostała bateria. Płyta jest krótsza o 12,4 mm, a obudowa ma te same wymiary. Pojemność wyliczyłem z objętości ogniw, przy 840 Wh na litr, więc producent musi ją potwierdzić.

**Ciepło i czas pracy (moje szacunki):**

- Obudowa odda bez wentylatora około 5–6 W przy ciepłej, ale znośnej powierzchni.
- Intel podaje dla tego procesora 17 W, a najmniej 8 W. Pełna moc będzie więc dostępna tylko w krótkich seriach.
- Bateria 37,5 Wh wystarczy na około 7 godzin przy 5 W albo około 4,5 godziny przy 8 W.

## Instalacja Windows i Linux przez USB-C

Telefon ma mieć otwarty UEFI, tak jak zwykły komputer, i startować z pendrive’a w dowolnym porcie. Płyta w wersji K daje 5 V na oba porty, więc pendrive powinien działać także wtedy, gdy drugi port ładuje.

1. Nagraj na pendrive zwykły obraz Windows 11 x64 albo Linuksa x86-64 i dołącz sterowniki telefonu.
2. Podłącz pendrive do jednego portu, a zasilacz lub hub z klawiaturą do drugiego.
3. Włącz wyłączony telefon, trzymając zasilanie i ściszanie. Otworzy się BIOS.
4. Wybierz pendrive i zainstaluj system na dysku SSD. Oba systemy mogą działać obok siebie.

| Przyciski przy włączaniu | Co się dzieje |
| --- | --- |
| Zasilanie i ściszanie | BIOS: ustawienia i wybór dysku startowego |
| Zasilanie i pogłaśnianie | Od razu start z pendrive’a |
| Samo zasilanie, trzymane długo | Wymuszone wyłączenie, także gdy kontroler przycisków się zawiesi |

W BIOS-ie głośność przesuwa zaznaczenie, a zasilanie zatwierdza, więc klawiatura nie jest potrzebna. Klawiatura USB też ma działać. Podobnie robi [Surface](https://support.microsoft.com/help/4023511), tylko z odwrotnymi przyciskami głośności. Płyta ma do tego połączenia, ale samo działanie musi zaprogramować dostawca BIOS-u.

### Windows 11: TPM 2.0 i Secure Boot

Na płycie jest pamięć na UEFI i zapasowy układ TPM 2.0. Samego programu UEFI jeszcze nie ma, bo musi go zrobić dostawca.

| [Wymaganie Microsoftu](https://learn.microsoft.com/en-us/windows/whats-new/windows-11-requirements) | W telefonie | Stan |
| --- | --- | --- |
| TPM 2.0 | TPM w procesorze i zapasowy układ SLB 9672 | Jest, musi go włączyć UEFI |
| UEFI z Secure Boot | Pamięć 64 MB na program UEFI | Program od dostawcy UEFI |
| Procesor, 4 GB RAM, dysk 64 GB | Core Ultra 5 226V, 16 GB RAM, dysk SSD | Spełnione |
| Ekran co najmniej 9 cali | 7 cali | Niespełnione na papierze |

**Domyślny ma być TPM w procesorze.** Laptop ASUS z tym samym procesorem ma w specyfikacji [Firmware TPM](https://www.asus.com/laptops/for-home/vivobook/asus-vivobook-s-14-oled-s5406/techspec/), czyli TPM bez osobnego układu. Układ [Infineon SLB 9672](https://mm.digikey.com/Volume0/opasdata/d220001/medias/docus/7160/SLB9672XU20FW1612XTMA1.pdf) zostaje jako zapas, gdyby dostawca UEFI nie uruchomił tego w procesorze. Działa tylko jeden naraz. Wybierz go przed instalacją Windows, bo po późniejszej zmianie BitLocker może zażądać klucza odzyskiwania.

**Ekran 7 cali nie powinien zablokować instalacji.** Z Windows 11 są sprzedawane 7-calowe [ROG Ally](https://rog.asus.com/nz/gaming-handhelds/rog-ally-series/) i [MSI Claw 7](https://us.msi.com/Handheld/Claw-7-AI-Plus-A2VMX), ten drugi z procesorem z tej samej rodziny. Aplikacja Microsoftu do sprawdzania zgodności [nie ocenia ekranu](https://www.notebookcheck.net/Microsoft-appears-to-drop-the-display-element-of-its-Windows-11-requirements-with-new-PC-Health-Check-app.563104.0.html). Przy sprzedaży telefonu z fabrycznym Windows trzeba to jednak uzgodnić z Microsoftem.

Dostawca UEFI musi zapewnić:

- start z dysku SSD i z pendrive’a na obu portach, także bez klawiatury;
- TPM w procesorze włączony domyślnie, a SLB 9672 do wyboru w ustawieniach;
- Secure Boot z certyfikatami Microsoftu z 2023 roku, bo te z 2011 roku [wygasły w 2026](https://support.microsoft.com/help/5062710), razem z certyfikatem dla programów rozruchowych Linuksa;
- możliwość wyłączenia Secure Boot i wgrania własnych kluczy;
- wejście do BIOS-u przyciskami, tak jak w tabeli wyżej;
- aktualizacje z Windows i Linuksa oraz naprawę przez pola serwisowe na płycie.

| Obszar | Windows 11 | Linux |
| --- | --- | --- |
| Start z SSD NVMe | Tak jak w laptopach z tym procesorem | Tak jak w laptopach z tym procesorem |
| Grafika | Sterownik Intela | Sterownik Intela w głównym jądrze, do sprawdzenia na prototypie |
| Bateria | Wymaga dostrojenia do telefonu | Wymaga dostrojenia do telefonu |
| Rozmowy głosowe | Do sprawdzenia, Windows nie jest systemem telefonicznym | Możliwe, zależy od modemu |

## Wnętrze telefonu

Wszystkie główne podzespoły, taśmy i śruby mieszczą się w obudowie 80 x 167 x 12,5 mm, a bateria ma dwa ogniwa po około 4800 mAh. Położenie części jest sprawdzone w modelu. Połączenia elektryczne i anteny musi zaprojektować inżynier.

| Warstwa od tyłu | Co zawiera |
| --- | --- |
| Tylna klapka | Klapka z tworzywa 0,55 mm (końce 0,95 mm) na 18 śrubach, uszczelka 0,2 mm i folia grafitowa 0,1 mm |
| Ładowanie i NFC | Antena NFC, magnesy Qi2, cewka i ferryt nad baterią, pod nimi pianka 0,7 mm |
| Chłodzenie | Komora parowa 0,4 mm nad procesorem i bokami baterii, miedziana płytka na procesorze, miękki kit termiczny na dysku SSD |
| Płyta główna, tył | Procesor z RAM, wymienny dysk SSD, układy ładowania i NFC; na ramieniu eSIM i zasilanie aparatów |
| Płyta główna, przód | Modem 5G ze złączem M.2, Wi-Fi 7, zasilanie procesora, mostek ekranu, 5 V dla portów USB-C |
| Płytka dolna | Dwa porty USB-C, dwa układy JHL9040R odnawiające sygnał USB4, głośnik, mikrofon, silnik wibracji |
| Przód | Półka ramy 0,8 mm, uszczelka 0,25 mm i ekran 1,4 mm |

| Połączenie | Rozwiązanie |
| --- | --- |
| Porty USB-C z płytą | Dwie taśmy po ok. 11 cm, po jednej na port, ustawione na sztorc po bokach baterii. Sygnał 40 Gb/s wymaga symulacji, razem z torami trzech dolnych anten |
| Ekran z płytą | Taśma przez szczelinę 15 x 1 mm w półce ramy |
| Bateria z płytą | Dwie taśmy i dwa złącza z tyłu płyty, dostępne zaraz po zdjęciu klapki |
| Aparaty i górny głośnik | Krótka taśma aparatów prosto na ramię płyty; głośnik dotyka styków płyty |
| Przyciski | Osobna taśma po prawej stronie, wspólna z czytnikiem linii papilarnych |
| Mocowanie płyt | 4 śruby M1,4 x 2,5 (jedna trzyma też uchwyt aparatów), 2 słupki dystansowe i stalowy zaczep lewej krawędzi płyty głównej |
| Mocowanie baterii | Dwa paski kleju z zakładkami do odklejania |

### Płyta główna na górze

Płyta główna leży teraz nad baterią i ma kształt litery L. Jej ramię wypełnia miejsce między aparatami a górnym głośnikiem. Obudowa zostaje bez zmian.

Po sześć otworów głośnika jest na górnej i na dolnej krawędzi. Dodałem po jednym na każdej, a wytrzymałości ramy z tą zmianą nie liczyłem ponownie.

Taki układ skraca taśmę aparatów z ponad 10 cm do około 1 cm, ale ma też koszty:

- **USB4:** droga od procesora do portów wydłużyła się do około 12 cm i biegnie bokami baterii. Dlatego układy JHL9040R, które odnawiają sygnał, przeniosłem na dół, tuż przy porty. Szacuję straty na około 7 dB przed nimi i około 1 dB za nimi. Producent układu i symulacja muszą potwierdzić, że to wystarczy na 40 Gb/s. Jeśli nie, port zejdzie do 20 Gb/s albo taśmę zastąpią cienkie przewody koncentryczne.
- **Ładowanie:** prąd płynie tą samą taśmą. Przy 60 W do baterii to około 4 A, więc szacuję stratę na około 0,2 W na port.
- **Ciepło:** procesor leży 15 mm od aparatów. Przed powiększeniem baterii było to 24 mm. Jest jednak mniejszy, więc ciepło skupia się na mniejszym polu. Temperaturę trzeba zmierzyć na prototypie.
- **Górny głośnik:** leży teraz obok ramienia płyty i znów ma pełne 6,6 mm grubości. Ramię zwęziłem z 36 do 17 mm, wszystkie układy się zmieściły. Ten głośnik służy też do rozmów.
- **Suwak mikrofonów i aparatów:** przeszedł na lewy bok, bo po prawej są przyciski.

### Dwa ogniwa i szybsze ładowanie

Bateria jest podzielona na dwa ogniwa po około 4800 mAh, połączone szeregowo. Ten sam prąd 5 A ładuje wtedy oba ogniwa naraz, więc moc rośnie z około 20 do około 40 W. Sam podział, bez połączenia szeregowego, nic by nie przyspieszył.

![Wnętrze telefonu od tyłu: dwa ogniwa obok siebie, płytka pakietu oraz dwie taśmy i dwa złącza baterii obok układu szybkiego ładowania](../obrazy/wnetrze-dwie-tasmy.png)

*Wnętrze telefonu od tyłu: dwa ogniwa obok siebie, płytka pakietu oraz dwie taśmy i dwa złącza baterii obok układu szybkiego ładowania*

| Cecha | Jedno ogniwo (wcześniej) | Dwa ogniwa szeregowo, 40 W |
| --- | --- | --- |
| Pojemność | ok. 10 000 mAh, 39 Wh | 2 x ok. 4800 mAh, 37,5 Wh |
| Moc do baterii | ok. 20 W | ok. 40 W |
| Do 50% | ok. 60 min | ok. 30 min |
| Do 80% | ok. 95 min | ok. 47 min |
| Do pełna | ok. 2 h 15 min | od 1 h 15 min do 1 h 35 min |
| Bateria cieplejsza od otoczenia, telefon odłożony | do ok. 12 °C | do ok. 19 °C |

To wyniki obliczeń, nie pomiary. Zmiana ma też koszty i warunki:

- **Pojemność:** przerwa 1 mm i dodatkowe krawędzie ogniw zabierają około 4%, dlatego nie zmieściło się 2 x 5000 mAh. System pokaże około 4800 mAh, ale przy dwa razy wyższym napięciu.
- **Zasilanie procesora:** układ RAA225019 przyjmuje najwyżej 4,5 V, a dwa ogniwa dają od 6 do 8,8 V. Doszedł więc układ [RAA489301](https://www.renesas.com/en/products/raa489301), który Renesas [przewidział dla tej rodziny procesorów](https://www.renesas.com/en/about/newsroom/renesas-collaborates-intel-best-class-power-management-solution-new-intel-core-ultra-200v-series). Zabiera on około 2–3% energii.
- **Ciepło:** pełne 40 W ma sens tylko wtedy, gdy telefon leży nieużywany. Podczas pracy przy 4 W ładowanie musi zwolnić do około 15 W, bo inaczej bateria byłaby o ponad 30 °C cieplejsza od otoczenia.
- **Zasilacz:** do 40 W wystarczy zwykły USB-C 65 W z napięciem 20 V. Wymagania dla 60 W są w następnej części.
- **Pakiet:** ogniwa muszą być dobrane parą i wymieniane razem. Płytka pakietu z układem klasy [BQ28Z610-R1](https://ti.com/product/BQ28Z610-R1) pilnuje każdego ogniwa i je wyrównuje.
- **Ładowanie bezprzewodowe:** zostaje do 15 W.

Redmi Note 12 Pro+ ma 5000 mAh i ładowanie 120 W. [GSMArena zmierzyła](https://www.gsmarena.com/xiaomi_redmi_note_12_pro_plus-review-2547p3.php) 23 minuty do pełna, a pełne 120 W tylko przy wygaszonym ekranie. Xiaomi opisuje podział baterii na dwa ogniwa przy tym samym ładowaniu 120 W w [modelu 11T Pro](https://www.mi.com/global/product/xiaomi-11t-pro-120w-xiaomi-hypercharge). Dla Note 12 Pro+ nie znalazłem takiego potwierdzenia od producenta.

Baterię, ładowanie i zabezpieczenia musi sprawdzić elektronik od baterii litowych, zanim ktokolwiek zamówi pakiet.

### Ładowanie do około 60 W w spoczynku

Takie ładowanie jest możliwe, ale najlepiej wychodzi przy połączeniu szeregowym i z układem na płycie głównej. Dodałem drugi układ, [BQ25980](https://www.ti.com/product/BQ25980), który ładuje dwa ogniwa szeregowo prądem do 8 A i traci mało energii. Dotychczasowy BQ25798 zaczyna i kończy ładowanie oraz działa ze zwykłymi zasilaczami.

Pełne 60 W utrzyma się przez około 20 minut, mniej więcej do połowy baterii. Potem telefon zwalnia, żeby ogniwa nie przekroczyły 45 °C.

| Wariant | Do 80% | Do pełna | Wniosek |
| --- | --- | --- | --- |
| 40 W, jeden układ na płycie głównej | ok. 48 min | ok. 1 h 15 min | Poprzednia wersja |
| 60 W, szeregowo, układ na płycie głównej | ok. 33 min | ok. 1 h | Wybrany |
| 60 W, szeregowo, układ na płytce dolnej | ok. 36 min | ok. 1 h | Trochę wolniej, bo jest cieplej |
| 60 W, równolegle, dwa układy na płycie głównej | ok. 36 min | ok. 1 h | Bez zysku, więcej części |
| 40 W, dotychczasowy układ przeniesiony na dół | ok. 55 min | ok. 1 h 20 min | Wolniej niż teraz |

To obliczenia dla 25 °C w pokoju i typowych ogniw. Przy 30 °C wybrany wariant potrzebuje około 39 minut do 80%, a przy słabszych ogniwach około 46 minut.

- **Połączenie równoległe:** przy tej samej mocy każde ogniwo dostaje taki sam prąd, więc ładuje się i grzeje tak samo. Wspólny przewód niósłby jednak około 15 A zamiast 8 A. USB-C daje najwyżej 5 A, więc potrzebne byłyby dwa układy typu [PCA9485](https://www.nxp.com/products/PCA9485UK), które czterokrotnie zwiększają prąd. Zaletą byłby brak dodatkowego zasilania procesora RAA489301.
- **Układ przy USB-C:** zmieściłby się, ale dolna płytka nie dotyka komory parowej, więc ciepło trudniej stamtąd odprowadzić. Byłby trochę lepszy tylko wtedy, gdy telefon jednocześnie pracuje i się ładuje.
- **Zasilacz:** pełne 60 W wymaga zasilacza USB-C [z regulowanym napięciem PPS](https://ti.com/document-viewer/lit/html/SLYT819/GUID-4C84B03F-0F97-46B9-981A-BA85CD1EC9E8) do 21 V i 5 A, czyli 100 W, oraz kabla na 5 A. Zasilacz PPS 65 W da około 50 W i 80% w około 38 minut. Bez PPS telefon ładuje się do 40 W.
- **Ogniwa:** muszą przyjmować prąd około 1,6 raza większy od swojej pojemności na godzinę. Dostawca musi to potwierdzić, a takie ogniwa mogą mieć trochę mniejszą pojemność.
- **Zużycie:** szybkie i ciepłe ładowanie skraca życie baterii, więc w ustawieniach warto dać limit 40 W, na przykład na noc.
- **Bezpieczeństwo:** szybki układ nie reguluje sam napięcia. Program i osobne zabezpieczenia muszą go odłączyć przy zbyt wysokiej temperaturze lub napięciu.

### Dwie taśmy i dwa złącza baterii

Pakiet łączy się z płytą główną dwiema taśmami, a każda niesie połowę prądu. Przy 60 W to około 4 A zamiast 8 A na złącze. Ogniwa dalej są połączone szeregowo na płytce pakietu, więc ochrona i wyrównywanie działają jak wcześniej.

- **Ciepło:** każde złącze grzeje się około cztery razy mniej: 0,05 W zamiast 0,21 W przy nowych stykach i 0,21 W zamiast 0,85 W przy zużytych.
- **Czas ładowania:** prawie się nie zmienia, nadal około 33 minut do 80%. Większość ciepła powstaje w ogniwach, nie w złączach.
- **Zapas:** gdy jedno złącze ma gorszy styk, drugie przejmie około 6 A. Złącza tej klasy, na przykład [JAE WP12](https://www.mouser.in/new/jae-electronics/jae-wp12-connectors/), przenoszą do 15 A.
- **Kontrola:** płyta sprawdza oba złącza. Gdy jedno jest odłączone, szybkie ładowanie się nie włączy i zostaje najwyżej 40 W.
- **Koszt:** przy wymianie baterii trzeba odpiąć dwa złącza zamiast jednego. Obrys płyty i pojemność baterii się nie zmieniły.

Podobnie jest w Redmi Note 12 Pro+: [instrukcja rozbierania](https://vrm24.com/instructions/how-to-disassemble-xiaomi-redmi-note-12-pro-plus) każe odłączyć dwa złącza baterii. Nie każdy telefon ze 120 W tak działa, bo [Xiaomi 12 Pro](https://www.gizchina.com/xiaomi-phones/xiaomi-detailed-how-in-house-surge-p1-chip-achieved-120w-single-cell-fast-charging) ma jedno ogniwo.

### Co dałoby 120 W

To tylko szacunek, projekt zostaje przy 60 W. Moc 120 W wymaga ogniw na duży prąd, które przyjmą 3,5 do 4 razy więcej niż ich pojemność na godzinę. Takie ogniwa mają mniejszą pojemność, zakładam ubytek 5 do 15%.

| Wariant | Pojemność ogniwa | Do 80% | Do pełna | Pełna moc trwa |
| --- | --- | --- | --- | --- |
| 60 W, obecny projekt | 4800 mAh | ok. 33 min | ok. 1 h | ok. 20 min |
| Zasilacz USB-C PPS 100 W, ogniwa na duży prąd | 4100 do 4500 mAh | 16 do 20 min | 22 do 32 min | 13 do 18 min |
| 120 W, ogniwa na duży prąd | 4100 do 4500 mAh | 14 do 19 min | 21 do 31 min | 7 do 10 min |

Przy 120 W straty w telefonie rosną z około 7,5 W do 12 do 17 W. Potrzebny byłby też mocniejszy układ ładowania i specjalny zasilacz, bo zwykły USB-C PPS kończy się na 100 W. Zysk wobec zwykłego zasilacza 100 W to tylko 1 do 2 minut do 80%.

W praktyce pełna moc też trwa krótko. OnePlus 15 z ładowaniem 120 W pobierał [w teście GSMArena](https://www.gsmarena.com/oneplus_15-review-2898p3.php) najwyżej około 77 W i naładował się do pełna w 41 minut.

### Ładowanie bezprzewodowe, NFC i czytnik

Cewka, magnesy i antena NFC mieszczą się między baterią a klapką, więc telefon nie jest grubszy. Ich środek leży 57 mm nad dolną krawędzią.

| Funkcja | Rozwiązanie w modelu | Windows i Linux |
| --- | --- | --- |
| Ładowanie bezprzewodowe | Cewka 44 mm z ferrytem i odbiornik [NU1675](https://nuvoltatech.com/uploads/01978352_1757473029.pdf), do 15 W | Ładuje sprzętowo, bez sterownika. Do sprawdzenia na prototypie |
| Magnesy Qi2 | Pierścień o średnicy 46–54 mm wokół cewki | Nie dotyczy |
| NFC | [PN7160](https://www.nxp.com/docs/en/data-sheet/PN7160_PN7161.pdf) i antena 59 x 59 mm wokół magnesów | Dla Windows [NXP nie ma sterownika](https://community.nxp.com/t5/NFC/PN7160-windows-driver/m-p/2010757), ale jest [przykład Microsoftu](https://learn.microsoft.com/en-us/windows-hardware/drivers/nfc/nfc-class-extension-quickstart), na którym można go oprzeć. W Linuksie układ wymaga próby |
| Czytnik linii papilarnych | W przycisku zasilania, gabaryt [Goodix GF3956](https://www.goodix.com/en/product/sensors/fingerprint_sensors/capacitive_fingerprint_sensors) | Nie znalazłem tak wąskiego czytnika z potwierdzonym działaniem w obu systemach. Musi mieć Windows Hello i być na [liście czytników dla Linuksa](https://fprint.freedesktop.org/supported-devices.html) |

Te dodatki mają swoją cenę:

- **Qi2:** poprzedni układ P9415-R miał tylko Qi 1.3, więc zamieniłem go na NU1675. Jego [karta](https://nuvoltatech.com/uploads/01978352_1757473029.pdf) podaje zgodność z Qi2 i profilem magnetycznym MPP. Nie znalazłem go w sprzedaży, a wysokość 0,5 mm założyłem. Telefon i tak musi przejść własny certyfikat Qi2. Zapasowy wybór to [NXP MWPR1516](https://nxp.com/design/design-center/development-boards-and-designs/high-voltage-mpp-wireless-charging-receiver:WPR1500-HVMPP), który wymaga dodatkowego prostownika.
- **Czytnik:** działanie w Windows i Linuksie ma potwierdzone [moduł z Framework Laptop 13](https://frame.work/products/fingerprint-reader-kit) za 29 USD. Pochodzi z przycisku laptopa, a sklep nie podaje jego wymiarów. Może służyć do testów na biurku, jeśli da się go podłączyć poza tym laptopem. Do telefonu trzeba zapytać Goodix albo EgisTec o wąski czytnik boczny na USB, który sam porównuje odciski.
- **Ciepło ładowania:** szacuję około 15 °C ponad otoczenie przy cewce i baterii. Razem z pracą procesora 4 W wychodzi około 30 °C, więc telefon powinien wtedy ograniczać moc procesora albo ładowania.
- **Ciepło pracy:** komora parowa ma wycięcie na cewkę, bo metal blokowałby ładowanie i NFC. Najcieplejsze miejsce przy 6 W jest przez to o około 2 °C cieplejsze.
- **Kompas:** magnesy mogą zakłócać jego wskazania. Trzeba to sprawdzić na prototypie.

Liczby o cieple pochodzą z uproszczonego obliczenia i trzeba je zmierzyć.

**Do rozwiązania przed zamówieniem części:**

- **Anteny:** cztery przerwy i dwie wstawki z tworzywa oddzielają górny i dolny odcinek ramy, które służą jako anteny 5G. Kolejne dwie anteny 5G i dwie Wi-Fi leżą pod tylną klapką. Dolne przerwy leżą teraz 9 mm od dolnej krawędzi (wcześniej 18 mm), bo bateria sięga niżej. Zasięg musi obliczyć i zmierzyć inżynier radiowy.
- **Dysk:** niskie gniazdo M.2 musi zmieścić się w 3 mm między płytą a komorą parową. Wysokość gniazda jest założona.
- **Ciepło ładowania:** układ ładowania leży z tyłu płyty, obok procesora i blisko komory parowej. Trzeba sprawdzić jego temperaturę przy pełnych 60 W.
- **Szczelność:** jest miejsce na uszczelki ekranu, tylnej klapki i aparatu oraz membrany głośników. Porty USB-C mają już własne uszczelki w ramie, opisane niżej. Przyciski, suwak i mikrofony potrzebują jeszcze uszczelnionych wersji. Klasę wodoodporności można podać dopiero po badaniu.
- **Wytrzymałość:** rama dobrze znosi zginanie, ale upadek na beton bez etui płasko na krawędź może ją uszkodzić. Liczby są w części „Wytrzymałość ramy”.

### Porty USB-C: mocowanie i uszczelnienie

Siłę z wtyczki przejmuje metalowa rama, a nie płytka z portami.

![Dół telefonu od tyłu bez mostka i z mostkiem oraz przekrój przez port: gniazdo, stalowa belka, nóżka mostka oparta o ściankę ramy, płytka, podpora i silikonowa uszczelka](../obrazy/porty-usb-c.png)

*Dół telefonu od tyłu bez mostka i z mostkiem oraz przekrój przez port: gniazdo, stalowa belka, nóżka mostka oparta o ściankę ramy, płytka, podpora i silikonowa uszczelka*

- **Nacisk do środka:** tuż za gniazdami leży stalowa belka, część mostka ze stali 17-4 PH. Trzy nóżki mostka opierają się o metalową ściankę ramy przy baterii.
- **Szarpanie na boki, w górę i w dół:** każde gniazdo jest ściśnięte między mostkiem a podporą w ramie. Mostek trzymają słupek z gwintem M1,6 i trzy śruby M1,4, które przechodzą przez otwory w płytce i wchodzą w metalowe podkładki ramy.
- **Uszczelnienie:** wokół każdego gniazda jest silikonowy pierścień, ściśnięty o około 20% w zagłębieniu dolnej ścianki ramy. Samo gniazdo też musi być szczelne w środku.
- **Naprawa:** zużyte porty wymienia się razem z płytką dolną, po odkręceniu mostka i dwóch śrub. Niczego nie trzeba odklejać.

| Obciążenie jednego portu | Mostek i rama |
| --- | --- |
| Pchanie 100 N (ok. 10 kg): o ile cofa się gniazdo | ok. 0,01 mm |
| Pchanie 100 N: największe naprężenie w płytce | poniżej 15 MPa |
| Wyginanie w górę lub w dół, 1 Nm: lutowane łapki gniazda | ok. 80 MPa |
| Wyginanie na boki, 1 Nm: lutowane łapki gniazda | ok. 40 MPa |

To szacunki metodą elementów skończonych, bez próby na gotowej części. Dla porównania zwykłe włożenie wtyczki wymaga 5–20 N, a [próba USB-IF na wyginanie](https://docs.ampnuts.ru/eevblog.docs/Standards/USB%203.1/usb_31_030215/USB%20Type-C/USB%20Type-C%20ECNs/USB%20Type-C%20ECN%20wrenching%20test.pdf) wymaga braku uszkodzeń przy 0,75 Nm.

**Płytka z portami:** ma trzy otwory 1,6 mm na śruby mostka, a jej narożniki przy gniazdach są zaokrąglone.

| Sytuacja | Największe naprężenie w samej płytce |
| --- | --- |
| Trzymanie luzem, nacisk 3 N na koniec | ok. 50 MPa |
| Skręcanie, gdy podparcie ma 0,1 mm różnicy wysokości | ok. 15 MPa |
| Upadek w etui na ekran | ok. 55 MPa |
| Upadek w etui na plecki | ok. 45 MPa |

Laminat FR-4 pęka zwykle przy kilkuset MPa. Luty i małe elementy znoszą mniej, dlatego pod nóżkami mostka nie ma żadnych elementów, a przy narożnikach są tylko same gniazda.

Płytkę dolną wkłada się pod kątem, nosami gniazd w otwory, i obraca w dół. Sprawdzono to na uproszczonych bryłach.

**IP68 jest celem, a nie potwierdzoną klasą.** Do zrobienia:

- **Gniazdo:** kandydat to [Same Sky UJ40-C-MSMT-TR-68](https://www.sameskydevices.com/product/interconnect/connectors/usb-connectors/uj40-c-msmt-tr-68), czyli USB4 40 Gb/s, IP68, 10 000 cykli i uszczelka w komplecie. Nie mam jego rysunku, więc zagłębienie w ramie i otwór w płytce trzeba dopasować przed produkcją.
- **Woda w porcie:** sterownik USB-C powinien wykryć wilgoć i odciąć zasilanie gniazda. [Texas Instruments opisuje tę funkcję](https://www.ti.com/lit/pdf/SDAA491) dla TPS25751A. Dla obecnego kandydata CYPD8225 jej nie potwierdziłem.
- **Reszta obudowy:** przyciski, suwak, mikrofony i klapka też muszą być szczelne. O klasie decyduje badanie całego prototypu.
- **Anteny:** nowe metalowe części leżą przy dolnej antenie, więc inżynier radiowy musi uwzględnić je przy strojeniu.

### GPS i nawigacja

Telefon ma GPS. Odbiornik jest w modemie 5G klasy Quectel RM520N-GL i korzysta z satelitów GPS, Galileo, GLONASS, BeiDou i QZSS. Nie trzeba więc osobnego układu, a wymiary telefonu i bateria są bez zmian. Kompas i czujniki ruchu, potrzebne do kierunku na mapie, były na płycie już wcześniej.

![Góra telefonu od tyłu z zaznaczonymi dwiema antenami GPS oraz płyta od strony ekranu z modemem 5G i GPS](../obrazy/gps-w-telefonie.png)

*Góra telefonu od tyłu z zaznaczonymi dwiema antenami GPS oraz płyta od strony ekranu z modemem 5G i GPS*

- **Anteny:** modem odbiera GPS [dwoma z czterech gniazd antenowych](https://e2e.ti.com/cfs-file/__key/communityserver-discussions-components-files/138/rm520_5F00_modem_5F00_datasheet.pdf). Podłączyłem je do górnych anten, bo dłoń zasłania je rzadziej. Główne pasmo L1 idzie do górnego odcinka ramy.
- **Dokładniejsze pasmo L5:** antena w rogu jest dziś na nie za mała. Musi ją powiększyć i dostroić inżynier radiowy. Bez tego GPS działa na samym L1.
- **Wyłączanie:** system może wyłączyć odbiornik osobnym sygnałem, bez wyłączania 5G.
- **Linux:** położenie z modemu podaje program [ModemManager](https://freedesktop.org/software/ModemManager/api/latest/gdbus-org.freedesktop.ModemManager1.Modem.Location.html). Działanie z tym modelem trzeba sprawdzić, bo przy połączeniu PCIe modem [nie wysyła ciągłych danych GPS](https://forums.quectel.com/t/rm520-gl-no-nmea-output/44083).
- **Windows:** mapy dostaną położenie tylko wtedy, gdy dostawca modemu da [sterownik GNSS](https://learn.microsoft.com/en-my/Windows-hardware/drivers/gnss/gnss-driver-architecture). Trzeba o niego zapytać przed zakupem.

Dokładność i czas łapania sygnału można podać dopiero po pomiarze na prototypie.

### Czujnik światła i zbliżenia

Pod ekranem, obok przedniego aparatu, jest jeden mały układ z dwoma czujnikami. Czujnik światła dobiera jasność ekranu, a czujnik zbliżenia pozwala zgasić ekran przy uchu. Z zewnątrz go nie widać, a wymiary telefonu, bateria i front są bez zmian.

![Telefon z zaznaczonym miejscem czujnika obok przedniego aparatu oraz przekrój: szkło hartowane, klej, ekran OLED, okienko w ramie i czujnik na taśmie aparatów](../obrazy/czujnik-swiatla-i-zblizenia.png)

*Telefon z zaznaczonym miejscem czujnika obok przedniego aparatu oraz przekrój: szkło hartowane, klej, ekran OLED, okienko w ramie i czujnik na taśmie aparatów*

| Cecha | Czujnik |
| --- | --- |
| Układ | ams OSRAM [TMD3721](https://ams-osram.com/products/sensor-solutions/ambient-light-color-spectral-proximity-sensors/ams-tmd3721-advanced-alscolor-and-proximity-sensor-module-for-behind-oled-applications), przeznaczony do pracy za ekranem OLED |
| Wymiary | 4,65 x 1,86 x 0,9 mm |
| Zasięg zbliżenia | Wykrywa ucho z około 3 cm, zwalnia przy około 5 cm |
| Miejsce | 7,5 mm w prawo od środka i 10,6 mm od górnej krawędzi, patrząc na ekran |
| Mocowanie | Na taśmie aparatów, za okienkiem 5,4 x 2,6 mm w ramie, z czarną pianką dookoła |
| Odstępy | 0,37 mm do ramy, 0,5 mm do ekranu, 2,2 mm do aparatu i głośnika |

- **Przez szkło hartowane:** odczyt światła spadnie najwyżej o około 8%, a sygnał zbliżenia o około 5%. To moje szacunki, bez próby. Po naklejeniu szkła czujnik trzeba skalibrować.
- **Jakie szkło:** zwykłe, przezroczyste. Szkło prywatyzujące, z filtrem światła lub z nadrukiem u góry może czujnik zasłonić.
- **Rama:** w obliczeniach okienko nie zmienia wyraźnie jej wytrzymałości.
- **Suwak prywatności:** nie wyłącza czujnika, bo czujnik nie nagrywa obrazu ani dźwięku.

Trzeba jeszcze potwierdzić:

- **Ekran:** dostawca panelu musi zostawić za czujnikiem okienko bez folii i podać, ile światła i podczerwieni panel przepuszcza. To największa niewiadoma. Nadajnik podczerwieni może też dać widoczną plamkę na obrazie.
- **System:** dostawca UEFI musi udostępnić czujnik jako standardowy czujnik HID, [zalecany przez Microsoft](https://learn.microsoft.com/en-us/windows-hardware/design/component-guidelines/ambient-light-sensors). Gaszenie ekranu przy uchu zależy też od programu do rozmów. Dla Plasma Mobile jest [zgłoszenie](https://invent.kde.org/plasma-mobile/plasma-dialer/-/issues/60), że na jednym z telefonów to nie działało.
- **Zakup:** nie znalazłem ceny ani dostępności TMD3721. Zapasem jest [TCS3720](https://www.farnell.com/datasheets/4327688.pdf) z osobnym nadajnikiem podczerwieni.

## Przykręcana klapka i wymiana baterii

Klapkę trzyma 18 jednakowych płaskich śrub M1,2 x 2,5: po 4 na długich bokach, 8 na końcach i 2 przy procesorze. Nie ma zatrzasków, więc nic się nie łamie przy otwieraniu. Wymiary telefonu się nie zmieniają.

1. Wyłącz telefon i odkręć 18 śrub.
2. Podważ klapkę paznokciem w wycięciu na dolnej krawędzi i zdejmij ją. Komora parowa i cewka schodzą razem z nią. Cewka dotyka sprężynek na płycie, więc nie ma taśmy do odpinania.
3. Najpierw odłącz oba złącza baterii.
4. Wyciągnij dwa paski kleju za zakładki i wyjmij cały pakiet z dwoma ogniwami. Nie podważaj go metalem i nie rozdzielaj ogniw.
5. Włóż nowy, cały pakiet na nowe paski, podłącz go, załóż klapkę i dokręć śruby. Nie wymieniaj tylko jednego ogniwa.

| Element | Rozwiązanie |
| --- | --- |
| Materiał klapki | Poliwęglan z włóknem szklanym. Cienkie szkło łatwo pęka przy otworach, a metal zasłoniłby anteny |
| Śruby | Łeb 2,0 x 0,35 mm, schowany 0,15 mm pod powierzchnią. Jeden rozmiar i jeden śrubokręt |
| Gwinty | Mosiężne tulejki na końcach, gwint w aluminium na bokach, stalowe słupki przy procesorze. Boczne występy wymagają freza bocznego |
| Uszczelka | Silikonowa, wielorazowa. Ma 1 mm szerokości, a przy bocznych śrubach 0,5 mm. Łby śrub potrzebują własnych podkładek uszczelniających |
| Kontakt z procesorem | Nietwardniejący kit termiczny, prawie bez nacisku na klapkę. Po otwarciu trzeba nałożyć nowy |

Naprawę ułatwiają jeszcze trzy rzeczy:

- **Wycięcie na paznokieć:** ma 12 mm szerokości i leży na dolnej krawędzi. Uszczelka jest w tym miejscu węższa (około 0,45 mm), więc szczelność trzeba tu sprawdzić osobno.
- **Kod QR na klapce:** zawiera krótką instrukcję jako tekst, więc działa bez internetu. Gdy powstanie strona z pełną instrukcją, kod może prowadzić do niej.
- **Dwie zapasowe śruby:** są wkręcone w schowek w rogu przy górnym głośniku. Pasują w każde miejsce klapki.

### Dwa tylne aparaty

Dwa tylne aparaty stoją tuż obok siebie, pod jedną wspólną osłoną. Między modułami jest 0,8 mm, a środki obiektywów dzieli 12,75 mm (wcześniej 20,5 mm).

Płyta główna ma wycięcie na aparaty i nigdzie ich nie dotyka. Najbliżej, w odległości 0,8 mm, leży jej krawędź pod aparatem głównym.

Aparaty trzyma metalowy uchwyt. Jedna śruba M1,4 mocuje razem uchwyt i ramię płyty.

| Miejsce | Luz w modelu |
| --- | --- |
| Aparat główny do klapki | 0,35 mm |
| Aparat szerokokątny do klapki | 0,4 mm |
| Aparat szerokokątny do przedniego | 4,3 mm |
| Uchwyt do procesora | 14,5 mm |
| Uchwyt do taśmy | 0,3 mm |

| Aparat | Moduł w modelu | Co jest pewne |
| --- | --- | --- |
| Główny 50 MP | 14 x 14 mm, 9,1 mm z obiektywem | Miejsce założone na typowy moduł ze stabilizacją |
| Szerokokątny 50 MP | 9,9 x 9,9 x 5,6 mm | Gabaryt [modułu z matrycą Samsung JN1](https://dothecamera.com/product/samsung-s5kjn1-50mp-camera-module-mipi-af-30pin/), ale z obiektywem 74°. Wersję szerokokątną trzeba dobrać |

Nowy procesor usuwa jedno ograniczenie:

- **Osobne wejścia:** [sterownik Linux](https://github.com/torvalds/linux/blob/master/drivers/staging/media/ipu7/ipu7.c) opisuje cztery wejścia, więc każdy z trzech aparatów ma swoje. Przełącznik nie jest już potrzebny.
- **Skutek:** oba tylne aparaty mogą być podłączone jednocześnie. Trzeba sprawdzić, czy sterownik pozwoli im pracować naraz.
- **Rozdzielczość:** nie znalazłem jeszcze największej rozdzielczości obsługiwanej przez ten procesor. Pełne 50 MP może nie działać, a zwykłe zdjęcia miałyby 12,5 MP.
- **Sterowniki:** Linux ma [sterownik matrycy JN1](https://github.com/torvalds/linux/blob/master/drivers/media/i2c/s5kjn1.c). Dla Windows sterowniki i strojenie obrazu trzeba zamówić u dostawcy modułu.

Podgląd z szerokiego kąta trzeba jeszcze sprawdzić na prawdziwym obiektywie, żeby pierścień nie zasłaniał rogów zdjęcia.

### Wyłącznik mikrofonów i aparatów

Suwak na lewym boku (patrząc na ekran), naprzeciwko przycisku zasilania, odcina zasilanie obu mikrofonów i wszystkich trzech aparatów. W górnej pozycji wszystko działa. W dolnej pojawia się pomarańczowe pole i żaden program nie włączy mikrofonu ani aparatu.

- Suwak przesuwa się o 4 mm i wystaje tylko 0,4 mm, żeby nie przełączał się w kieszeni.
- Elektronik musi zaprojektować odcięcie zasilania i dobrać przełącznik. W modelu jest na niego miejsce 3,4 x 3 x 12 mm.
- Po ponownym włączeniu system może potrzebować chwili albo restartu programu, żeby znów wykryć aparat. Trzeba to sprawdzić w Windows i Linuksie.
- Wyłącznik nie działa na mikrofony w słuchawkach Bluetooth i USB-C.
- Otwór suwaka wymaga uszczelnienia, tak samo jak przyciski.

### Wypuklanie klapki

Poprzednia klapka z 6 śrubami i zatrzaskami rzeczywiście by się wypuklała. Nowa odkształca się najwyżej o około 0,3 mm, jeśli chłodzenie używa miękkiego kitu.

| Miejsce | 6 śrub i zatrzaski, twarde podkładki | 18 śrub, twarde podkładki | 18 śrub, miękki kit |
| --- | --- | --- | --- |
| Boczne krawędzie | 1,3 mm | 0,3 mm | 0,1 mm |
| Środek nad procesorem | 2,2 mm | 1,2 mm | 0,25 mm |
| Nad baterią | 0,6 mm | 0,1 mm | 0 mm |
| Górna i dolna krawędź | 2,5 mm | 0,3 mm | 0,3 mm |

To obliczenia dla płyty z nacisku uszczelki 0,1 N/mm oraz chłodzenia 20 i 10 kPa (twarde podkładki) albo 5 kPa (kit). Naciski są moimi założeniami. Cztery śruby są bliżej narożników niż wcześniej, więc nawet dwa razy twardsza uszczelka daje tylko około 0,3 mm. Nie liczyłem odkształceń od ciepła ani nowego miejsca nad cewką, gdzie klapkę podpiera pianka. Spuchnięta bateria wypchnie każdą klapkę i trzeba ją wtedy od razu wymienić.

### Próbny wydruk 3D

Wydruk sprawdza pasowanie klapki, położenie 18 śrub i wygodę otwierania. Wypuklanie pokaże tylko w przybliżeniu, bo nylon jest bardziej miękki niż docelowe tworzywo, a klapka do druku nie ma płyty chłodzącej.

| Plik | Wymiary | Jak drukować |
| --- | --- | --- |
| rama-telefonu.stl | 80 x 167 x 12,5 mm | Nylon PA12, metoda SLS lub MJF |
| klapka-tylna.stl | 76,6 x 163,6 x 1,75 mm | Nylon PA12, metoda SLS lub MJF |
| atrapa-wnetrza.stl | 70,6 x 123,1 x 8,5 mm | Zwykła drukarka z PLA, wypełnienie 15% |

Pliki do druku różnią się od projektu:

- Rama jest jedną częścią, bez podziału na aluminium i tworzywo.
- Klapka ma 1 mm grubości i wystaje z tyłu o 0,45 mm. Drukarnie zalecają [co najmniej 1 mm](https://www.materialise.com/en/academy/industrial/design-am/pa12-mjf), a docelowa klapka ma 0,55 mm.
- Luz między klapką a ramą to 0,4 mm z każdej strony, bo dokładność druku wynosi około 0,3 mm.
- Śruby wkręca się prosto w plastik, w otwory 1 mm. Nie ma mosiężnych nakrętek.
- Napis MSIG PC-PHØNE 01 jest wgłębiony na 0,3 mm. W gotowym telefonie byłby znakowany laserem.
- Rama ma wycięcie na paznokieć, schowek na zapasowe śruby i otwór suwaka. Samego suwaka i kodu QR nie ma w plikach, bo są zbyt drobne do tego druku.

Potrzebne są też: 20 śrub (w tym 2 zapasowe do schowka) M1,2 x 2,5 z płaskim łbem o średnicy 2 mm (warto mieć kilka zapasowych), miękki sznurek silikonowy 1 mm, wiertło 1 mm, szczelinomierz i prosta linijka.

1. Oczyść otwory wiertłem 1 mm, obracając je w palcach.
2. Włóż atrapę i przykręć klapkę bez uszczelki. Sprawdź, czy wszystkie śruby trafiają w otwory, a łby się chowają.
3. Zdejmij klapkę, ułóż uszczelkę i przykręć ją ponownie, zaczynając od środka boków.
4. Przyłóż linijkę w poprzek klapki i zmierz szczelinomierzem wypuklenie na bokach, przy procesorze i na końcach.
5. Zmierz czas otwarcia i zamknięcia. Zapisz, które śruby przeszkadzają.

Wydruk nie nadaje się do prób upadku, szczelności ani temperatury. Nie wkładaj do niego prawdziwej baterii.

## Płytka drukowana

Wszystkie układy mieszczą się na dwóch płytkach: głównej w kształcie L (73 x 62,3 mm z ramieniem) i małej dolnej z portami USB-C. To projekt wstępny, wersja R, z 99 elementami i 136 grupami połączeń. Nie ma jeszcze ścieżek ani prawdziwych pól lutowniczych, więc plików nie wolno wysłać do produkcji.

### Przegląd przed wersją finalną

Płyta nie jest jeszcze gotowa do wersji finalnej. Przejrzałem ją układ po układzie i porównałem z kartami producentów. Braki, które dało się usunąć w projekcie, są usunięte w wersji K. W wersji L doszedł zapasowy układ TPM 2.0, w wersji M podłączenie czujnika światła i zbliżenia, w wersji N złącza górnych anten dla 5G i GPS, a w wersji R otwory w płytce dolnej na śruby mostka, który trzyma porty. Resztę muszą zrobić firmy z drugiej tabeli.

| Obszar | Było w porządku | Poprawione w wersji K |
| --- | --- | --- |
| Dźwięk | Osobny wzmacniacz górnego i dolnego głośnika, dwa mikrofony, suwak odcina mikrofony. Słuchawki przez USB-C lub Bluetooth | Wzmacniacze z listy, którą Linux obsługuje na tym procesorze: [CS35L56](https://docs.kernel.org/6.18/sound/codecs/cs35l56.html) lub RT1320 |
| BIOS i przyciski | Przyciski idą do kontrolera EC, więc działają przed startem systemu | Stałe zasilanie EC, sygnały startu procesora, wymuszone wyłączenie, pola serwisowe do naprawy BIOS-u |
| USB i pendrive | Linie danych obu portów idą prosto do procesora | 5 V dla pendrive’a i klawiatury na obu portach, także gdy drugi port ładuje. Sterowanie układów USB4 i ochrona linii danych |
| Modem i anteny | Cztery anteny 5G, z których dwie górne odbierają też GPS, dwie anteny Wi-Fi i antena NFC | Droga do trzech dolnych anten, włączanie i reset modemu, [czujnik zbliżenia dłoni](https://www.digikey.ca/en/products/detail/semtech-corporation/SX9324ICSTRT/16212738), który zmniejsza moc nadawania |
| Zasilanie | Bateria, ładowanie i zasilanie procesora | Kolejność włączania, reset układów, trzy czujniki temperatury |
| Ekran, aparaty, czujniki | Obraz, dotyk, trzy aparaty, czytnik palca, NFC | Sterowanie mostka ekranu i aparatów, sterownik lampy LED, kompas odsunięty od cewek i magnesów |
| Dysk | SSD NVMe na czterech liniach PCIe | Reset dysku |

Te rzeczy blokują wersję finalną:

| Co blokuje | Dlaczego | Kto to może zrobić |
| --- | --- | --- |
| Dokumentacja i zakup procesora | Bez niej nie ma układu nóżek, pełnej listy napięć ani kolejności włączania | Intel lub dystrybutor, po umowie |
| BIOS (UEFI) i program EC | [Publiczny pakiet startowy Intela](https://github.com/intel/FSP) nie obejmuje tego procesora, więc darmowy coreboot odpada | Firma od UEFI, np. AMI, Insyde lub Phoenix |
| Prawdziwy schemat i ścieżki | Obecny plik pokazuje tylko grupy połączeń. Taśmy USB4 wymagają symulacji, a teraz niosą też tory dolnych anten | Elektronik od szybkich sygnałów i baterii litowych |
| Sterownik USB-C | Kandydatem jest [CYPD8225](https://www.infineon.com/part/CYPD8225-97BZXI). Jego karta nie wymienia PPS, a bez PPS ładowanie spada do 40 W | Infineon i elektronik |
| Ekran | Mostek musi sam uruchomić panel, inaczej BIOS nie pokaże się na ekranie telefonu | Dostawca panelu i producent mostka |
| Anteny | Strojenie, pomiar promieniowania przy ciele i certyfikacja | Laboratorium radiowe |
| Sterowniki | Strojenie dźwięku i aparatów 50 Mpx, NFC w Windows, czytnik palca, rozmowy przez modem | Producenci tych układów |

*Diagram: Wszystkie szybkie sygnały i zasilanie zbiegają się w procesorze (Schemat blokowy płyty głównej i dolnej)*

2 porty USB-C · z ochroną, płytka dolna\
2 x JHL9040R · odnawiają sygnał USB4\
BQ25798 i BQ25980 · ładowanie zwykłe i szybkie\
Bateria 2 x 4800 mAh · dwa ogniwa szeregowo\
Cewka i NU1675 · ładowanie bezprzewodowe\
Core Ultra 5 226V · 16 GB RAM w obudowie\
Zasilanie RAA225019 · przez RAA489301, 3,8 V\
Suwak prywatności · odcina samo zasilanie\
Dysk SSD NVMe\
Wi-Fi 7 i Bluetooth\
Modem 5G i eSIM\
Mostek i ekran OLED\
NFC i czytnik palca\
Mikrofony i aparaty · 2 mikrofony, 3 aparaty

### Rozmieszczenie

Procesor, dysk SSD, układy ładowania i NFC leżą od strony tylnej klapki, przy komorze parowej. Zasilanie procesora leży od strony ekranu, a układ, który obniża dla niego napięcie dwóch ogniw, tuż nad procesorem od strony klapki. Na ramieniu są złącze aparatów, eSIM, wzmacniacz górnego głośnika, kompas i sterownik lampy. Przetwornica 5 V dla portów leży od strony ekranu, obok gniazda modemu. Oba układy JHL9040R są na płytce dolnej, tuż przy portach.

![Rozmieszczenie elementów na płycie głównej z obu stron, wersja N, ze złączami górnych anten dla 5G i GPS](../plytka-drukowana/rozmieszczenie-plyta-glowna.png)

*Rozmieszczenie elementów na płycie głównej z obu stron, wersja N, ze złączami górnych anten dla 5G i GPS*

![Rozmieszczenie elementów po obu stronach płytki dolnej, wersja R, z trzema otworami na śruby mostka](../plytka-drukowana/rozmieszczenie-plytka-dolna.png)

*Rozmieszczenie elementów po obu stronach płytki dolnej, wersja R, z trzema otworami na śruby mostka*

### Warstwy płyty głównej

Płyta ma 12 warstw i około 0,8 mm grubości. Płytka dolna ma 6 warstw.

| Warstwa | Przeznaczenie |
| --- | --- |
| 1 | Procesor, gniazdo SSD, ładowanie i NFC |
| 2 | Masa |
| 3 | Sygnały PCIe i USB4 |
| 4 | Masa |
| 5 | Aparaty i ekran |
| 6 | Zasilanie rdzeni procesora |
| 7 | Szyna baterii do 8,8 V i szyna systemowa 3,8 V |
| 8 | Sygnały |
| 9 | Masa |
| 10 | Wolne sygnały i USB |
| 11 | Masa |
| 12 | Zasilanie, łączność i złącza |

Pary USB4 mają mieć 85 Ω. Według mojego obliczenia daje to ścieżka około 45–50 µm z odstępem 65 µm wewnątrz płyty i 75 µm z odstępem 100 µm na zewnątrz. Wytwórca płyty musi te wartości potwierdzić.

### Co jest pewne, a co założone

| Obszar | Potwierdzone w źródle | Do ustalenia | Kto może to ustalić |
| --- | --- | --- | --- |
| Procesor | Wymiar 27,5 x 27 mm, RAM w obudowie, Thunderbolt 4 | Zakup w małej liczbie, praca poniżej 8 W | Intel lub dystrybutor |
| Zasilanie | [RAA225019](https://www.renesas.com/en/products/raa225019), 5 x 3,7 mm, zasilany z 2,7–4,5 V. Przed nim RAA489301, 4 x 4 mm, od 2 do 5 ogniw | Zasilanie RAM i 1,8 V, wielkość cewek i kolejność włączania | Intel, Renesas i elektronik |
| Ładowanie | BQ25798, od 1 do 4 ogniw szeregowo, do 5 A. BQ25980, 2 ogniwa szeregowo, do 8 A | Obsługa PPS w nowym sterowniku USB-C. Kandydat CYPD8225 zastępuje TPS65994AD, niezalecany do nowych projektów | Elektronik od baterii litowych |
| Ładowanie bezprzewodowe | NU1675, 3,32 x 2,39 mm, zgodny z Qi2 według karty układu | Dostępność i wysokość odbiornika, dobór cewki i kondensatorów, certyfikat Qi2 | Dostawca odbiornika i elektronik |
| NFC i czytnik palca | PN7160, 6 x 6 mm. Czytnik 14,3 x 2,4 x 1,3 mm | Strojenie anteny obok magnesów, sterowniki, zgodność czytnika | Inżynier radiowy i dostawca czytnika |
| RAM | 16 GB w obudowie procesora | Nie trzeba prowadzić ścieżek RAM na płycie | Nic do ustalenia |
| USB4 | [JHL9040R](https://www.intel.com/content/www/us/en/products/sku/211299/intel-jhl9040r-thunderbolt-4-retimer/specifications.html), 6 x 6 mm, jeden na port | Straty w taśmie 11 cm i złączach, szacunek ok. 7 dB do JHL9040R | Elektronik, symulacja |
| Ekran | Wyjście eDP w procesorze | Mostek eDP na MIPI i sam panel | Dostawca panelu |
| Suwak | Zasada: odcina zasilanie | Dokładny układ | Elektronik |
| Radio | Złącza i miejsce na moduły | Anteny i certyfikacja | Laboratorium radiowe |

Największe ryzyko to dostęp do procesora i jego dokumentacji oraz praca przy 5–6 W, czyli poniżej minimum Intela. Rozmiar procesora nie jest już ryzykiem.

### Co sprawdziłem

- **Rozmieszczenie:** KiCad nie znalazł kolizji ani zbyt małych odstępów. Połączenia są celowo niepoprowadzone.
- **Schemat:** wszystkie 136 grup połączeń zgadza się z listą elementów.
- **Przegląd funkcji:** skrypt szuka 111 potrzebnych połączeń w 25 funkcjach i w wersji R znajduje wszystkie. W wersji J, przed poprawkami, brakowało 49 z 99. Listę potrzebnych połączeń ułożyłem sam, więc nie zastępuje ona sprawdzenia przez elektronika.
- **Model 3D:** żadne części nie zachodzą na siebie. Nad najwyższą cewką zostaje 0,55 mm do karty modemu.
- **Niesprawdzone:** nagrzewanie się układów zasilania pod modemem, zakłócenia i jakość sygnału, zwłaszcza w długich taśmach USB4, którymi idą też tory dolnych anten.

## Wytrzymałość ramy

W etui rama ma około 1,4–2 razy zapasu przy upadku z 1 m na beton: na dolny róg, płasko na dolną krawędź i płasko na długi bok. Bez etui zapas zostaje tylko przy upadku na róg, a upadek płasko na dolną krawędź albo długi bok może ramę uszkodzić. Przy zginaniu zapas jest duży.

Liczyłem samą ramę z tworzywem i słupkami śrub, metodą elementów skończonych, bez usztywnienia od ekranu i klapki. Liczyłem dla masy 371 g bez etui i 401 g w etui. Po podziale baterii telefon jest o około 3 g lżejszy, więc wyniki zostają. Wszystkie wyniki to szacunki.

| Przypadek | Wynik | Ocena |
| --- | --- | --- |
| Zginanie siłą 250 N (ok. 25 kg) na środku | Ugięcie 0,2 mm, naprężenie 84 MPa przy granicy 503 MPa | Zapas ok. 6 razy |
| Upadek na dolny róg z 1 m, miękkie podłoże, ok. 1,55 kN | Tworzywo ok. 40 MPa przy wytrzymałości 210 MPa | Zapas ok. 5 razy |
| Upadek na dolny róg z 1 m, beton, do ok. 7,5 kN | Tworzywo ok. 180–190 MPa przy wytrzymałości 210 MPa | Mały zapas, ok. 1,1 raza |
| Upadek na górny róg z 1 m, beton, do ok. 5,7 kN | Tworzywo ok. 150 MPa przy wytrzymałości 210 MPa | Zapas ok. 1,4 raza |
| Upadek płasko na dolną krawędź z 1 m, beton, do ok. 14 kN | Tworzywo do ok. 370 MPa przy wytrzymałości 210 MPa, miejscami aluminium powyżej 503 MPa | Za słabo, możliwe pęknięcie i wgniecenie |
| W etui: dolny róg, 1 m, beton, 3,7–4,4 kN | Tworzywo 114–132 MPa przy wytrzymałości 210 MPa | Zapas ok. 1,6–1,85 raza |
| W etui: dolna krawędź płasko, 1 m, beton, 5,3–7,9 kN | Tworzywo 105–150 MPa przy wytrzymałości 210 MPa | Zapas ok. 1,4–2 razy |
| W etui: długi bok płasko, 1 m, beton, ok. 10 kN | Tworzywo 130–145 MPa przy wytrzymałości 210 MPa. Bez etui ok. 320 MPa | W etui zapas ok. 1,45–1,6 raza. Bez etui za słabo |

Przy upadku na długi bok ściany ramy zwijają się do środka i rozciągają tworzywo w przerwach antenowych. Zapobiegają temu dwie metalowe ścianki w poprzek ramy: dolna między baterią a płytką dolną i górna pod krawędzią płyty głównej. Metalowe występy obejmują tworzywo po obu stronach wszystkich czterech przerw. Wymiary telefonu, bateria i etui są bez zmian, a telefon waży 4 g więcej.

![Sama rama od tyłu, na czerwono: górna ścianka 1,75 mm, dolna ścianka 0,85 mm i metalowe występy przy górnych przerwach antenowych](../obrazy/rama-wzmocniona.png)

*Sama rama od tyłu, na czerwono: górna ścianka 1,75 mm, dolna ścianka 0,85 mm i metalowe występy przy górnych przerwach antenowych*

Przed dodaniem ścianek ta sama metoda dawała przy długim boku w etui 260–280 MPa, czyli za dużo. Ostrożniejsze sumowanie obciążeń daje teraz 190–210 MPa, więc prawie bez zapasu. Pewność da dopiero próba upadku. Przy końcach dolnej ścianki aluminium może się miejscowo trwale odkształcić.

Wstawki są z tworzywa PPA z 35% włókna szklanego.

Metal leży blisko wszystkich czterech przerw, więc inżynier radiowy musi dostroić górne i dolne anteny. Frezowanie ramy wymaga narzędzia do podcięć, a taśmy USB4 trzeba przy montażu przewlec przez okienka obok dolnej ścianki.

**Założenia:** siła na betonie to górne oszacowanie z energii upadku i sztywności ramy. Siłę na miękkim przyjąłem z opóźnienia około 430 g, przewidzianego w [badaniu upadku plastikowej obudowy z 0,9 m na gumę](https://link.springer.com/article/10.1007/s11340-011-9584-y). Wytrzymałość tworzywa pochodzi z [karty Zytel HTN51G35HSL](https://protolabs.com/media/y2xh4wf5/zytel-htn-51g35hsl.pdf), dla tworzywa, które wchłonęło wilgoć. Etui policzyłem jako TPU o twardości od 90A do 95A, bo bardziej miękkie 85A zgniata się prawie do końca. Nie znam wytrzymałości połączenia tworzywa z aluminium i może ona być niższa. Śruby klapki policzyłem ręcznie: przy upadku na twarde podłoże wypada na nie średnio około 30 N na sztukę, a tulejka powinna wytrzymać około 300 N.

Przed produkcją wyniki musi sprawdzić konstruktor, a potem potrzebne są próby upadku na prawdziwych egzemplarzach. Na co dzień rozsądne jest etui.

## Akcesoria

Jest pięć akcesoriów dopasowanych do telefonu: etui, podstawka do ładowania bezprzewodowego, dok do monitora z wentylatorem, rozsuwany gamepad i składana podstawka podróżna. Szóste, osobna skrzynka z kartą graficzną, jest na razie koncepcją bez plików do druku. Wszystkie pasują do telefonu w etui. Bez etui podstawka do ładowania, dok i gamepad potrzebują małych wkładek. Istnieją tylko jako modele 3D i pliki do próbnego wydruku. Etui uzupełnia szkło hartowane na ekran.

| Cecha | Etui | Podstawka | Dok do monitora |
| --- | --- | --- | --- |
| Model 3D | [Etui](../model-3d/etui/) | [Podstawka Qi2](../model-3d/podstawka/) | [Dok z wentylatorem](../model-3d/dok/) |
| Wymiary | 83,2 x 171,2 x 16,6 mm | 100 x 142 x 91 mm | 124 x 132 x 153 mm |
| Masa bez telefonu | ok. 30 g | ok. 0,5 kg | ok. 0,9 kg |
| Złącza | Dół osłonięty, otwory na dwie wtyczki USB-C, głośnik i mikrofon | USB-C na dole z tyłu | HDMI, 2x USB-C i 1x USB-A na dane, USB-C zasilanie, USB4 / eGPU, Ethernet, Jack 3,5 |
| Główne części | TPU 90A, magnesy Qi2 46–54 mm | Moduł ładowarki Qi2 15 W, klasa [NuVolta Nu222](https://en.prnasia.com/releases/global/nuvolta-qi2-mpp-module-global-debut-431358.shtml) | Płytka huba z HDMI 4K 60 Hz, na przykład z układem [Parade PS188](https://www.paradetech.com/zh-hant/%E7%94%A2%E5%93%81%E4%BB%8B%E7%B4%B9/ps188/) |
| Chłodzenie | Brak | Brak | Wentylator 80 x 80 x 25 mm z tyłu, Noctua [NF-A8 5V PWM](https://www.noctua.at/en/products/nf-a8-5v-pwm/specifications), najwyżej 17,7 dB(A) według producenta |
| Stalowy ciężarek | Brak | 80 x 78 x 8 mm | 50 x 12 x 110 mm |
| Próba w symulacji | Leży stabilnie przy nacisku 3 N na róg ekranu | Stoi przy nacisku 3 N na górę ekranu | Stoi przy nacisku 4 N na górę ekranu |

### Nazwy i kody QR

Każde akcesorium ma nazwę. Z przodu jest tylko małe logo w lewym dolnym rogu, takie jak na telewizorze MSIG PC-TV, a z tyłu albo od spodu nazwa z kodem QR. Litery z przodu mają 3 mm wysokości na akcesoriach i 4 mm na skrzynce eGPU, a na telewizorach 4 albo 5 mm. Tylna klapka telefonu ma ten sam kremowy kolor co podstawka i dok.

![Telefon i etui z małym pionowym logo i małym kodem QR z tyłu, a obok ładowarka, dok, skrzynka eGPU, gamepad i podstawka podróżna](../obrazy/nazwy-i-kody-qr.png)

*Telefon i etui z małym pionowym logo i małym kodem QR z tyłu, a obok ładowarka, dok, skrzynka eGPU, gamepad i podstawka podróżna*

![Logo na rogu telewizora MSIG PC-TV i takie samo małe logo na doku, skrzynce eGPU, ładowarce, gamepadzie i podstawce podróżnej](../obrazy/logo-w-ekosystemie.png)

*Logo na rogu telewizora MSIG PC-TV i takie samo małe logo na doku, skrzynce eGPU, ładowarce, gamepadzie i podstawce podróżnej*

- **Kod na akcesoriach** otwiera stronę projektu na GitHubie. Jest na naklejce w płytkim zagłębieniu, a na etui jako nadruk.
- **Kod na telefonie** nadal zawiera krótką instrukcję naprawy i działa bez internetu.
- **Telefon i etui** mają z tyłu małe pionowe logo przy krawędzi, w odcieniu zbliżonym do tła. Litery mają 2,6 mm wysokości, a kod QR pod nimi 12 x 12 mm. Z przodu jest sam ekran, a szkło ochronne zostaje bez napisu. Kody odczytał program ze zbliżeń modeli, a nie telefon z gotowej części.
- **Naklejki w skali 1:1** są w pliku [naklejki-qr.pdf](../akcesoria/naklejki-qr.pdf).

### Stabilność ładowarki i doku

Ładowarka trzyma telefon 12 mm nad stołem, a dok 24 mm. Oba zestawy można według obliczeń przechylić o ponad 40 stopni, zanim się przewrócą.

| Siła, przy której zestaw zaczyna się przewracać | Dok | Ładowarka |
| --- | --- | --- |
| Do przodu | 3,9 N | 3,4 N |
| Do tyłu | 5,2 N | 4,3 N |
| W bok | 4,2 N | 2,6 N |
| Na skos do tyłu | 6,0 N | 3,7 N |

Siłę liczono w górnej części ekranu, 150 mm od dołu telefonu.

### Etui

![Etui z telefonem: przód, tył z pierścieniem magnesów, małym pionowym logo i małym kodem QR, bok i osłonięty dół z otworami](../obrazy/etui.png)

*Etui z telefonem: przód, tył z pierścieniem magnesów, małym pionowym logo i małym kodem QR, bok i osłonięty dół z otworami*

Plecki mają 1 mm, jak wcześniej. Boki i górna ścianka mają 1,5 mm zamiast 2,2 mm, a rogi około 3,5 mm na dole i 2,9 mm na górze zamiast 5,5 mm. Krawędź wystaje 1,2 mm nad ekran, a ramka wokół aparatów 0,65 mm nad ich osłonę. Są też otwory na przycisk zasilania z czytnikiem palca, suwak prywatności, aparaty, lampę i górny głośnik. Głośność naciska się przez cieńszą ściankę.

Dół osłania ścianka 2,5 mm na całej długości, więc porty USB-C są schowane w głębi. Otwory są tylko na dwie wtyczki, głośnik i mikrofon. Każdy otwór na wtyczkę ma 13,2 x 7,4 mm i powinien zmieścić obudowę do 12,8 x 6,9 mm, także dwie naraz. Karty dwóch kabli podają [12,3 x 6,4 mm](https://media.startech.com/cms/pdfs/cc18in40gusb4tp_datasheet.pdf) i [12,8 x 6,9 mm](https://www.farnell.com/datasheets/4813607.pdf). Grubsze wtyczki nie wejdą.

Cieńsze rogi chronią trochę słabiej niż w grubszym etui: siła na dolny róg jest o około 20–25% większa, a zapas wynosi około 1,6–1,85 raza. Dolna krawędź jest chroniona na całej długości. Przy upadku płasko na długi bok etui wystarcza razem z mocniejszą ramą, z zapasem około 1,5 raza.

Nie ma składanej nóżki, żeby nie pogrubiać zestawu i nie oddalać cewki od ładowarki. Magnesy w etui wyrównują telefon na ładowarce. Według szacunku etui podniesie temperaturę obudowy tylko o kilka stopni przy 10 W.

### Szkło hartowane na ekran

Przód telefonu chroni wymienne szkło hartowane przyklejane na ekran, dopasowane do etui. Zestaw się nie pogrubia, bo szkło chowa się poniżej krawędzi etui, która wystaje nad nie o około 0,7 mm. W modelu telefon ze szkłem mieści się w doku i w podstawce, w etui i bez etui, więc te modele zostają bez zmian.

![Telefon w etui ze szkłem na ekranie oraz przekrój boku: szkło 0,33 mm, klej 0,25 mm, szczelina 0,7 mm i krawędź etui około 0,7 mm wyżej](../obrazy/szklo-na-ekran.png)

*Telefon w etui ze szkłem na ekranie oraz przekrój boku: szkło 0,33 mm, klej 0,25 mm, szczelina 0,7 mm i krawędź etui około 0,7 mm wyżej*

| Cecha | Szkło |
| --- | --- |
| Wymiary | 76 x 163 mm, rogi 6 mm, tolerancja +0 / −0,2 mm |
| Grubość | 0,33 mm szkła i do 0,25 mm kleju |
| Szczelina do etui | 0,7 mm z każdej strony, żeby etui nie podważało szkła |
| Zakrycie | Cały obraz i 0,8 mm czarnej ramki wokół niego |
| Przedni aparat | Bez otworu i bez nadruku, aparat patrzy przez czyste szkło |
| Głośniki i mikrofony | Są na górnej i dolnej krawędzi telefonu, więc szkło ich nie zasłania |
| Masa | ok. 13 g |

- **Dlaczego naklejane:** sztywna ramka z szybą zostawiałaby nad ekranem warstwę powietrza, która pogarsza dotyk i obraz. Potrzebowałaby też grubszego przodu i boków.
- **Grubość:** 0,33 mm mają typowe szkła, na przykład [Belkin](https://www.belkin.com/products/product-resources/screen-protection-tempered-glass/). Jeden z dostawców podaje do takiego szkła [klej 0,25 mm](https://p.globalsources.com/IMAGES/PDT/SPEC/432/K1172434432.pdf), więc przyjąłem tę wartość.
- **Co chroni:** szkło przejmuje rysy i ostre uderzenia. W [badaniu osłon ekranu](https://vbn.aau.dk/da/publications/impact-testing-of-screen-protectors-for-mobile-devices/) szklane najlepiej chroniły przy ostrych uderzeniach, a przy tępych podobnie działała folia z TPU.
- **Płaski upadek na ekran:** przy 1 m miękka krawędź etui może ugiąć się o około 0,6 mm, czyli prawie o cały zapas. To mój szacunek, bez próby.
- **Aparat:** zrób zdjęcie przed naklejeniem i po nim. Jeśli będzie wyraźnie gorsze, zamów wersję z otworem 7 mm, ze środkiem 8 mm od górnej krawędzi szkła.
- **Czujniki:** pod ekranem, obok przedniego aparatu, jest czujnik światła i zbliżenia. Zamów zwykłe, przezroczyste szkło, bez filtra prywatności, filtra światła i nadruku u góry. Po naklejeniu czujnik trzeba skalibrować.

Gotowe szkło ze sklepu raczej nie będzie pasować, bo ekran ma własny wymiar. Pliki DXF i STEP są dla dostawcy szkła. Do druku jest atrapa szkła i ramka, która ustawia szkło na telefonie z dokładnością około 0,3 mm.

### Podstawka do ładowania

![Ładowarka Qi2 z telefonem w etui, bez telefonu z widocznym wgłębieniem, w przekroju i od spodu](../obrazy/podstawka-qi2.png)

*Ładowarka Qi2 z telefonem w etui, bez telefonu z widocznym wgłębieniem, w przekroju i od spodu*

Port USB-C jest na dole z tyłu, więc przewód nie przechodzi obok telefonu. Tył oparcia jest ścięty pod tym samym kątem, pod którym leży telefon, a przewód ładowarki idzie w środku oparcia. Według obliczeń oparcie wytrzymuje 30 N na górę telefonu z zapasem ok. 1,7, a cała podstawka przechyla się już przy ok. 4 N. Magnesy przyciągają telefon do ładowarki, a telefon stoi we wgłębieniu, na dwóch niskich listwach. Przód podstawki ma tę samą wysokość co reszta. Listwy podpierają jego dolną krawędź. Telefon stoi nisko, więc na podstawce nie podłączysz do niego kabla od dołu. Telefon bez etui stawia się na małej wkładce zakładanej od góry na te listwy. Przy ładowaniu bezprzewodowym telefon grzeje się bardziej niż przy kablu, więc podstawka nadaje się do odkładania telefonu, a nie do długiej pracy pod obciążeniem.

### Dok do monitora

![Dok do monitora: widok z ukosa, tył z podpisanymi gniazdami i przekrój z drogą powietrza i podpórkami telefonu](../obrazy/dok-do-monitora.png)

*Dok do monitora: widok z ukosa, tył z podpisanymi gniazdami i przekrój z drogą powietrza i podpórkami telefonu*

**Telefon stoi we wgłębieniu.** Jego dół jest ok. 24 mm nad stołem. Przednia krawędź dna wgłębienia jest równa z wierzchem skrzynki, tylna leży 5,8 mm niżej, więc pod telefonem nic nie wystaje. Niżej zejść się nie da bez podwyższania skrzynki, bo łby wkrętów pod wtykami USB-C są już ok. 2 mm nad dnem.

**Miękkie podkładki i próbny wydruk.** We wgłębieniu są dwie wklejane podkładki z TPU o grubości 0,8 mm. Wystają 0,2 mm, więc dół etui leży tylko na nich i się nie rysuje, a wysokość telefonu się nie zmienia. Przed drukiem całego doku warto wydrukować małą próbkę, ok. 60 g PETG: wycinek z wgłębieniem, dół telefonu w etui i puste wtyki. Pokaże, czy telefon dobrze siedzi i czy wtyki trafiają w porty. Pliki i lista kontrolna są w katalogu [akcesoria/proba-doku](../akcesoria/proba-doku/).

![Wgłębienie doku z dwiema miękkimi podkładkami oraz rozłożona próbka do wydruku: dół telefonu, wycinek korpusu, puste wtyki i docisk](../obrazy/proba-doku.png)

*Wgłębienie doku z dwiema miękkimi podkładkami oraz rozłożona próbka do wydruku: dół telefonu, wycinek korpusu, puste wtyki i docisk*

![Zbliżenia gniazd w doku i w skrzynce eGPU oraz małe pionowe logo na telefonie i etui](../obrazy/gniazda-i-logo.png)

*Zbliżenia gniazd w doku i w skrzynce eGPU oraz małe pionowe logo na telefonie i etui*

Gniazda w modelu mają prawdziwe wymiary i kończą się równo ze ścianą, więc wtyczka wchodzi do końca. Z tyłu są LAN, USB-A, USB-C, HDMI, DC IN i USB4 / eGPU, a z boku USB-C i jack 3,5 mm. Wszystkie są na jednej płytce 109 x 51 mm. Nazwy gniazd są na tylnej ściance, tylko LAN nie ma podpisu, bo gniazdo jest za wysokie. Korpus i dno dzielą się w połowie wysokości gniazd, dlatego płytkę wyjmuje się razem z dnem po odkręceniu 4 śrub. Płytkę trzymają 4 wkręty i 2 kołki w dnie, które przejmują nacisk przy wkładaniu wtyczki. Projekt płytki jest opisany niżej.

**Port USB4 / eGPU** to drugi port USB-C telefonu wyprowadzony na tył doku. Ma obsłużyć każde z tych urządzeń, po jednym naraz:

- **Zwykłe USB-C:** pendrive, dysk albo hub, USB 3 do 10 Gb/s.
- **USB4:** stacja lub szybki dysk, do 40 Gb/s.
- **Monitor przez USB-C:** obraz DisplayPort, obok monitora na HDMI. Procesor [obsługuje trzy ekrany](https://www.intel.com/content/www/us/en/products/sku/240960/intel-core-ultra-5-processor-226v-8m-cache-up-to-4-50-ghz/specifications.html), licząc z ekranem telefonu.
- **eGPU:** osobna skrzynka z kartą graficzną.

Port ma dawać 5 V do 3 A z zasilania doku, przez klucz, który nie wpuszcza prądu z powrotem. Nie ładuje telefonu ani laptopa i nie zasila karty graficznej. Na płytce jest też mały sterownik USB-C, który mówi układowi odnawiającemu sygnał, co podłączono. To założenia z kart producentów, więc elektronik musi sprawdzić cały tor na próbnej płytce.

![Jedna płytka z wszystkimi gniazdami doku, podpisy na tylnej ściance i korpus nasuwany z góry na dno](../obrazy/jedna-plytka-portow.png)

*Jedna płytka z wszystkimi gniazdami doku, podpisy na tylnej ściance i korpus nasuwany z góry na dno*

**Projekt płytki portów.** Gotowy jest schemat połączeń, lista 71 części i ich rozmieszczenie na płytce w KiCad. Program sprawdził, że wszystkie 246 połączeń zgadza się na schemacie i na płytce, a części się nie stykają. To jeszcze nie jest plik do zamówienia: nie ma ścieżek, a nóżki układów są tylko nazwane. Dokończyć musi to elektronik.

![Schemat blokowy płytki portów: od telefonu i zasilacza, przez rozdzielacz, hub i zasilanie, do gniazd](../plytka-doku/schemat-blokowy.png)

*Schemat blokowy płytki portów: od telefonu i zasilacza, przez rozdzielacz, hub i zasilanie, do gniazd*

![Rozmieszczenie układów na płytce portów, widok z góry](../plytka-doku/rozmieszczenie.png)

*Rozmieszczenie układów na płytce portów, widok z góry*

| Część | Układ | Co daje |
| --- | --- | --- |
| Hub | Microchip USB7216C | porty USB do 10 Gb/s |
| Obraz | TI TUSB1064 i Parade PS186 | HDMI 4K 60 Hz |
| Ethernet | ASIX AX88179B | 1 Gb/s |
| Dźwięk | C-Media HS-100B | słuchawki i mikrofon na jacku |
| Zasilanie | TI TPS25730D, TPS56A37, TPS55289 | 5 V do 10 A dla portów, do 45 W dla telefonu |
| USB4 / eGPU | Intel JHL9040R | odnowiony sygnał drugiego portu telefonu |
| Sterownik | ST STM32G0B1 | uzgadnianie USB-C i wentylator, program trzeba napisać |

- **Zasilacz:** 100 W wystarcza na wszystko naraz. Przy 65 W telefon dostaje 45 W, gdy porty są puste, a ok. 16 W, gdy wszystkie są mocno obciążone. To szacunek.
- **Obraz na HDMI:** gdy jednocześnie działa szybkie USB, 4K 60 Hz ma uproszczony kolor 4:2:2. Pełny kolor wymaga przełączenia portów na wolniejsze USB 2.0 albo monitora podłączonego do portu USB4 / eGPU.
- **Do potwierdzenia:** dostępność układów Parade i Intel, kolejność styków gniazda LAN oraz sygnał USB4 przez całą drogę.

Dok skręca 20 śrub na klucz imbusowy: 4 x M3 x 12 łączą dno z korpusem, 4 x M4 x 35 trzymają osłonę i wentylator, 4 x M2 x 6 radiator, 4 x M2,5 x 10 docisk wtyków, a 4 x M2,5 x 5 płytkę portów. Łby M3, M4 i M2 są stożkowe i chowają się równo z powierzchnią.

![Wszystkie śruby doku: od spodu, z tyłu, z przodu, na dnie, w korpusie i w przekroju](../obrazy/srubki-doku.png)

*Wszystkie śruby doku: od spodu, z tyłu, z przodu, na dnie, w korpusie i w przekroju*

Telefon w etui wsuwa się na dwa wtyki USB-C obok siebie. Pierwszy daje porty i ładowanie, tak jak dotąd. Drugi prowadzi do portu USB4 / eGPU z tyłu doku, do którego podłącza się skrzynkę z kartą graficzną, monitor albo inne urządzenie USB-C. Telefon bez etui stoi na wkładce, dzięki której trafia na wtyki na tej samej wysokości. Z tyłu są po kolei Ethernet, USB-A, USB-C, HDMI, zasilanie USB-C (DC IN) i USB4 / eGPU. Drugi port USB-C na dane i Jack 3,5 są z prawej strony, żeby łatwo było po nie sięgnąć.

Wentylator Noctua NF-A8 5V PWM (80 mm) jest z tyłu, na wysokości od portów USB do procesora. Dmucha prosto na plecki telefonu, a potem powietrze się dzieli. Większa część idzie w górę przez radiator przy procesorze i wychodzi górą. Reszta schodzi do podstawy, chłodzi elektronikę portów i wychodzi szczelinami po bokach.

| Szacunek przy 8 W, telefon w etui | Wartość |
| --- | --- |
| Plecki przy procesorze, pełne obroty (2200 obr/min) | ok. 19 °C ponad pokój |
| Cicho, ok. 1550 obr/min | ok. 20 °C |
| Słaby styk etui z radiatorem | ok. 21 °C |
| Powietrze przez radiator | ok. 17 m³/h |
| Powietrze przez elektronikę portów | ok. 4 m³/h |

**Wentylator staje, gdy procesor jest chłodny.** Czujnik na radiatorze włącza go przy 38 °C i zatrzymuje przy 33 °C. W symulacji dla pokoju 25 °C przy lekkiej pracy nie włącza się wcale, a przy stałych 10 W rusza po kilku minutach i pracuje na mniej więcej połowie obrotów. Gdy czujnik się odłączy albo sterownik przestanie działać, wentylator kręci się na pełnych obrotach. To uproszczony model, a postój przy zerowym sygnale trzeba sprawdzić na prawdziwym wentylatorze.

![Symulacja dwóch godzin pracy: przez pierwsze 40 minut wentylator stoi, przy 10 W rusza, a po powrocie do lekkiej pracy znów staje](../plytka-doku/wentylator/wentylator-postoj.png)

*Symulacja dwóch godzin pracy: przez pierwsze 40 minut wentylator stoi, przy 10 W rusza, a po powrocie do lekkiej pracy znów staje*

- **Korpus:** nad wentylatorem jest cienki komin, a pod wentylatorem pusta komora. Tylna stopa jest wzmocniona i według obliczeń przy nacisku 30 N ma zapas 2,9. Nie było prób na wydruku.
- **Radiator:** aluminiowa płytka 80,8 x 50 x 2,5 mm z 11 żeberkami 1 x 14 mm, około 47 g, 4 wkręty M2. Między nim a etui jest miękka podkładka termiczna 71 x 48 x 0,5 mm. Bez radiatora plecki byłyby cieplejsze o około 4 °C.
- **Otwór wentylatora:** do 1 stycznia 2027 w modelu i w pliku do druku zasłaniała go błona o zerowej grubości. To był błąd modelu, zauważony przez MSIG. Teraz otwór jest wolny, a kratka ma 3 pręty zamiast 8. Zmierzony na gotowej bryle wolny przekrój to ok. 3790 mm² za kratką i 1396 mm² w najwęższym miejscu przed radiatorem, przy belce. Symulacja na tej samej bryle daje chłodzenie takie jak wcześniejsze szacunki, z różnicą do ok. 3%. Starszych plików korpusu nie drukuj.
- **Podpórki:** dwie podpórki po 3,2 mm sprawiają, że telefon odłożony krzywo nie wpada do środka. Stoją na skrzynce, trzymają się ścianek pod i nad wentylatorem, a u góry łączy je belka. Według obliczeń wytrzymują razem 30 N z zapasem ok. 3. Słabsze są na nacisk z boku w sam środek: przy 5 N zapas wynosi 1,3. Powietrze przechodzi przez okna i po obu stronach.
- **Element przy wylocie:** zwężenie ani łopatka nie pomagają. W symulacji poprzedniego doku zwężenie podnosiło temperaturę nawet o 0,4 °C, a najlepsza łopatka obniżała ją tylko o 0,3 °C.
- **Wtyki USB-C:** oba są na jednej małej płytce schowanej pod telefonem. Trzyma ją od środka drukowany docisk na czterech wkrętach M2,5 x 10, po dwa z każdej strony, a do elektroniki idą krótkie taśmy.
- **Zdejmowanie telefonu:** dwa wtyki trzymają mocniej niż jeden, więc dok trzeba przytrzymać drugą ręką.
- **Hałas:** producent podaje [17,7 dB(A)](https://www.noctua.at/en/products/nf-a8-5v-pwm/specifications) przy pełnych obrotach, bez obudowy. W doku będzie głośniej, dlatego lepiej używać niższych obrotów.
- **Bezpieczeństwo:** osłona z tyłu i kratka w tunelu chronią palce przed łopatkami.
- **Miejsce:** za dokiem trzeba zostawić kilka centymetrów, bo tam wchodzi powietrze.

Temperatury dotyczą plecków przy procesorze, a nie samego układu. Najmniej pewny jest styk etui z radiatorem, dlatego tabela ma osobny wiersz na słaby styk. To obliczenia, bez pomiarów, więc temperaturę i hałas trzeba zmierzyć na wydruku. Aluminium leży około 1 cm od anten Wi-Fi, więc zasięg w doku trzeba sprawdzić na prototypie.

### Rozsuwany gamepad

![Gamepad z telefonem ma 285 mm, a po złożeniu 159 mm, tyle co zwykły pad. Przekrój pokazuje dwie szyny i środkową prowadnicę](../obrazy/gamepad-skladanie.png)

*Gamepad z telefonem ma 285 mm, a po złożeniu 159 mm, tyle co zwykły pad. Przekrój pokazuje dwie szyny i środkową prowadnicę*

Telefon leży poziomo między dwoma uchwytami. Bez telefonu uchwyty zsuwają się do siebie i pad ma szerokość zwykłego pada. Dwie aluminiowe szyny mijają się obok siebie w środkowej prowadnicy, a po złożeniu chowają się w uchwytach. Uchwyty dociąga sprężyna. [Model 3D gamepada](../model-3d/gamepad/) pokazuje go z telefonem, a [drugi model](../model-3d/gamepad-zlozony/) po złożeniu.

| Cecha | Wartość |
| --- | --- |
| Wymiary z telefonem | 285 x 116 x 51 mm |
| Szerokość po złożeniu | 159 mm. Zwykły pad Xbox ma 153 mm, a pad PS5 160 mm |
| Masa | pad ok. 300 g, z telefonem w etui i szkłem ok. 720 g |
| Dla porównania | [Switch 2 ok. 535 g](https://www.nintendo.com/us/gaming-systems/switch-2/tech-specs/), [Steam Deck OLED ok. 640 g](https://www.phonearena.com/reviews/nintendo-switch-2-vs-steam-deck-oled_id7193), sam pad [Razer Kishi V3 Pro 268 g](https://www.techradar.com/uk/gaming/razer-kishi-v3-pro-review) |
| Przyciski | dwa drążki, krzyżak, A B X Y, dwa górne przyciski, dwa spusty i cztery małe przyciski |
| Połączenie | USB-C, gdy telefon jest w padzie, a Bluetooth, gdy pad jest odpięty |
| Telefon | w etui bez dodatków, bez etui z dwiema miękkimi wkładkami |
| Materiał | nylon PA12, dwie szyny z aluminium 13 x 5 mm |

**Granie samym padem.** Pad można odpiąć i grać przez Bluetooth, a telefon postawić na składanej podstawce. Prawy uchwyt ma w środku baterię 1000 mAh, moduł Bluetooth i wyłącznik. Miękka osłonka zakrywa wtedy oba wtyki. Bateria powinna starczyć na ponad 30 godzin. To szacunek z porównania: [Joy-Con](https://nintendo.com/ph/hardware/switch/modal/specs/joy-con.html?width=960) ma 525 mAh i działa około 20 godzin. Pad ładuje się z portu na dole uchwytu albo z telefonu.

**Kabel, gdy telefon jest w padzie.** Prawy uchwyt ma dwa wtyki USB-C. Jeden łączy pada z telefonem, a drugi przekazuje prąd z portu na dole uchwytu, więc telefon ładuje się podczas gry. Przy kablu nie trzeba parować i opóźnienie jest najmniejsze. Bez telefonu pad działa też po kablu z dokiem albo komputerem.

**Zgodność z grami.** Pad ma przedstawiać się systemowi jako zwykły pad typu Xbox. W Windows gry widzą go wtedy przez [XInput](https://learn.microsoft.com/en-ie/Windows/Win32/xinput/directinput-and-xusb-devices), a w Linuksie obsługuje go [sterownik xpad](https://docs.kernel.org/input/devices/xpad.html). Do prototypu wystarczy płytka z układem RP2040 i darmowy program [GP2040-CE](https://github.com/OpenStickCommunity/GP2040-CE). Na obudowie są tylko neutralne litery, bez znaków Microsoftu i Nintendo. Produkt na sprzedaż potrzebuje własnego identyfikatora USB.

**Bluetooth w Windows i Linuksie.** W obu systemach pad będzie widoczny jako standardowy gamepad.

- **Windows:** gry ze Steam i nowsze gry korzystające z [GameInput](https://learn.microsoft.com/en-us/gaming/gdk/docs/features/common/input/hardware/input-hardware-interfaces) powinny go obsłużyć. Część starszych gier rozumie tylko XInput, a Windows daje XInput przez Bluetooth tylko padom, które rozpoznaje jako Xbox. Otwarte projekty [podają w tym celu identyfikator Microsoftu](https://github.com/false00/gcloud-xbox-controller), ale w produkcie na sprzedaż wymaga to licencji. W takich grach trzeba użyć kabla albo uruchomić grę przez Steam.
- **Linux:** działa zwykły [sterownik gamepadów w jądrze](https://kernel.org/doc/html/latest/input/gamepad.html).
- **Próba:** najszybciej na płytce ESP32 z biblioteką [ESP32-BLE-CompositeHID](https://github.com/Mystfit/ESP32-BLE-CompositeHID). Wersja GP2040-CE z Bluetooth jest [porzucona](https://www.github.com/OpenStickCommunity/GP2040-BT), więc docelowy pad potrzebuje własnego programu.

**Dostęp do telefonu.** Aparaty, lampa, przycisk zasilania, głośność i suwak prywatności są odsłonięte. Komory w uchwytach kierują dźwięk obu głośników do przodu. Mostek biegnie przy górnej krawędzi, więc plecy przy procesorze są w większości otwarte. Ładowanie bezprzewodowe nie działa w padzie, bo prowadnica zasłania część pierścienia.

**Wytrzymałość.** Policzono zginanie siłą 30 N (ok. 3 kg) w obie strony, bez telefonu. Najmniejszy zapas to ok. 2,8, w środkowej prowadnicy, przy wymaganym 2. To szacunek dla typowego wydruku z nylonu SLS. Słaby wydruk może pęknąć już przy tej sile. Upadków i zużycia od częstego składania nie liczono.

Do potwierdzenia:

- **Elektronika:** płytki pada, wtyki i płaska taśma łącząca uchwyty nie są jeszcze zaprojektowane. Taśma musi wytrzymać wiele złożeń. Przekazywanie ładowania przez wtyk musi sprawdzić elektronik.
- **Bateria w padzie:** musi mieć układ zabezpieczający. Przez port uchwytu idzie też szybkie ładowanie telefonu do 20 V, więc elektronik musi zadbać, żeby układ ładowania pada dostawał tylko 5 V.
- **Wi-Fi:** lewy uchwyt i dłoń zakrywają anteny Wi-Fi telefonu, więc zasięg trzeba zmierzyć.
- **Aparat szerokokątny:** palce lub brzeg uchwytu mogą wejść w róg zdjęcia.
- **Wtyki:** sama sprężyna może nie wcisnąć obu wtyków do końca, wtedy trzeba docisnąć uchwyt ręką.
- **Wygoda:** kształt uchwytów najlepiej ocenić na wydruku próbnym.

Pliki do druku próbnego są w katalogu [gamepad](../gamepad/), razem z listą śrub i kolejnością składania.

### Składana podstawka podróżna

Podstawka do grania samym padem, na przykład w pociągu. Telefon stoi na niej poziomo, w etui albo bez, a porty z boku zostają wolne, więc można go wtedy ładować. Z przodu nie ma progu. Telefon leży na ukosie, który ma co najmniej 8 mm grubości i kończy się równo z telefonem. Ukos jest nachylony o 30 stopni, więc według obliczeń telefon sam się z niego nie zsunie, ale mocne szarpnięcie może go zsunąć. Oparcie obraca się na stalowym kołku przez całą szerokość. [Model 3D podstawki](../model-3d/podstawka-podrozna/) pokazuje ją z telefonem.

![Telefon na podstawce obok złożonego gamepada, trzy ustawienia podstawki i podstawka złożona na płasko](../obrazy/pad-bluetooth.png)

*Telefon na podstawce obok złożonego gamepada, trzy ustawienia podstawki i podstawka złożona na płasko*

| Cecha | Wartość |
| --- | --- |
| Złożona | 90 x 89 mm, grubość 11,3 mm, a przy przednim brzegu 15,9 mm |
| Masa | ok. 112 g |
| Ustawienia | telefon odchylony o 20, 35 albo 50 stopni od pionu |
| Części | trzy z PETG, stalowe kołki 4 x 86 mm i 3 x 50 mm, 4 gumowe nóżki |
| Najłatwiej przewrócić do przodu | siłą 1,5 N przy 20°, 2,2 N przy 35° i 3,0 N przy 50° |
| Wytrzymałość | przy sile 30 N (ok. 3 kg) ukos pod telefonem ma zapas 4,4, oparcie 5,5, a podstawa 2,2. Wymagane są co najmniej 2, a słabo sklejony wydruk może mieć mniej. To szacunek, a upadków nie liczono |

W pociągu lepsze są ustawienia 35 i 50 stopni, bo przy 20 stopniach telefon najłatwiej przewraca się do przodu. Siłę liczono na górnej krawędzi telefonu. Pliki do druku są w katalogu [podstawka-podrozna](../podstawka-podrozna/).

### Osobna skrzynka eGPU

Karta graficzna i zasilacz są w osobnej skrzynce, którą z małym dokiem łączy jeden przewód USB-C. Telefon stoi w doku na dwóch wtykach. Pierwszy daje porty i ładowanie, a drugi prowadzi tylko do portu USB4 / eGPU z tyłu doku. Karta ma więc całe złącze 40 Gb/s dla siebie, a dok zostaje mały. [Model 3D skrzynki eGPU](../model-3d/skrzynka-egpu/) pokazuje układ. To koncepcja, bez plików do druku.

![Skrzynka eGPU z gniazdami w skali 1:1: USB-C, wyjścia karty i gniazdo 230 V z wyłącznikiem, połączona jednym przewodem z dokiem telefonu albo ze stacją mini PC](../obrazy/skrzynka-egpu.png)

*Skrzynka eGPU z gniazdami w skali 1:1: USB-C, wyjścia karty i gniazdo 230 V z wyłącznikiem, połączona jednym przewodem z dokiem telefonu albo ze stacją mini PC*

Zasilacz stoi 12 mm wyżej na drukowanej listwie, a pod nim leży płytka eGPU z gniazdem USB-C. Wysokość skrzynki wyznacza karta z przewodami zasilania. Z tyłu są gniazda w skali 1:1: USB-C w płytkim zagłębieniu na obudowę wtyczki, 3 x DisplayPort i HDMI karty oraz gniazdo 230 V z wyłącznikiem zasilacza. Układ wyjść karty jest założony.

| Cecha | Wartość |
| --- | --- |
| Wymiary i masa | 130 x 293 x 178 mm z nóżkami, z kartą i zasilaczem ok. 3,6 kg |
| Miejsce na kartę | do ok. 285 x 125 x 50 mm |
| Zasilacz | gotowy zasilacz komputerowy SFX 450 W z własnym gniazdem 230 V i wyłącznikiem |
| Wejście | jedno USB-C z napisem eGPU, z tyłu, pod zasilaczem |
| Monitor | podłączany do wyjść karty z tyłu skrzynki |
| Z telefonem | przez port eGPU w doku do monitora |
| Z mini PC z kasety | przez port eGPU w stacji z projektu [MSIG PC-TV](https://github.com/MSIG10/MSIG-PC-TV), tylko z kasetą 2 (Ryzen 5 7640U), bo kaseta 1 (N100) nie ma USB4 |
| Stabilność | w symulacji stoi przy nacisku 8 N z boku na górną krawędź |

- **Układ odnawiający sygnał w doku:** przy 40 Gb/s przewód może stracić [najwyżej 7,5 dB](https://www.usb.org/sites/default/files/D2T2-2%20-%20USB4%20Cable%20and%20System.pdf) sygnału. Droga przez dok zabiera według szacunku ok. 2 do 2,5 dB, więc razem z przewodem nie zostaje zapas. Dlatego na płytce portów jest układ klasy [Intel JHL9040R](https://www.intel.com/content/www/us/en/products/sku/211299/intel-jhl9040r-thunderbolt-4-retimer/specifications.html) (6 x 6 mm, ok. 3,5 USD), ten sam co w telefonie. Przepuszcza też USB 3 do 10 Gb/s i DisplayPort.
- **Przewód:** najlepiej 0,5 m z certyfikatem 40 Gb/s. Bez wbudowanej elektroniki nie powinien być dłuższy niż ok. 0,8 m.
- **Prąd:** port USB4 / eGPU ma dawać 5 V do 3 A małym urządzeniom, ale nie ładuje telefonu i nie zasila karty.
- **Tania próba:** pomysł można sprawdzić przed budową doku. Wystarczą laptop z prototypu, płytka eGPU i półmetrowy [przedłużacz USB4](https://www.amazon.com/Cable-Matters-40Gbps-USB-C-Extension/dp/B0CP9WH1BV).
- **Odłączanie:** najpierw odłącz kartę w systemie, a dopiero potem zdejmij telefon z doku albo wyjmij przewód.
- **Niepewne:** nic jeszcze nie zmierzono. W stacji mini PC sygnał przechodzi dodatkowo przez złącze kasety i to jest tam największe ryzyko. Miejsce gniazda USB-C na gotowej płytce eGPU (ok. 220 x 65 mm) jest założone, więc przed drukiem trzeba je zmierzyć. Między kartą grubości 45 mm a ścianką zostaje ok. 10 mm na powietrze. Nie policzono też temperatury w skrzynce ani nie zaprojektowano włączania zasilacza razem z komputerem.

### Wybór karty graficznej

Przykładowa karta w modelu to Arc B580: [280 x 115 x 45 mm](https://techpowerup.com/review/intel-arc-b580/3.html), [190 W](https://www.intel.com/content/www/us/en/products/sku/241598/intel-arc-b580-graphics.html).

- **Arc B580 się mieści, ale to ryzykowny wybór.** Intel podaje, że karty Arc [nie są przeznaczone do eGPU](https://www.intel.com/content/www/us/en/support/articles/000098033/graphics.html). Użytkownicy [zgłaszają](https://community.intel.com/t5/Graphics/B580-eGPU-Functionality-and-Rebar-Support-Issues/m-p/1734045), że przez Thunderbolt nie działa w nich Resizable BAR, a bez niego Arc traci [około 20 do 35% wydajności](https://techfuelhq.com/gaming/resizable-bar-on-or-off-2026/).
- **Do Windows polecam zacząć od RTX 5060 Ti.** Gotowe pudełko z tą kartą [sprawdzono z procesorem z tej samej rodziny](https://www.notebookcheck.net/The-Aorus-RTX-5060-Ti-AI-Box-turns-compact-notebooks-into-1440p-gaming-rigs.1364139.0.html). Cyberpunk 2077 działał w QHD powyżej 60 klatek na sekundę.
- **Do Linuksa bezpieczniejszy jest Radeon, ale bez pewności.** RX 7600 XT [działał po wyłączeniu Resizable BAR](https://community.frame.work/t/terrible-framerates-with-an-egpu-try-disableing-rebar/72107), a przy nowszym RX 9060 XT [zgłaszano rozłączanie i zawieszanie](https://community.frame.work/t/framework-13-core-ultra-adt-link-ut3g-rx-9060-xt-egpu-disconnects-link-down-system-freezes-under-linux/83230). Na Fedorze 44 zdarzało się też [zawieszanie przy starcie](https://community.frame.work/t/egpu-bootloop-issues-on-fedora-44/82128?page=7).
- **Strata na złączu:** w [teście karty RTX 2080 Ti z 2021 roku](https://www.engadget.com/2257761/egpu-come-with-limitations/) strata względem komputera stacjonarnego wyniosła od 7 do 32%.
- **Płytka eGPU:** kartę łączy z USB-C gotowa płytka klasy [ADT-Link UT3G](https://www.cnx-software.com/2024/05/27/adt-link-ut3g-usb4-to-pcie-adapter-can-drive-an-nvidia-rtx4090-gpu/).
- **Monitor:** najlepiej podłączyć go do wyjścia karty. Obraz przesyłany z powrotem do telefonu dodatkowo obciąża złącze.
- **Zasilanie:** część na 230 V to gotowy, certyfikowany zasilacz. Elektronik musi zaprojektować jego włączanie razem z komputerem.
- **Obudowa skrzynki:** jest za duża dla typowej drukarki 256 mm. Docelowo powinna być z tworzywa trudnopalnego.
- **Warunek:** port telefonu musi osiągnąć pełne 40 Gb/s, a UEFI musi pozwalać na karty PCIe przez USB4. Na naszej płycie to jeszcze niepotwierdzone.

### Co trzeba jeszcze zrobić

- Sprawdź wymiary kupionej ładowarki przed drukiem, bo gniazdo w modelu jest na nią dopasowane. Projekt płytki portów do doku musi dokończyć elektronik.
- Wydrukuj podstawkę, dok i wkładki z PETG, z podporami, a etui z elastycznego TPU 90A lub 95A. Bez stalowych ciężarków podstawka i dok mogą się przewracać.
- Wydrukuj atrapę szkła i ramkę do naklejania, sprawdź pasowanie z etui, a dopiero potem zamów szkło.
- Radiator zamów jako frezowany z pliku STEP. Tańsza wersja to gotowy radiator do 68 x 50 x 15 mm przyklejony klejem termicznym do aluminiowej płytki 80,8 x 50 x 2,5 mm. Bez radiatora dok też działa, ale chłodzi słabiej, a telefon trzymają tylko dwie podpórki i boki tunelu.
- Zostaw wtykowi w doku luz około 0,5 mm na niedokładność wydruku. Telefon bez etui stawiaj tylko z wkładką.
- Sprawdź biegunowość magnesów na ładowarce, zanim wkleisz je w etui.
- Na próbnym wydruku telefonu etui będzie ciasne, bo klapka do druku jest grubsza o 0,45 mm.
- Elektronik musi sprawdzić zasilanie doku i ochronę portów, zanim podłączysz telefon.
- Kartę graficzną i płytkę eGPU najlepiej sprawdzić najpierw z laptopem z pierwszego etapu prototypu. Ma ten sam procesor i dwa porty Thunderbolt 4, więc pokaże prawdziwą wydajność w Windows i Linuksie, zanim powstanie nasza płyta.

## Prototyp na biurku

Pierwszy prototyp to laptop z tym samym procesorem, dwoma portami Thunderbolt 4 i 16 GB RAM. Potem dochodzą mały ekran dotykowy 7 cali i modem 5G z eSIM. Taki zestaw sprawdza systemy, porty i pobór mocy, zanim powstanie własna płyta.

### Plan testów

1. Zrób nośnik odzyskiwania Windows i zapisz klucz szyfrowania dysku, zanim zmienisz ustawienia startu.
2. W Windows zmierz czas pracy, pobór mocy i działanie obu portów USB-C z monitorem i zasilaczem.
3. Uruchom Linuksa z pendrive’a, a potem z zewnętrznego SSD. Sprawdź dźwięk, aparat, Wi-Fi i usypianie. Nie instaluj go jeszcze na dysku laptopa.
4. Uruchom Plasma Mobile. Fedora ma [obraz dla Intel i AMD](https://fedoraproject.org/spins/kde-mobile/download/), wersja 45 jest oznaczona jako beta.
5. Podłącz ekran 7 cali i sprawdź dotyk, skalowanie oraz obrót.
6. Podłącz modem, wgraj profil eSIM i sprawdź internet w obu systemach.
7. Ogranicz moc procesora najpierw do 8 W, a potem do około 6 W, i oceń, czy komputer jest nadal wygodny. Intel podaje minimum 8 W, a obudowa telefonu odda według mojego szacunku około 6 W.

**Warunek przejścia dalej:** Windows i Linux działają, monitor i ładowanie działają przez oba porty USB-C, a przy 6 W da się normalnie pracować. Jeśli punkt 7 wypadnie źle, trzeba zmienić procesor albo dodać chłodzenie.

**Uwaga na zasilanie:** ograniczaj moc tylko w ustawieniach systemu. Nie zmieniaj napięć ani firmware USB-C i nie otwieraj baterii laptopa.

## Ryzyka i kolejne kroki

- **Firmware:** Intel nie publikuje pakietu startowego dla tego procesora, więc UEFI musi zrobić firma taka jak AMI, Insyde lub Phoenix, z dokumentacją Intela. To największa przeszkoda dla projektu jednej osoby.
- **Bateria:** ogniwa mogą się zapalić po przebiciu lub przegrzaniu. Potrzebny jest certyfikowany pakiet dwóch dobranych ogniw z zabezpieczeniem, wyrównywaniem i czujnikami temperatury. Nad baterią leżą cewka i brzegi komory parowej, więc telefon musi ograniczać moc, gdy ogniwo się nagrzewa. W modelu jest 0,65 mm luzu na puchnięcie, a pod cewką około 0,5 mm.
- **Wytrzymałość:** zginanie i upadek ramy są tylko policzone, bez próby na prawdziwym egzemplarzu. Pęknięcia ekranu nie liczyłem.

Zanim powstanie własna płyta z baterią, projekt musi sprawdzić elektronik z doświadczeniem w bateriach litowych.

1. Wykonaj plan testów na laptopie z tym procesorem.
2. Jeśli wypadną dobrze, dokup ekran, a potem modem z eSIM.
3. Równolegle zapytaj dystrybutora Intela o zakup procesora w małej liczbie i dostęp do dokumentacji.
4. Dopiero potem zamów własną płytę i ogniwo w wymiarach z modelu.

**Gotowa alternatywa:** [NexPhone](https://www.windowscentral.com/microsoft/windows-11/nexdock-is-building-a-new-windows-phone-that-you-can-buy-in-2026-meet-the-nexphone-with-windows-11) za 549 USD uruchamia Androida, Windows 11 i aplikacje Linuksa. Ma jednak ekran 6,58 cala, baterię 5000 mAh i słabszy układ QCM6490.
