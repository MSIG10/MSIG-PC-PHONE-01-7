# MSIG PC-PHONE 01 7"

![Cały zestaw: telefon w etui na podstawce Qi2, rozsunięte etui, telefon i szkło hartowane oraz telefon w doku do monitora](obrazy/zestaw.jpg)

*Wizualizacja z modeli 3D z tego repozytorium. Obraz na ekranie jest przykładowy, a urządzenie jeszcze nie powstało.*

Telefon, który jest komputerem PC.

[English summary](README.en.md)

Projekt telefonu z ekranem 7 cali, zwykłym procesorem x86-64 i dwoma portami USB-C. Ma działać na nim zwykły Windows 11 i zwykły Linux, instalowane z pendrive'a.

## Tył telefonu

![Tył telefonu bez etui: dwa aparaty pod wspólną osłoną, lampa, 18 śrub klapki, napis MSIG PC-PHONE 01 i kod QR, obok zbliżenie aparatów, śrub i przycisków](obrazy/tyl-telefonu.jpg)

*Wizualizacja z modelu 3D. Klapkę trzyma 18 śrub, żeby dało się wymienić baterię i dysk, a kod QR zawiera krótką instrukcję otwierania.*

## Telefon jako komputer przy biurku

![U góry telefon podłączony kablem USB-C prosto do monitora, na dole telefon w doku połączonym z monitorem przez HDMI. Na obu monitorach jest pulpit Fedora Linux 45 z KDE Plasma](obrazy/monitor.jpg)

*Wizualizacja zamierzonego działania, jeszcze niesprawdzonego na prawdziwym urządzeniu. Pulpit jest narysowany na potrzeby tego obrazu i nie jest zrzutem ekranu.*

- **Prosto przez USB-C:** monitor musi mieć wejście obrazu USB-C. Drugi port telefonu zostaje wolny.
- **Przez dok:** obraz idzie kablem HDMI, a dok jest zasilany osobnym kablem USB-C.

> **To projekt wstępny. Nic nie zostało jeszcze zbudowane ani przetestowane.** Płytki nie mają ścieżek ani prawdziwych pól lutowniczych, więc nie wysyłaj ich do produkcji. Bateria litowa może się zapalić, dlatego pakiet, ładowanie i zabezpieczenia musi najpierw sprawdzić elektronik z doświadczeniem w bateriach litowych. Modele 3D i pliki STEP, STL i DXF też musi przed użyciem sprawdzić osoba z doświadczeniem w konstrukcji. Przeczytaj [BEZPIECZENSTWO.md](BEZPIECZENSTWO.md).

![Wnętrze telefonu od tyłu: płyta główna, dwa ogniwa i płytka z portami](obrazy/wnetrze-dwie-tasmy.png)

## Najważniejsze założenia

| Cecha | Projekt |
| --- | --- |
| Procesor | Intel Core Ultra 5 226V, 16 GB RAM w obudowie ([pełna specyfikacja](dokumentacja/procesor.md)) |
| Dysk | wymienny SSD NVMe M.2 2230 |
| Ekran | OLED 7 cali, ok. 1280 x 2772 |
| Porty | 2x USB-C (USB4), bez Jacka i tacki SIM |
| Łączność | 5G z eSIM, Wi-Fi 7, Bluetooth, NFC |
| Czujniki z przodu | światło i zbliżenie, pod ekranem |
| Bateria | 2 ogniwa po ok. 4800 mAh szeregowo, ok. 37,5 Wh |
| Ładowanie | do ok. 60 W przez USB-C, do 15 W bezprzewodowo (Qi2) |
| Obudowa | aluminium 7075, klapka na 18 śrubach, 80 x 167 x 12,5 mm |

Pojemność, moc ładowania, temperatury i wytrzymałość to obliczenia i szacunki, a nie pomiary.

## Co jest w repozytorium

| Katalog | Zawartość |
| --- | --- |
| [dokumentacja](dokumentacja/projekt.md) | pełny opis projektu, źródła danych, ryzyka i plan testów |
| [specyfikacja procesora](dokumentacja/procesor.md) | dane Intela i osobno założenia projektu |
| [model-3d](model-3d/) | modele telefonu, etui, podstawki i doku: pliki STEP, źródła i generatory |
| [plytka-drukowana](plytka-drukowana/) | rozmieszczenie i schematy blokowe w KiCad 7, lista 96 elementów |
| [druk-probny](druk-probny/) | pliki STL do sprawdzenia kształtu telefonu |
| [akcesoria](akcesoria/) | pliki STL etui, podstawki Qi2 i doku, szkło hartowane na ekran (DXF i STEP), radiator w STEP |
| [obliczenia-ramy](obliczenia-ramy/) | obliczenia wytrzymałości ramy i ich wyniki |

## Czego brakuje

- Dokumentacji i dostępu do zakupu procesora w małej liczbie.
- Programu UEFI i programu kontrolera EC. Publiczny pakiet startowy Intela nie obejmuje tego procesora.
- Szczegółowego schematu, ścieżek i symulacji USB4.
- Projektu pakietu baterii sprawdzonego przez specjalistę.
- Strojenia anten i badań radiowych.
- Prób na prawdziwym egzemplarzu.

Jeśli znasz się na którejś z tych rzeczy, otwórz zgłoszenie (Issue). Najbardziej przydadzą się osoby od baterii litowych, szybkich sygnałów i firmware.

## Jak odtworzyć pliki

Generatory modeli wymagają tylko Pythona 3. Uruchom je w tej kolejności:

```
python3 model-3d/generator/telefon.py
python3 model-3d/generator/etui.py
python3 model-3d/generator/podstawka_i_dok.py
python3 model-3d/generator/ramka_i_szklo_probne.py
python3 plytka-drukowana/zrodlo/przeglad.py
```

Skrypty rysujące płytki wymagają KiCad 7, a obliczenia bibliotek wymienionych na początku każdego pliku. Obliczenia pochodzą z roboczego środowiska i mogą wymagać ustawienia ścieżek.

Pliki `.part.txt` i `.asm.txt` to tekstowy zapis modelu z narzędzia 3D Builds w Claude. Nie otworzy ich zwykły program CAD. Dlatego obok są pliki STEP z całymi złożeniami: `telefon.step`, `etui.step`, `podstawka.step` i `dok.step`. Można je otworzyć i zmieniać na przykład w FreeCAD, ale bez historii operacji. Po zmianie generatorów pliki STEP trzeba wyeksportować od nowa.

## Licencje

Sprzęt: CERN-OHL-S-2.0. Obliczenia i skrypty pomocnicze: MIT. Dokumentacja i obrazy: CC BY-SA 4.0. Dokładny podział jest w [LICENCJE.md](LICENCJE.md).

Projekt powstał z pomocą Claude (Anthropic). Nazwy producentów i układów należą do ich właścicieli i służą tylko do opisu. Projekt nie jest z nimi powiązany.
