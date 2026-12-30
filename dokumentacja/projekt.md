# Telefon-PC 7 cali: projekt i komponenty

Stan na 30 grudnia 2026. To projekt wstępny, nie do produkcji. Najpierw przeczytaj [BEZPIECZENSTWO.md](../BEZPIECZENSTWO.md).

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

Model ma 121 części w skali 1:1, które się nie przenikają. Układ od góry: aparaty z ramieniem płyty głównej, płyta główna z procesorem, dwa ogniwa baterii obok siebie, a na dole płytka z dwoma portami USB-C i głośnikiem. Porty, przyciski, głośniki i mikrofony leżą w jednej linii na środku grubości telefonu. Na klapce jest napis MSIG PC-PHONE 01. Ekran pokazuje menu w stylu Fedora KDE Plasma Mobile; ikony są uproszczone.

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

![Wnętrze telefonu od tyłu: aparaty, dwa głośniki, komora parowa, cewka z magnesami Qi2 i antena NFC nad baterią](../obrazy/wnetrze-nfc-qi2.png)

*Wnętrze telefonu od tyłu: aparaty, dwa głośniki, komora parowa, cewka z magnesami Qi2 i antena NFC nad baterią*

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
- **Szczelność:** jest miejsce na uszczelki ekranu, tylnej klapki i aparatu oraz membrany głośników. Porty USB-C, przyciski i mikrofony potrzebują jeszcze uszczelnionych wersji. Klasę wodoodporności można podać dopiero po badaniu.
- **Wytrzymałość:** rama dobrze znosi zginanie, ale upadek na beton bez etui płasko na krawędź może ją uszkodzić. Liczby są w części „Wytrzymałość ramy”.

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
- Napis MSIG PC-PHONE 01 jest wgłębiony na 0,3 mm. W gotowym telefonie byłby znakowany laserem.
- Rama ma wycięcie na paznokieć, schowek na zapasowe śruby i otwór suwaka. Samego suwaka i kodu QR nie ma w plikach, bo są zbyt drobne do tego druku.

Potrzebne są też: 20 śrub (w tym 2 zapasowe do schowka) M1,2 x 2,5 z płaskim łbem o średnicy 2 mm (warto mieć kilka zapasowych), miękki sznurek silikonowy 1 mm, wiertło 1 mm, szczelinomierz i prosta linijka.

1. Oczyść otwory wiertłem 1 mm, obracając je w palcach.
2. Włóż atrapę i przykręć klapkę bez uszczelki. Sprawdź, czy wszystkie śruby trafiają w otwory, a łby się chowają.
3. Zdejmij klapkę, ułóż uszczelkę i przykręć ją ponownie, zaczynając od środka boków.
4. Przyłóż linijkę w poprzek klapki i zmierz szczelinomierzem wypuklenie na bokach, przy procesorze i na końcach.
5. Zmierz czas otwarcia i zamknięcia. Zapisz, które śruby przeszkadzają.

Wydruk nie nadaje się do prób upadku, szczelności ani temperatury. Nie wkładaj do niego prawdziwej baterii.

## Płytka drukowana

Wszystkie układy mieszczą się na dwóch płytkach: głównej w kształcie L (73 x 62,3 mm z ramieniem) i małej dolnej z portami USB-C. To projekt wstępny, wersja M, z 96 elementami i 133 grupami połączeń. Nie ma jeszcze ścieżek ani prawdziwych pól lutowniczych, więc plików nie wolno wysłać do produkcji.

### Przegląd przed wersją finalną

Płyta nie jest jeszcze gotowa do wersji finalnej. Przejrzałem ją układ po układzie i porównałem z kartami producentów. Braki, które dało się usunąć w projekcie, są usunięte w wersji K. W wersji L doszedł zapasowy układ TPM 2.0, a w wersji M podłączenie czujnika światła i zbliżenia. Resztę muszą zrobić firmy z drugiej tabeli.

| Obszar | Było w porządku | Poprawione w wersji K |
| --- | --- | --- |
| Dźwięk | Osobny wzmacniacz górnego i dolnego głośnika, dwa mikrofony, suwak odcina mikrofony. Słuchawki przez USB-C lub Bluetooth | Wzmacniacze z listy, którą Linux obsługuje na tym procesorze: [CS35L56](https://docs.kernel.org/6.18/sound/codecs/cs35l56.html) lub RT1320 |
| BIOS i przyciski | Przyciski idą do kontrolera EC, więc działają przed startem systemu | Stałe zasilanie EC, sygnały startu procesora, wymuszone wyłączenie, pola serwisowe do naprawy BIOS-u |
| USB i pendrive | Linie danych obu portów idą prosto do procesora | 5 V dla pendrive’a i klawiatury na obu portach, także gdy drugi port ładuje. Sterowanie układów USB4 i ochrona linii danych |
| Modem i anteny | Cztery anteny 5G, z których dwie odbierają też GPS, dwie anteny Wi-Fi i antena NFC | Droga do trzech dolnych anten, włączanie i reset modemu, [czujnik zbliżenia dłoni](https://www.digikey.ca/en/products/detail/semtech-corporation/SX9324ICSTRT/16212738), który zmniejsza moc nadawania |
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

![Rozmieszczenie elementów na płycie głównej z obu stron, wersja M, z układem TPM 2.0 obok pamięci UEFI](../plytka-drukowana/rozmieszczenie-plyta-glowna.png)

*Rozmieszczenie elementów na płycie głównej z obu stron, wersja M, z układem TPM 2.0 obok pamięci UEFI*

![Rozmieszczenie elementów po obu stronach płytki dolnej, wersja K, z ochroną linii USB4 i czujnikiem zbliżenia dłoni](../plytka-drukowana/rozmieszczenie-plytka-dolna.png)

*Rozmieszczenie elementów po obu stronach płytki dolnej, wersja K, z ochroną linii USB4 i czujnikiem zbliżenia dłoni*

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
- **Schemat:** wszystkie 132 grupy połączeń zgadzają się z listą elementów.
- **Przegląd funkcji:** skrypt szuka 107 potrzebnych połączeń w 24 funkcjach i w wersji M znajduje wszystkie. W wersji J, przed poprawkami, brakowało 49 z 99. Listę potrzebnych połączeń ułożyłem sam, więc nie zastępuje ona sprawdzenia przez elektronika.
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

Są trzy akcesoria dopasowane do telefonu: etui, podstawka do ładowania bezprzewodowego i dok do monitora z wentylatorem. Telefon pasuje do podstawki i doku w etui, a bez etui z małą wkładką. Wszystkie trzy istnieją na razie tylko jako modele 3D i pliki do próbnego wydruku. Etui uzupełnia szkło hartowane na ekran.

| Cecha | Etui | Podstawka | Dok do monitora |
| --- | --- | --- | --- |
| Model 3D | [Etui](../model-3d/etui/) | [Podstawka Qi2](../model-3d/podstawka/) | [Dok z wentylatorem](../model-3d/dok/) |
| Wymiary | 83,2 x 171,2 x 16,6 mm | 84 x 138 x 107 mm | 124 x 148 x 190 mm i nóżki 12 mm |
| Masa bez telefonu | ok. 30 g | ok. 0,5 kg | ok. 1 kg |
| Złącza | Dół osłonięty, otwory na dwie wtyczki USB-C, głośnik i mikrofon | USB-C na dole z tyłu | HDMI, 2x USB-C i 1x USB-A na dane, USB-C zasilanie, Ethernet, Jack 3,5 |
| Główne części | TPU 90A, magnesy Qi2 46–54 mm | Moduł ładowarki Qi2 15 W, klasa [NuVolta Nu222](https://en.prnasia.com/releases/global/nuvolta-qi2-mpp-module-global-debut-431358.shtml) | Płytka huba z HDMI 4K 60 Hz, na przykład z układem [Parade PS188](https://www.paradetech.com/zh-hant/%E7%94%A2%E5%93%81%E4%BB%8B%E7%B4%B9/ps188/) |
| Chłodzenie | Brak | Brak | Wentylator 80 x 80 x 25 mm w dolnej części, na przykład [Noctua NF-A8 5V PWM](https://www.noctua.at/en/products/nf-a8-5v-pwm/specifications), najwyżej 17,7 dB(A) według producenta |
| Stalowy ciężarek | Brak | 64 x 88 x 8 mm | 2 sztuki 16 x 73 x 33 mm |
| Próba w symulacji | Leży stabilnie przy nacisku 3 N na róg ekranu | Stoi przy nacisku 3 N na górę ekranu | Stoi przy nacisku 4 N na górę ekranu |

### Etui

![Etui z telefonem: przód, tył z pierścieniem magnesów, bok i osłonięty dół z otworami na USB-C, głośnik i mikrofon](../obrazy/etui.png)

*Etui z telefonem: przód, tył z pierścieniem magnesów, bok i osłonięty dół z otworami na USB-C, głośnik i mikrofon*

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

![Podstawka z telefonem w nowym etui: przód, port USB-C na dole z tyłu, bok i spód](../obrazy/podstawka-qi2.png)

*Podstawka z telefonem w nowym etui: przód, port USB-C na dole z tyłu, bok i spód*

Port USB-C jest na dole z tyłu, więc przewód nie przechodzi obok telefonu. Magnesy przyciągają telefon do ładowarki, a dwa haczyki podpierają jego dolną krawędź. Oba porty telefonu zostają wolne. Telefon bez etui stawia się na małej wkładce nasuwanej na haczyki. Przy ładowaniu bezprzewodowym telefon grzeje się bardziej niż przy kablu, więc podstawka nadaje się do odkładania telefonu, a nie do długiej pracy pod obciążeniem.

### Dok do monitora

![Dok z telefonem w etui: przód, złącza z tyłu, bok z szerokim tunelem powietrza i spód z osłoną wentylatora 80 mm](../obrazy/dok-do-monitora.png)

*Dok z telefonem w etui: przód, złącza z tyłu, bok z szerokim tunelem powietrza i spód z osłoną wentylatora 80 mm*

Telefon w etui wsuwa się na wtyk USB-C, a jego drugi port zostaje dostępny z przodu. Telefon bez etui stoi na wkładce, dzięki której trafia na wtyk na tej samej wysokości. Z tyłu doku są zasilanie USB-C, HDMI, USB-C, USB-A i Ethernet. Drugi port USB-C i Jack 3,5 są z prawej strony, żeby łatwo było po nie sięgnąć.

Wentylator nadal leży w dolnej części podstawy i bierze powietrze od spodu. W pierwszej wersji wylot był za wąski: przez dok przechodziła tylko około jedna czwarta powietrza, które ten wentylator przetłacza swobodnie. Prawie 90% ciśnienia traciło się w wąskim przejściu, tunelu i na wylocie, więc wentylator głównie szumiał.

![Przekrój doku przed zmianą i po zmianie. Stary wylot miał 60 x 8 mm, nowy ma 73 x 24 mm, a powietrze idzie z wentylatora prosto w górę](../obrazy/dok-przeplyw.png)

*Przekrój doku przed zmianą i po zmianie. Stary wylot miał 60 x 8 mm, nowy ma 73 x 24 mm, a powietrze idzie z wentylatora prosto w górę*

| Szacunek | Przed zmianą | Po zmianie, pełne obroty | Po zmianie, cicho |
| --- | --- | --- | --- |
| Wentylator | 60 mm, 3500 obr/min | 80 mm, 2200 obr/min | 80 mm, ok. 1550 obr/min |
| Najwęższe miejsce wylotu | 56 x 7 mm | 73 x 18 mm | 73 x 18 mm |
| Przepływ powietrza | ok. 6 m³/h | ok. 23 m³/h | ok. 16 m³/h |
| Chłodzenie plecków telefonu | punkt odniesienia | o ok. 1/3 lepsze | takie samo |
| Hałas samego wentylatora | 19,8 dB(A) | 17,7 dB(A) | ok. 10 dB(A) |

- **Opór:** przy tym samym przepływie spadł z około 18 Pa do około 1 Pa.
- **Hałas:** liczby dla pełnych obrotów podaje producent dla wentylatora bez obudowy ([60 mm](https://www.noctua.at/en/products/nf-a6x15-5v-pwm/specifications), [80 mm](https://www.noctua.at/en/products/nf-a8-5v-pwm/specifications)). Wartość dla cichej pracy wynika z [zależności hałasu od obrotów](https://www.electronics-cooling.com/2019/03/managing-cooling-fan-noise-in-product-design/). W doku będzie głośniej, a w starym najbardziej, bo dławiony wentylator może szumieć o 5 dB lub więcej mocniej.
- **Wlot:** nóżki są wyższe, a kratka leży 7 mm od łopatek. Kratka tuż przy wentylatorze [podnosi hałas](https://www.noctua.at/en/expertise/tech/na-fg1-improvements-from-offset-mounting) średnio o 1,2 dB(A).
- **Elektronika:** część powietrza przechodzi przez okno w ściance i chłodzi płytkę huba.
- **Bezpieczeństwo:** kratki od spodu i pod lejem mają przerwy do 8 mm, żeby palce i drobiazgi nie trafiły w łopatki.
- **Koszt:** podstawa jest wyższa o 10 mm, a dok cięższy o około 0,1 kg.

To obliczenia ze współczynnikami strat, bez pomiarów. Późniejsza symulacja przepływu w samym tunelu dała podobny opór i podobne chłodzenie. Hałas i temperaturę trzeba zmierzyć na wydruku. Płytka huba musi umieć regulować obroty wentylatora.

### Radiator za procesorem i podpora pośrodku

Przy górze tunelu, dokładnie za procesorem, jest teraz aluminiowy radiator. Płaską stroną dotyka plecków etui, a 11 rzadkich żeberek stoi w strumieniu powietrza. Szacunkowo procesor ma dzięki niemu o 4 do 7 °C chłodniej, a przepływ spada tylko z około 23 do 22 m³/h.

![Dok bez telefonu z radiatorem i podporą pośrodku oraz przekrój z telefonem w etui i drogą powietrza](../obrazy/dok-radiator.png)

*Dok bez telefonu z radiatorem i podporą pośrodku oraz przekrój z telefonem w etui i drogą powietrza*

| Ile stopni ponad temperaturę pokoju przy 8 W, telefon w etui | Sam tunel | Z radiatorem | Z radiatorem, słaby styk |
| --- | --- | --- | --- |
| Pełne obroty, 2200 obr/min | ok. 26 °C | ok. 19 °C | ok. 22 °C |
| Cicho, 1550 obr/min | ok. 29 °C | ok. 21 °C | ok. 23 °C |
| Bardzo cicho, 1000 obr/min | ok. 33 °C | ok. 23 °C | ok. 25 °C |

- **Zwężenie nie pomaga:** cztery wielkości zwężenia przy górze wylotu wypadły w symulacji tak samo lub gorzej. Powietrze przyspiesza, ale wentylator przetłacza go o 10 do 35% mniej, więc procesor jest cieplejszy nawet o 0,4 °C.
- **Łopatka też nie:** najlepsza z czterech łopatek kierujących powietrze na plecki dała tylko 0,3 °C.
- **Radiator:** płytka 80,8 x 50 x 2,5 mm z żeberkami 1 x 14 mm, około 47 g, 4 wkręty M2. Między nim a etui jest miękka podkładka termiczna 71 x 48 x 0,5 mm.
- **Podpora:** żebro o grubości 2 mm pośrodku tunelu, 0,4 mm za pleckami telefonu. Kończy się pod procesorem, a wyżej tunel zamyka radiator.
- **Telefon odłożony krzywo:** wcześniej mógł wpaść do tunelu po przesunięciu o 3 do 5 mm w bok. Teraz według obliczeń opiera się pewnie nawet po przesunięciu o 12 mm, w etui i bez etui.
- **Nacisk na ekran:** podłączony telefon leży na obu bokach tunelu i wytrzymuje w obliczeniach nacisk 10 N w różnych miejscach. Cały dok stoi w symulacji przy nacisku 4 N na górę ekranu.

Temperatury dotyczą plecków przy procesorze, a nie samego układu. Najmniej pewny jest styk etui z radiatorem, dlatego tabela ma osobną kolumnę na słaby styk. Aluminium leży około 1 cm od anten Wi-Fi, więc zasięg w doku trzeba sprawdzić na prototypie.

### Wtyczka USB-C schowana w obudowie

Belka pod telefonem nie sięgała do podstawy, więc w szczelinie było widać obudowę wtyczki. Teraz belka dochodzi do samej podstawy i zakrywa wtyczkę z przodu i z boków.

![Przód doku przed zmianą i po zmianie oraz przekrój przez wtyczkę schowaną w belce](../obrazy/dok-wtyczka.png)

*Przód doku przed zmianą i po zmianie oraz przekrój przez wtyczkę schowaną w belce*

- **Mocowanie:** wtyczkę trzyma od środka mały drukowany docisk na dwóch wkrętach M3 x 12. Przejmuje on nacisk przy wkładaniu telefonu.
- **Wymiana:** po odkręceniu dna z wentylatorem i docisku wtyczka wychodzi w dół.
- **Wyjmowanie telefonu:** na przewodzie pod dociskiem trzeba zacisnąć opaskę, żeby telefon nie wyciągał wtyczki.
- **Przewód:** idzie teraz przed wentylatorem, a nie nad jego łopatkami.
- **Dopasowanie:** model nie pokazuje kolizji z telefonem w etui ani bez etui.
- **Drugi port:** wycięcie z przodu zostało. Zmieści się w nim krótka albo kątowa wtyczka, bo na jej obudowę jest około 18 mm.

### Co trzeba jeszcze zrobić

- Sprawdź wymiary kupionej ładowarki i płytki huba przed drukiem, bo gniazda w modelach są na nie dopasowane.
- Wydrukuj podstawkę, dok i wkładki z PETG, z podporami, a etui z elastycznego TPU 90A lub 95A. Bez stalowych ciężarków podstawka i dok mogą się przewracać.
- Wydrukuj atrapę szkła i ramkę do naklejania, sprawdź pasowanie z etui, a dopiero potem zamów szkło.
- Radiator zamów jako frezowany z pliku STEP. Tańsza wersja to gotowy radiator do 68 x 50 x 15 mm przyklejony klejem termicznym do aluminiowej płytki 80,8 x 50 x 2,5 mm. Bez radiatora dok też działa, ale chłodzi słabiej, a telefon trzyma tylko podpora pośrodku i boki tunelu.
- Zostaw wtykowi w doku luz około 0,5 mm na niedokładność wydruku. Telefon bez etui stawiaj tylko z wkładką.
- Sprawdź biegunowość magnesów na ładowarce, zanim wkleisz je w etui.
- Na próbnym wydruku telefonu etui będzie ciasne, bo klapka do druku jest grubsza o 0,45 mm.
- Elektronik musi sprawdzić zasilanie doku i ochronę portów, zanim podłączysz telefon.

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
