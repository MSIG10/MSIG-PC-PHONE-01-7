# MSIG PC-PHONE 01 7"

![Cały zestaw: telefon w etui na podstawce Qi2, rozsunięte etui, telefon i szkło hartowane oraz telefon w doku do monitora](obrazy/zestaw.jpg)

*Wizualizacja z modeli 3D z tego repozytorium. Obraz na ekranie jest przykładowy, a urządzenie jeszcze nie powstało.*

Telefon, który jest komputerem PC.

[English summary](README.en.md)

Projekt telefonu z ekranem 7 cali o proporcjach 19,5:9, zwykłym procesorem x86-64 i dwoma portami USB-C. Ma działać na nim zwykły Windows 11 i zwykły Linux, instalowane z pendrive'a.

## Tył telefonu

![Tył telefonu bez etui: dwa aparaty pod wspólną osłoną, lampa, 18 śrub kremowej klapki, małe pionowe logo MSIG PC-PHØNE 01 i mały kod QR przy krawędzi, obok zbliżenie aparatów, śrub i przycisków](obrazy/tyl-telefonu.jpg)

*Wizualizacja z modelu 3D. Klapkę trzyma 18 śrub, żeby dało się wymienić baterię i dysk, a kod QR zawiera krótką instrukcję otwierania i działa bez internetu. Logo ma odcień zbliżony do tła.*

## Telefon jako komputer przy biurku

![U góry telefon podłączony kablem USB-C prosto do monitora, na dole telefon w doku połączonym z monitorem przez HDMI. Na obu monitorach jest pulpit Fedora Linux 45 z KDE Plasma](obrazy/monitor.jpg)

*Wizualizacja zamierzonego działania, jeszcze niesprawdzonego na prawdziwym urządzeniu. Pulpit jest narysowany na potrzeby tego obrazu i nie jest zrzutem ekranu.*

- **Prosto przez USB-C:** monitor musi mieć wejście obrazu USB-C. Drugi port telefonu zostaje wolny.
- **Przez dok:** obraz idzie kablem HDMI, a dok jest zasilany osobnym kablem USB-C.

## Jedna Fedora 45, trzy tryby

![Telefon z Plasma Mobile, monitor z Plasma Desktop i telewizor z Plasma Bigscreen](obrazy/trzy-tryby.jpg)

*Wizualizacja zamierzonego działania. Ekrany są narysowane, a na tym telefonie nikt tego jeszcze nie sprawdził.*

Fedora 45 dla zwykłych komputerów PC ma w pakietach trzy wersje KDE Plasma. Można więc dobrać wygląd systemu do ekranu:

| Ekran | Tryb | Jak go zainstalować |
| --- | --- | --- |
| Telefon | [Plasma Mobile](https://fedoraproject.org/spins/kde-mobile/download/), duże ikony i obsługa dotykiem | gotowy obraz w wersji beta albo [pakiet](https://packages.fedoraproject.org/pkgs/plasma-mobile/plasma-mobile/) |
| Monitor | [Plasma Desktop](https://fedoraproject.org/kde/download/), okna, klawiatura i mysz | gotowy obraz |
| Telewizor | Plasma Bigscreen, duże kafelki i obsługa pilotem lub padem | [pakiet](https://packages.fedoraproject.org/pkgs/plasma-bigscreen/plasma-bigscreen/) doinstalowany do Fedory, [bez osobnego obrazu](https://plasma-bigscreen.org/get/) |

- **Telefon nie przełącza trybu sam.** Między Mobile i Desktop trzeba się [wylogować i zalogować ponownie](https://discuss.kde.org/t/convergence-like-features-in-plasma-mobile-desktop/44526). Z Desktop do Bigscreen i z powrotem przełącza [osobna ikona w menu](https://github.com/KDE/plasma-bigscreen/blob/Plasma/6.8/bin/plasma-bigscreen-swap-session.desktop.cmake).
- **Telefon bez dolnej belki.** W ustawieniach Plasma Mobile [można wyłączyć belkę z przyciskami](https://github.com/KDE/plasma-mobile/blob/Plasma/6.8/kcms/navigation/ui/main.qml) i używać samych gestów.
- **Jeden tryb naraz.** Nie znaleźliśmy potwierdzenia, że Plasma Mobile na telefonie i Plasma Desktop na monitorze mogą działać jednocześnie.

## Gamepad

![Trzy widoki: telefon w rozsuniętym gamepadzie, złożony gamepad bez telefonu i telefon w gamepadzie od tyłu z dwiema aluminiowymi szynami](obrazy/gamepad.jpg)

*Obraz z modelu 3D. Biblioteka gier na ekranie jest narysowana na potrzeby obrazu.*

- **Z telefonem:** pad obejmuje telefon w etui z obu stron i łączy się przez USB-C. Drugi wtyk ma przekazywać ładowanie.
- **Bez telefonu:** uchwyty zsuwają się do szerokości 159 mm, czyli zwykłego pada. Pad ma wtedy działać przez Bluetooth, z własną baterią 1000 mAh.
- **Masa:** ok. 300 g, a z telefonem w etui i szkłem ok. 720 g.

Układ drążków i przycisków jest podobny do pada Xbox. Pliki próbne i opis składania są w katalogu [gamepad](gamepad/).

**Elektroniki pada jeszcze nie ma:** płytki, wtyki, ładowanie baterii i program trzeba dopiero zaprojektować. Wytrzymałość jest oszacowana, a wydruków nikt jeszcze nie sprawdził. Część starszych gier w Windows może wymagać kabla albo Steam zamiast samego Bluetooth.

## Podstawka podróżna

![U góry telefon w etui stoi poziomo na podstawce obok złożonego gamepada, na dole podstawka złożona na płasko z przodu i od spodu z kodem QR](obrazy/podstawka-podrozna.jpg)

*Obraz z modelu 3D. Biblioteka gier na ekranie jest narysowana na potrzeby obrazu.*

Mała składana podstawka do grania odpiętym padem, na przykład w pociągu. Telefon stoi na niej poziomo, w etui albo bez, a porty z boku zostają wolne.

- **Po złożeniu:** 90 x 89 mm, grubość 11,3 mm, a przy przednim brzegu 15,9 mm. Waży ok. 112 g.
- **Ustawienia:** 20, 35 albo 50 stopni od pionu. W pociągu lepsze są 35 i 50, bo przy 20 telefon najłatwiej przewrócić do przodu.
- **Budowa:** trzy części z PETG i dwa stalowe kołki. Telefon leży na ukosie, bez progu z przodu, więc mocne szarpnięcie może go zsunąć.

Pliki do druku i opis są w katalogu [podstawka-podrozna](podstawka-podrozna/). Wytrzymałość jest oszacowana, a wydruku nikt jeszcze nie sprawdził.

## Ładowarka i dok

Obie podstawki widać na pierwszym obrazie. Telefon stoi w nich nisko, żeby trudniej go było przewrócić.

![Ładowarka Qi2 z telefonem i bez niego, w przekroju i od spodu](obrazy/podstawka-qi2.png)

![Dok z telefonem, od tyłu i w przekroju z drogą powietrza](obrazy/dok-do-monitora.png)

> **Masz starszy plik korpusu doku?** Do 1 stycznia 2027, ok. 2:00 UTC, `korpus-doku.stl` miał błąd: cienka błona zasłaniała otwór wentylatora. Pobierz nowy korpus razem z nowym dnem, bo pasują tylko do siebie.

- **Ładowarka Qi2:** przód ma jedną wysokość, a telefon stoi we wgłębieniu, 12 mm nad stołem. Tył oparcia jest równoległy do telefonu, a przewód idzie w środku. Na tej wysokości nie podłączysz kabla od dołu.
- **Dok do monitora:** telefon stoi we wgłębieniu, ok. 24 mm nad stołem, i nic pod nim nie wystaje. Ma HDMI, dwa USB-C i jedno USB-A na dane, Ethernet, jack 3,5 mm, wejście zasilania USB-C i port USB4 / eGPU.
- **Port USB4 / eGPU:** to drugi port telefonu wyprowadzony na tył doku. Ma obsłużyć zwykłe USB-C, urządzenie USB4, monitor przez USB-C albo skrzynkę eGPU, po jednym naraz. Daje 5 V małym urządzeniom, ale nie ładuje telefonu ani laptopa. To założenia, których nikt jeszcze nie sprawdził.
- **Chłodzenie w doku:** wentylator Noctua NF-A8 5V PWM (80 mm) z tyłu chłodzi okolicę procesora przez radiator, a część powietrza kieruje na elektronikę portów.
- **Podpórki w doku:** dwie podpórki nie dają telefonowi wpaść do środka. Mają okna, więc powietrze przechodzi dalej.
- **Składanie doku:** 20 śrub na klucz imbusowy, pokazanych na [osobnym rysunku](obrazy/srubki-doku.png). Po odkręceniu 4 z nich dno wychodzi razem z całą elektroniką.

Według obliczeń ładowarkę i dok można przechylić o ponad 40 stopni, zanim się przewrócą. Szczegóły są w [pełnym opisie](dokumentacja/projekt.md#akcesoria).

![Zbliżenia gniazd w doku i w skrzynce eGPU oraz małe pionowe logo na telefonie i etui](obrazy/gniazda-i-logo.png)

Gniazda w modelach mają prawdziwe wymiary i kończą się równo ze ścianą. W doku wszystkie są na jednej płytce, a ich nazwy na tylnej ściance.

### Płytka portów doku

![Schemat blokowy płytki portów: od telefonu i zasilacza, przez rozdzielacz, hub i zasilanie, do gniazd](plytka-doku/schemat-blokowy.png)

Jest już wstępny projekt płytki: schemat, lista 71 części i ich rozmieszczenie w KiCad, w katalogu [plytka-doku](plytka-doku/). **Nie zamawiaj jej.** Nie ma ścieżek, a nóżki układów są tylko nazwane, więc musi ją dokończyć elektronik.

- **Wentylator ma stać, gdy procesor jest chłodny.** Program i symulacja są gotowe, ale nikt nie sprawdził ich jeszcze na prawdziwym wentylatorze.
- **Obraz:** HDMI ma dawać 4K 60 Hz. Gdy jednocześnie działa szybkie USB, kolor jest uproszczony (4:2:2).
- **Zasilacz:** według szacunku 100 W wystarcza na porty i ładowanie telefonu do 45 W.

### Najpierw mała próbka

![Wgłębienie doku z dwiema miękkimi podkładkami oraz rozłożona próbka do wydruku: dół telefonu, wycinek korpusu, puste wtyki i docisk](obrazy/proba-doku.png)

Przed drukiem całego doku wydrukuj [małą próbkę](akcesoria/proba-doku/), ok. 60 g PETG. Pokaże, czy telefon dobrze siedzi i czy wtyki trafiają w porty. We wgłębieniu są też miękkie podkładki z TPU, żeby etui się nie rysowało.

## Skrzynka eGPU (koncepcja)

![U góry skrzynka eGPU obok doku z telefonem, na dole obie od tyłu, połączone jednym przewodem USB-C](obrazy/skrzynka-egpu.jpg)

*Obraz z modelu 3D. To koncepcja, bez plików do druku.*

Karta graficzna i gotowy zasilacz są w osobnej skrzynce, a dok zostaje mały. Łączy je jeden przewód USB-C 40 Gb/s, najlepiej półmetrowy. Skrzynka ma 130 x 293 x 178 mm i waży ok. 3,6 kg z kartą.

- **Karta:** zmieści się karta do ok. 285 x 125 x 50 mm. Monitor podłącza się do wyjść karty. W [teście jednej karty z 2021 roku](https://www.engadget.com/2257761/egpu-come-with-limitations/) strata względem komputera stacjonarnego wyniosła od 7 do 32%.
- **Z innym komputerem:** ta sama skrzynka ma pasować do mini PC z projektu [MSIG PC-TV](https://github.com/MSIG10/MSIG-PC-TV), ale tylko z kasetą 2, która ma USB4.
- **Uwaga na Intel Arc:** Intel podaje, że te karty [nie są przeznaczone do eGPU](https://www.intel.com/content/www/us/en/support/articles/000098033/graphics.html).
- **Niepotwierdzone:** pełna szybkość 40 Gb/s na płycie telefonu, obsługa kart w UEFI, temperatura w skrzynce i dokładne miejsce gniazda na gotowej płytce eGPU.
- **Zasilanie 230 V:** tylko gotowy, certyfikowany zasilacz. Resztę musi zaprojektować elektronik.

## Nazwy i kody QR

![Telefon i etui z małym pionowym logo i małym kodem QR z tyłu, a obok ładowarka, dok, skrzynka eGPU, gamepad i podstawka podróżna](obrazy/nazwy-i-kody-qr.png)

Każde akcesorium ma z przodu samą nazwę, a z tyłu albo od spodu nazwę z kodem QR, który prowadzi do tego repozytorium. Na telefonie i etui jest tylko z tyłu małe pionowe logo z literami 2,6 mm i kod QR 12 x 12 mm. Te małe kody odczytał na razie program z obrazów modelu, a nie telefon z gotowej części. Arkusz naklejek w skali 1:1 to [naklejki-qr.pdf](akcesoria/naklejki-qr.pdf).

## Aktualizacje jak w zwykłym komputerze

**To Ty decydujesz, jak długo używasz telefonu, a nie jego producent.** System aktualizujesz tak jak na zwykłym PC: z Fedory 45 przechodzisz na 46, 47 i kolejne, a w Windows 11 na następne wersje. Możesz też w każdej chwili zainstalować inny system z pendrive'a.

W wielu telefonach z Androidem o końcu nowych wersji decyduje producent. Dziś obiecuje on [od około 2 do 7 lat](https://heise.de/-11163863), zależnie od modelu. Tutaj takiej daty nie ma: gdy jeden system przestanie wspierać ten procesor, możesz przejść na inny.

W skrócie, o czym pamiętać:

- Na nową wersję trzeba przejść samemu. Jedno wydanie Fedory ma [około 13 miesięcy](https://endoflife.date/fedora) wsparcia.
- Przyszły Windows może mieć wyższe wymagania. Następcy Windows 11 Microsoft jeszcze nie zapowiedział.
- UEFI i część sterowników zależą od osobnych dostawców.

## Systemy do wyboru

Telefon ma zwykły procesor x86-64, Intel Core Ultra 5 226V z rodziny Lunar Lake. Linux ma stabilną obsługę jego grafiki [od jądra 6.12](https://phoronix.com/news/Linux-6.12-Released). **Żadnego systemu nie sprawdzono jeszcze na tym telefonie, bo nie ma prototypu.** Stan na 30 grudnia 2026.

### Główne

| System | Wersja x86-64 | Ten procesor |
| --- | --- | --- |
| Windows 11 | tak | [lista Microsoftu](https://learn.microsoft.com/en-us/windows-hardware/design/minimum/supported/windows-11-25h2-supported-intel-processors) obejmuje Core Ultra Series 2, a laptopy z 226V mają fabryczny Windows 11 |
| [Fedora KDE Plasma Desktop](https://fedoraproject.org/kde/download/) | tak | jądro nowsze niż 6.12 |
| Ubuntu | tak | laptop Dell z 226V ma [certyfikat Ubuntu 24.04 LTS](https://ubuntu.com/certified/202410-35905) |
| [Debian 13](https://www.gamingonlinux.com/2025/08/debian-13-trixie-released-with-linux-kernel-6-12/) | tak | jądro 6.12 |
| [openSUSE Leap 16](https://itsfoss.com/news/opensuse-leap-16-release/) | tak | jądro 6.12 |
| [Arch Linux](https://www.archlinux.org/download/) | tak | zawsze nowe jądro |
| [Bazzite](https://docs.bazzite.gg/General/FAQ/), do gier | tak | obsługuje grafikę Intel Arc, ale w handheldach z nią brakuje jeszcze części funkcji |

### Eksperymentalne

| System | Wersja x86-64 | Co wiadomo |
| --- | --- | --- |
| [Fedora KDE Plasma Mobile](https://fedoraproject.org/spins/kde-mobile/download/) | tak | interfejs dotykowy na tej samej Fedorze |
| [Nura](https://computingforgeeks.com/install-nura-postmarketos/), dawniej postmarketOS | tak, wspólny obraz dla PC | Plasma Mobile lub Phosh; wymaga wyłączenia Secure Boot |
| SteamOS, do gier | tak | wersja beta [działała na MSI Claw 8](https://www.club386.com/look-out-steam-deck-steamos-now-runs-on-intel-handhelds/) z procesorem z tej samej rodziny |
| [Bliss OS](https://sourceforge.net/projects/blissos-x86/), Android na PC | tak | działa bez maszyny wirtualnej; obsługa tego procesora niepotwierdzona |
| LineageOS | oficjalnie tylko do [maszyny wirtualnej](https://wiki.lineageos.org/libvirt-qemu) | na samym telefonie wymagałby osobnego przystosowania |
| Ubuntu Touch | [tylko stara wersja 16.04](https://devices.ubuntu-touch.io/device/x86/) | nie ma aktualnego wydania dla PC, więc wymagałby przystosowania |

W każdym systemie trzeba będzie osobno sprawdzić dotyk, aparaty, modem, dźwięk i usypianie. Przykład: użytkownicy zgłaszają [zawieszanie się obrazu po uśpieniu](https://discussion.fedoraproject.org/t/lunar-lake-arc-130v-140v-graphic-freezing-on-resume-from-suspend/199710) na laptopach z tą rodziną procesorów.

## Gry

To są założenia projektu, niesprawdzone na prototypie.

- **Gry na PC bez emulacji procesora.** Telefon ma zwykły procesor x86-64, więc gry dla Windows mają działać w Windows 11 tak jak na innych komputerach z tym układem.
- **Steam** działa w Windows i w Linuksie. W Linuksie wiele gier dla Windows uruchamia [Proton](https://partner.steamgames.com/doc/steamhardware/proton?language=english), ale nie wszystkie. Nie działają na przykład gry z zabezpieczeniem przed oszustwami w jądrze systemu.
- **Epic Games Launcher** działa w Windows. Dla Linuksa jest oficjalna wersja Preview, [także dla Fedory 43 i nowszych](https://www.gamingonlinux.com/2026/11/epic-games-launcher-preview-now-supported-across-fedora-ubuntu-and-debian/). Wiele gier potrzebuje tam warstwy zgodności.
- **Bez obietnic wydajności.** Zintegrowana grafika i małe chłodzenie ograniczą wymagające gry. Liczbę klatek pokażą dopiero testy prototypu.

> **To projekt wstępny. Nic nie zostało jeszcze zbudowane ani przetestowane.** Płytki nie mają ścieżek ani prawdziwych pól lutowniczych, więc nie wysyłaj ich do produkcji. Bateria litowa może się zapalić, dlatego pakiet, ładowanie i zabezpieczenia musi najpierw sprawdzić elektronik z doświadczeniem w bateriach litowych. Modele 3D i pliki STEP, STL i DXF też musi przed użyciem sprawdzić osoba z doświadczeniem w konstrukcji. Przeczytaj [BEZPIECZENSTWO.md](BEZPIECZENSTWO.md).

![Wnętrze telefonu od tyłu: płyta główna, dwa ogniwa i płytka z portami](obrazy/wnetrze-dwie-tasmy.png)

## Najważniejsze założenia

| Cecha | Projekt |
| --- | --- |
| Procesor | Intel Core Ultra 5 226V, 16 GB RAM w obudowie ([pełna specyfikacja](dokumentacja/procesor.md)) |
| Dysk | wymienny SSD NVMe M.2 2230 |
| Ekran | OLED 7 cali, proporcje 19,5:9, ok. 1280 x 2772 |
| Porty | 2x USB-C (USB4), bez Jacka i tacki SIM |
| Łączność | 5G z eSIM, Wi-Fi 7, Bluetooth, NFC |
| Mocowanie portów | stalowy mostek na metalowej ramie i uszczelki ([szczegóły](#porty-usb-c)) |
| Nawigacja | GPS, Galileo, GLONASS i BeiDou, odbiornik w modemie 5G ([szczegóły](#gps-i-nawigacja)) |
| Czujniki z przodu | światło i zbliżenie, pod ekranem |
| Bateria | 2 ogniwa po ok. 4800 mAh szeregowo, ok. 37,5 Wh |
| Ładowanie | do ok. 60 W przez USB-C, do 15 W bezprzewodowo (Qi2) |
| Obudowa | aluminium 7075, klapka na 18 śrubach, 80 x 167 x 12,5 mm |

Pojemność, moc ładowania, temperatury i wytrzymałość to obliczenia i szacunki, a nie pomiary.

### Porty USB-C

![Dół telefonu od tyłu bez mostka i z mostkiem oraz przekrój przez port USB-C z silikonową uszczelką](obrazy/porty-usb-c.png)

Częste wkładanie do doku nie powinno wciskać portów ani łamać płytki, dlatego oba gniazda opierają się o metalową ramę.

- **Mocowanie:** stalowy mostek na trzech śrubach M1,4 i słupku M1,6 przenosi nacisk wtyczki na ramę. Śruby przechodzą przez małe otwory w płytce z portami, a jej narożniki przy gniazdach są zaokrąglone. Według szacunku przy nacisku 100 N (ok. 10 kg) gniazdo cofa się o ok. 0,01 mm.
- **Uszczelnienie:** wokół każdego gniazda jest silikonowy pierścień w zagłębieniu ramy.
- **IP68 to cel, a nie potwierdzona klasa.** Przyciski, suwak, mikrofony i klapka też muszą być szczelne, a o klasie zdecyduje badanie prototypu.
- **Naprawa:** zużyte porty wymienia się razem z małą płytką dolną, bez odklejania.

Gniazdo [Same Sky UJ40-C-MSMT-TR-68](https://www.sameskydevices.com/product/interconnect/connectors/usb-connectors/uj40-c-msmt-tr-68) to na razie kandydat. Jego wymiary trzeba przenieść z rysunku producenta.

### GPS i nawigacja

![Góra telefonu od tyłu z dwiema górnymi antenami oraz płyta od strony ekranu z modemem 5G i GPS](obrazy/gps-w-telefonie.png)

Odbiornik jest w modemie 5G klasy Quectel RM520N-GL, więc nie potrzeba osobnego układu. Na tym telefonie nikt tego jeszcze nie sprawdził.

- **Systemy satelitarne:** [GPS, Galileo, GLONASS, BeiDou i QZSS](https://mm.digikey.com/Volume0/opasdata/d220001/medias/docus/7133/Quectel_RM520N_Series_5G_Specification_V1.3.pdf). Producent podaje tę funkcję jako opcję, więc trzeba zamówić wersję z odbiornikiem.
- **Anteny:** GPS odbiera górny odcinek ramy, bo dłoń zasłania go rzadziej niż dół. Pierwsza wersja liczy na samo pasmo L1. Modem [ma też wejście dla pasma L5](https://e2e.ti.com/cfs-file/__key/communityserver-discussions-components-files/138/rm520_5F00_modem_5F00_datasheet.pdf), ale antena w rogu jest na nie dziś za mała.
- **Linux:** pozycję z modemu może podawać [ModemManager](https://freedesktop.org/software/ModemManager/api/latest/gdbus-org.freedesktop.ModemManager1.Modem.Location.html). Trzeba to sprawdzić, bo przy połączeniu PCIe ten modem [nie wysyła ciągłych danych GPS](https://forums.quectel.com/t/rm520-gl-no-nmea-output/44083).
- **Windows:** mapy dostaną pozycję tylko wtedy, gdy dostawca modemu da [sterownik GNSS](https://learn.microsoft.com/en-my/Windows-hardware/drivers/gnss/gnss-driver-architecture).

## Co jest w repozytorium

| Katalog | Zawartość |
| --- | --- |
| [dokumentacja](dokumentacja/projekt.md) | pełny opis projektu, źródła danych, ryzyka i plan testów |
| [specyfikacja procesora](dokumentacja/procesor.md) | dane Intela i osobno założenia projektu |
| [model-3d](model-3d/) | modele telefonu, etui, podstawki, doku, gamepada, podstawki podróżnej i koncepcja skrzynki eGPU: pliki STEP, źródła i generatory |
| [plytka-drukowana](plytka-drukowana/) | rozmieszczenie i schematy blokowe w KiCad 7, lista 99 elementów |
| [plytka-doku](plytka-doku/) | wstępny projekt płytki portów doku w KiCad 7, program i symulacja wentylatora |
| [druk-probny](druk-probny/) | pliki STL do sprawdzenia kształtu telefonu |
| [akcesoria](akcesoria/) | pliki STL etui, podstawki Qi2 i doku, szkło hartowane na ekran (DXF i STEP), radiator w STEP, naklejki z kodami QR, mała próbka doku |
| [gamepad](gamepad/) | pliki STL rozsuwanego gamepada, dwie szyny w DXF i STEP, opis złożenia; bez elektroniki |
| [podstawka-podrozna](podstawka-podrozna/) | pliki STL składanej podstawki, lista kołków i nóżek, obliczenia |
| [obliczenia-ramy](obliczenia-ramy/) | obliczenia wytrzymałości ramy i ich wyniki |
| [obliczenia-portow](obliczenia-portow/) | obliczenia mocowania portów USB-C i ich wyniki |

## Czego brakuje

- Dokumentacji i dostępu do zakupu procesora w małej liczbie.
- Programu UEFI i programu kontrolera EC. Publiczny pakiet startowy Intela nie obejmuje tego procesora.
- Szczegółowego schematu, ścieżek i symulacji USB4.
- Projektu pakietu baterii sprawdzonego przez specjalistę.
- Strojenia anten i badań radiowych.
- Prób na prawdziwym egzemplarzu.

Jeśli znasz się na którejś z tych rzeczy, otwórz zgłoszenie (Issue). Najbardziej przydadzą się osoby od baterii litowych, szybkich sygnałów i firmware.

## Jak odtworzyć pliki

Generatory modeli wymagają Pythona 3 i biblioteki segno do kodów QR (`pip install segno`). Uruchom je w tej kolejności:

```
python3 model-3d/generator/telefon.py
python3 model-3d/generator/etui.py
python3 model-3d/generator/podstawka_i_dok.py
python3 model-3d/generator/gamepad.py
python3 model-3d/generator/skrzynka_egpu.py
python3 model-3d/generator/podstawka_podrozna.py
python3 model-3d/generator/ramka_i_szklo_probne.py
python3 plytka-drukowana/zrodlo/przeglad.py
```

Skrypty rysujące płytki wymagają KiCad 7, a obliczenia bibliotek wymienionych na początku każdego pliku. Obliczenia pochodzą z roboczego środowiska i mogą wymagać ustawienia ścieżek.

Pliki `.part.txt` i `.asm.txt` to tekstowy zapis modelu z narzędzia 3D Builds w Claude. Nie otworzy ich zwykły program CAD. Dlatego obok są pliki STEP z całymi złożeniami: `telefon.step`, `etui.step`, `podstawka.step`, `dok.step`, `gamepad.step`, `gamepad-zlozony.step`, `podstawka-podrozna.step` i `skrzynka-egpu.step`. Można je otworzyć i zmieniać na przykład w FreeCAD, ale bez historii operacji. Po zmianie generatorów pliki STEP trzeba wyeksportować od nowa.

## Podobne projekty

[MSIG PC-TV](https://github.com/MSIG10/MSIG-PC-TV), telewizor z wymiennym komputerem, i [MSIG nanoPC](https://github.com/MSIG10/MSIG-nanoPC), mały komputer w wymiarach Dell Wyse 3040, z wentylatorem albo bez.

## Licencje

Otwarty dla ludzi, symboliczna opłata dla korporacji. Prywatnie i do 10 urządzeń rocznie za darmo, a większa produkcja i sprzedaż wymagają umowy i opłaty 1% od sprzedaży: msig@tutamail.com. Sprzęt, dokumentacja i obrazy: [Licencja MSIG 1.0](LICENSE). Obliczenia i skrypty pomocnicze: MIT. Dokładny podział jest w [LICENCJE.md](LICENCJE.md).

Projekt powstał z pomocą Claude (Anthropic). Nazwy producentów i układów należą do ich właścicieli i służą tylko do opisu. Projekt nie jest z nimi powiązany.
