# Procesor: Intel Core Ultra 5 226V

[English version](processor.en.md)

Pierwsza część to dane Intela, druga to założenia tego projektu. Nie należy ich mieszać: nie mamy od Intela potwierdzenia, że ten procesor może pracować w telefonie.

## Dane Intela

Źródło: [karta procesora na stronie Intela](https://www.intel.com/content/www/us/en/products/sku/240960/intel-core-ultra-5-processor-226v-8m-cache-up-to-4-50-ghz/specifications.html), w wersji z 23 grudnia 2026. Najważniejsze liczby porównałem z [Notebookcheck](https://www.notebookcheck.net/Intel-Core-Ultra-5-226V-Processor-Benchmarks-and-Specs.893266.0.html), skąd pochodzi też informacja, że RAM jest w obudowie procesora. Obowiązuje zawsze aktualna karta Intela. Niektóre funkcje zależą od całego urządzenia, więc nie muszą działać w każdym komputerze z tym procesorem.

### Podstawowe

| Cecha | Wartość |
| --- | --- |
| Model | Intel Core Ultra 5 226V, seria 2 |
| Nazwa kodowa | Lunar Lake |
| Segment | urządzenia mobilne |
| Premiera | III kwartał 2024 |
| Proces części CPU | TSMC N3B |
| Zastosowanie według Intela | PC, klient, tablet |
| Łączna wydajność AI | 97 TOPS (Int8) |

### Rdzenie i pamięć podręczna

| Cecha | Wartość |
| --- | --- |
| Rdzenie | 8: 4 wydajne (P) i 4 energooszczędne (LPE) |
| Wątki | 8, bez Hyper-Threading |
| Najwyższe taktowanie P | 4,5 GHz |
| Najwyższe taktowanie LPE | 3,5 GHz |
| Taktowanie bazowe P i LPE | 2,1 GHz |
| Pamięć podręczna | 8 MB Intel Smart Cache |
| Instrukcje | 64-bitowe, SSE4.1, SSE4.2, AVX2 |

### Moc i temperatura

| Cecha | Wartość |
| --- | --- |
| Moc bazowa | 17 W |
| Najwyższa moc turbo | 37 W |
| Najniższa gwarantowana moc | 8 W |
| Najwyższa temperatura pracy | 100 °C |

### Pamięć RAM

| Cecha | Wartość |
| --- | --- |
| Pojemność | 16 GB, w obudowie procesora |
| Typ i szybkość | LPDDR5X, do 8533 MT/s |
| Kanały | 2 |

### Grafika

| Cecha | Wartość |
| --- | --- |
| Układ | Intel Arc 130V |
| Rdzenie Xe | 7 |
| Taktowanie | 400 MHz bazowe, do 1,85 GHz |
| Wydajność AI | 53 TOPS (Int8) |
| Wyjścia obrazu | eDP 1.5, DP 2.1 UHBR20, HDMI 2.1 FRL |
| Liczba ekranów | do 3 |
| Najwyższa rozdzielczość DP | 7680 x 4320, 60 Hz |
| Najwyższa rozdzielczość HDMI | 7680 x 4320, 60 Hz (FRL); 4096 x 2304, 60 Hz (TMDS) |
| Najwyższa rozdzielczość eDP | 3840 x 2400, 120 Hz |
| DirectX / OpenGL / OpenCL | 12.2 / 4.6 / 3.0 |
| Kodowanie i dekodowanie sprzętowe | H.264, H.265 (HEVC), AV1 |
| Tylko dekodowanie | H.266 (VVC) |
| Quick Sync Video | tak |

### Układ AI (NPU)

| Cecha | Wartość |
| --- | --- |
| Nazwa | Intel AI Boost |
| Wydajność | 40 TOPS (Int8) |
| Obsługa rzadkich sieci (sparsity) | tak |
| Windows Studio Effects | tak |
| Biblioteki | OpenVINO, WindowsML, DirectML, ONNX RT, WebNN |

### Złącza i obudowa

| Cecha | Wartość |
| --- | --- |
| Thunderbolt 4 | tak |
| PCI Express | 8 linii: 4 linie 5.0 i 4 linie 4.0 |
| Podział linii | 1x4 (x2, x4) 5.0 i 1x4 (x1, x2, x4) 4.0 |
| Obudowa | FCBGA2833, 27,5 x 27 mm |

### Funkcje

| Cecha | Wartość |
| --- | --- |
| Thread Director | tak |
| Speed Shift | tak |
| Enhanced SpeedStep | tak |
| Turbo Boost | 2.0 |
| Turbo Boost Max 3.0 | nie |
| Smart Sound | tak |
| Wake on Voice | tak |
| High Definition Audio | tak |
| Adaptix | tak |
| Thermal Monitoring | tak |
| Volume Management Device (VMD) | nie |

### Bezpieczeństwo i wirtualizacja

| Cecha | Wartość |
| --- | --- |
| VT-x | tak |
| VT-x z EPT | tak |
| VT-d | tak |
| VT-rp | nie |
| AES New Instructions | tak |
| Secure Key | tak |
| Boot Guard | tak |
| OS Guard | tak |
| Execute Disable Bit | tak |
| Mode-based Execute Control (MBEC) | tak |
| Control-Flow Enforcement Technology | tak |
| Trusted Execution Technology | tak |
| Threat Detection Technology (TDT) | tak |
| Partner Security Engine | tak |
| Standard Manageability (ISM) | tak |
| Active Management Technology (AMT) | nie |
| Total Memory Encryption - Multi Key | nie |
| Remote Platform Erase (RPE) | nie |
| One-Click Recovery | nie |
| Stable IT Platform Program (SIPP) | nie |

## Jak używa go ten projekt

To nasze założenia i szacunki, a nie dane Intela. Nic z tego nie było jeszcze mierzone.

| Temat | Założenie projektu |
| --- | --- |
| Stały pobór mocy | około 5–6 W, bo tyle ciepła odda według szacunku obudowa bez wentylatora |
| Wobec danych Intela | to **mniej niż 8 W**, czyli najniższa moc gwarantowana przez Intela. Praca przy 5–6 W jest niepotwierdzona |
| Pełna moc | tylko w krótkich seriach, przy długiej pracy procesor zwolni |
| Czas pracy na baterii 37,5 Wh | około 7 godzin przy 5 W, około 4,5 godziny przy 8 W |
| Dysk | wymienny SSD NVMe M.2 2230 na czterech liniach PCIe |
| Porty | 2x USB-C z USB4, każdy z układem JHL9040R. Szybkość 40 Gb/s wymaga symulacji i prób |
| Ekran telefonu | wyjście eDP przez mostek LT7911EXC na MIPI DSI |
| Rozbudowa RAM | niemożliwa, pamięć jest w obudowie procesora |

**Co trzeba potwierdzić u Intela lub dystrybutora:** zakup w małej liczbie, dostęp do pełnej dokumentacji i pracę poniżej 8 W. Jeśli próby przy 6 W wypadną źle, trzeba zmienić procesor albo dodać chłodzenie.

Więcej jest w [opisie projektu](projekt.md). Intel, Core i Arc to znaki towarowe Intel Corporation. Projekt nie jest powiązany z Intelem.
