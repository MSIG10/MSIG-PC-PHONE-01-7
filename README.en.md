# MSIG PC-PHONE 01 7"

![The full set: phone in its case on the Qi2 stand, case, phone and tempered glass shown apart, and phone in the monitor dock](obrazy/zestaw-en.jpg)

*Rendered from the 3D models in this repository. The screen content is an example and the device has not been built.*

A phone that is a PC.

[Polski opis](README.md)

A concept design for a phone with a 7-inch 19.5:9 OLED screen (about 1280 x 2772), built around a regular x86-64 processor (Intel Core Ultra 5 226V, 16 GB RAM, [full specification](dokumentacja/processor.en.md)) and two USB-C ports. The goal is to install ordinary Windows 11 or Linux from a USB drive.

## Back of the phone

![Back of the phone without the case: two cameras under one cover, flash, 18 screws in the cream cover, a small vertical MSIG PC-PHØNE 01 logo and a small QR code near the edge, next to a close-up of the cameras, screws and buttons](obrazy/tyl-telefonu-en.jpg)

*Rendered from the 3D model. The cover is held by 18 screws so the battery and SSD can be replaced, and the QR code holds short opening instructions in Polish and works offline. The logo is close in tone to the background.*

## The phone as a desktop PC

![Top: the phone connected straight to a monitor with a USB-C cable. Bottom: the phone in the dock, connected to the monitor over HDMI. Both monitors show Fedora Linux 45 with KDE Plasma](obrazy/monitor-en.jpg)

*Rendering of the intended use, not yet tested on real hardware. The desktop was drawn for this picture and is not a screenshot.*

- **Directly over USB-C:** the monitor needs a USB-C video input. The second phone port stays free.
- **Through the dock:** video goes over HDMI, and the dock is powered by its own USB-C cable.

## One Fedora 45, three modes

![The phone with Plasma Mobile, a monitor with Plasma Desktop and a TV with Plasma Bigscreen](obrazy/trzy-tryby-en.jpg)

*Rendering of the intended use. The screens are drawn, and nobody has tested this on the phone yet.*

Fedora 45 for regular PCs packages three versions of KDE Plasma, so you can match the look of the system to the screen:

| Screen | Mode | How to install it |
| --- | --- | --- |
| Phone | [Plasma Mobile](https://fedoraproject.org/spins/kde-mobile/download/), large icons and touch | ready-made beta image or a [package](https://packages.fedoraproject.org/pkgs/plasma-mobile/plasma-mobile/) |
| Monitor | [Plasma Desktop](https://fedoraproject.org/kde/download/), windows, keyboard and mouse | ready-made image |
| TV | Plasma Bigscreen, large tiles for a remote or gamepad | [package](https://packages.fedoraproject.org/pkgs/plasma-bigscreen/plasma-bigscreen/) added to Fedora, [no separate image](https://plasma-bigscreen.org/get/) |

- **The phone does not switch modes by itself.** To move between Mobile and Desktop you [log out and back in](https://discuss.kde.org/t/convergence-like-features-in-plasma-mobile-desktop/44526). A [separate menu icon](https://github.com/KDE/plasma-bigscreen/blob/Plasma/6.8/bin/plasma-bigscreen-swap-session.desktop.cmake) switches from Desktop to Bigscreen and back.
- **Phone without the bottom bar.** The Plasma Mobile settings let you [turn off the button bar](https://github.com/KDE/plasma-mobile/blob/Plasma/6.8/kcms/navigation/ui/main.qml) and use gestures only.
- **One mode at a time.** We found no confirmation that Plasma Mobile on the phone and Plasma Desktop on a monitor can run at the same time.

## Gamepad

![Three views: the phone in the extended gamepad, the folded gamepad without the phone, and the phone in the gamepad from the back with two aluminium rails](obrazy/gamepad-en.jpg)

*Rendered from the 3D model. The game library on the screen was drawn for this picture.*

- **With the phone:** the pad grips the phone in its case from both sides and connects over USB-C. A second plug is meant to pass charging through.
- **Without the phone:** the grips slide together to 159 mm, the width of a regular controller. The pad is then meant to work over Bluetooth with its own 1000 mAh battery.
- **Weight:** about 300 g, or about 720 g with the phone in its case and screen glass.

The sticks and buttons follow an Xbox-like layout. Test files and assembly notes in Polish are in [gamepad](gamepad/).

**The pad has no electronics yet:** its boards, plugs, battery charging and firmware still have to be designed. Strength is an estimate and nobody has tested the prints. Some older Windows games may need the cable or Steam instead of Bluetooth alone.

## Travel stand

![Top: the phone in its case stands sideways on the stand next to the folded gamepad. Bottom: the stand folded flat, from the front and from below with its QR code](obrazy/podstawka-podrozna-en.jpg)

*Rendered from the 3D model. The game library on the screen was drawn for this picture.*

A small folding stand for playing with the gamepad detached, for example on a train. The phone stands sideways on it, with or without the case, and the side ports stay free.

- **Folded:** 90 x 89 mm, 11.3 mm thick and 15.9 mm at the front edge. It weighs about 112 g.
- **Positions:** 20, 35 or 50 degrees from vertical. On a train, 35 and 50 are better, because at 20 the phone tips forward most easily.
- **Build:** three PETG parts and two steel pins. The phone rests on a slope with no lip in front, so a hard jerk can slide it off.

Print files and notes in Polish are in [podstawka-podrozna](podstawka-podrozna/). Strength is an estimate and nobody has tested a print.

## Charging stand and dock

Both are shown in the first picture. The phone sits low in them so it is harder to tip over.

![The Qi2 charging stand with and without the phone, in section and from below; captions in Polish](obrazy/podstawka-qi2.png)

![The dock with the phone, from the back and in section with the air path; captions in Polish](obrazy/dok-do-monitora.png)

> **Have an older dock body file?** Until about 2:00 UTC on 1 January 2027, `korpus-doku.stl` had a fault: a thin membrane covered the fan opening. Download the new body together with the new base (`dno-doku.stl`), because they only fit each other.

- **Qi2 charging stand:** the front has one height and the phone stands in a recess, 12 mm above the desk. The back of the support is parallel to the phone, and the cable runs inside it. At this height you cannot plug a cable in from below.
- **Monitor dock:** the phone stands in a recess, about 24 mm above the desk, with nothing sticking out below it. The dock has HDMI, two USB-C and one USB-A data ports, Ethernet, a 3.5 mm jack, a USB-C power input and a USB4 / eGPU port.
- **USB4 / eGPU port:** this is the second port of the phone, brought out to the back of the dock. It is meant for regular USB-C, a USB4 device, a USB-C monitor or the eGPU box, one at a time. It gives 5 V to small devices but does not charge the phone or a laptop. These are design assumptions that nobody has tested yet.
- **Cooling in the dock:** a Noctua NF-A8 5V PWM fan (80 mm) at the back cools the processor area through a heatsink and sends some air to the port electronics.
- **Supports in the dock:** two supports keep the phone from falling inside. They have windows, so air still passes through.
- **Assembling the dock:** 20 hex socket screws, shown in a [separate drawing](obrazy/srubki-doku.png) with Polish captions. Undo 4 of them and the base comes out with all the electronics.

By calculation, both can be tilted by more than 40 degrees before they fall over.

![Close-ups of the sockets in the dock and the eGPU box, and the small vertical logo on the phone and case; captions in Polish](obrazy/gniazda-i-logo.png)

The sockets in the models have real dimensions and end flush with the wall. In the dock they are all on one board, with their names on the back wall.

### Dock port board

![Block diagram of the port board: from the phone and the power supply, through the splitter, hub and power stages, to the sockets; captions in Polish](plytka-doku/schemat-blokowy.png)

There is now a preliminary design of the board: schematic, a list of 71 parts and their placement in KiCad, in [plytka-doku](plytka-doku/). **Do not order it.** It has no traces and the chip pins are only named, so an electronics engineer has to finish it.

- **The fan is meant to stop while the processor is cool.** The program and a simulation are ready, but nobody has tried them on a real fan yet.
- **Video:** HDMI is meant to give 4K 60 Hz. While fast USB is in use, colour is reduced to 4:2:2.
- **Power supply:** by estimate, 100 W is enough for the ports and for charging the phone at up to 45 W.

### Print the small sample first

![The dock recess with two soft pads, and the exploded print sample: phone bottom, body section, dummy plugs and clamp; captions in Polish](obrazy/proba-doku.png)

Before printing the whole dock, print the [small sample](akcesoria/proba-doku/), about 60 g of PETG. It shows whether the phone sits well and whether the plugs meet the ports. The recess also has soft TPU pads so the case does not get scratched.

## eGPU box (concept)

![Top: the eGPU box next to the dock with the phone. Bottom: both from the back, joined by a single USB-C cable](obrazy/skrzynka-egpu-en.jpg)

*Rendered from the 3D model. This is a concept with no print files.*

The graphics card and an off-the-shelf power supply sit in a separate box, so the dock stays small. One 40 Gb/s USB-C cable joins them, ideally half a metre long. The box measures 130 x 293 x 178 mm and weighs about 3.6 kg with the card.

- **Card:** fits cards up to about 285 x 125 x 50 mm. The monitor plugs into the card outputs. In a [2021 test of one card](https://www.engadget.com/2257761/egpu-come-with-limitations/) the loss against a desktop was 7 to 32%.
- **With another computer:** the same box is meant to work with the mini PC from the [MSIG PC-TV](https://github.com/MSIG10/MSIG-PC-TV) project, but only with cassette 2, which has USB4.
- **Intel Arc warning:** Intel says these cards [are not meant for eGPU use](https://www.intel.com/content/www/us/en/support/articles/000098033/graphics.html).
- **Unconfirmed:** the full 40 Gb/s on the phone's board, card support in UEFI, the temperature inside the box and the exact socket position on the ready-made eGPU board.
- **Mains power:** only a ready-made certified power supply. An electronics engineer has to design the rest.

## Names and QR codes

![Phone and case with a small vertical logo and a small QR code on the back, next to the charging stand, dock, eGPU box, gamepad and travel stand; captions in Polish](obrazy/nazwy-i-kody-qr.png)

Each accessory has just its name on the front, and its name with a QR code leading to this repository on the back or underside. The phone and case have only a small vertical logo on the back, with 2.6 mm letters and a 12 x 12 mm QR code. So far these small codes have been read by software from model images, not by a phone from a finished part. A 1:1 sticker sheet is in [naklejki-qr.pdf](akcesoria/naklejki-qr.pdf).

## Updates like on a regular PC

**You decide how long you use the phone, not its maker.** You update the system as on any PC: from Fedora 45 to 46, 47 and later, and Windows 11 to its next versions. You can also install a different system from a USB drive at any time.

On many Android phones the maker decides when new versions stop. Today they promise [from about 2 to 7 years](https://heise.de/-11163863), depending on the model. Here there is no such date: when one system drops this processor, you can move to another.

In short, keep in mind:

- You have to move to each new version yourself. One Fedora release gets [about 13 months](https://endoflife.date/fedora) of support.
- A future Windows may have higher requirements. Microsoft has not announced a successor to Windows 11 yet.
- UEFI and some drivers depend on separate suppliers.

## Choice of systems

The phone has a regular x86-64 processor, the Intel Core Ultra 5 226V from the Lunar Lake family. Linux has had stable support for its graphics [since kernel 6.12](https://phoronix.com/news/Linux-6.12-Released). **No system has been tested on this phone yet, because there is no prototype.** As of 30 December 2026.

### Main

| System | x86-64 version | This processor |
| --- | --- | --- |
| Windows 11 | yes | [Microsoft's list](https://learn.microsoft.com/en-us/windows-hardware/design/minimum/supported/windows-11-25h2-supported-intel-processors) includes Core Ultra Series 2, and laptops with the 226V ship with Windows 11 |
| [Fedora KDE Plasma Desktop](https://fedoraproject.org/kde/download/) | yes | kernel newer than 6.12 |
| Ubuntu | yes | a Dell laptop with the 226V is [certified for Ubuntu 24.04 LTS](https://ubuntu.com/certified/202410-35905) |
| [Debian 13](https://www.gamingonlinux.com/2025/08/debian-13-trixie-released-with-linux-kernel-6-12/) | yes | kernel 6.12 |
| [openSUSE Leap 16](https://itsfoss.com/news/opensuse-leap-16-release/) | yes | kernel 6.12 |
| [Arch Linux](https://www.archlinux.org/download/) | yes | always a recent kernel |
| [Bazzite](https://docs.bazzite.gg/General/FAQ/), for gaming | yes | supports Intel Arc graphics, but handhelds with it still lack some features |

### Experimental

| System | x86-64 version | What is known |
| --- | --- | --- |
| [Fedora KDE Plasma Mobile](https://fedoraproject.org/spins/kde-mobile/download/) | yes | touch interface on the same Fedora |
| [Nura](https://computingforgeeks.com/install-nura-postmarketos/), formerly postmarketOS | yes, one image for PCs | Plasma Mobile or Phosh; needs Secure Boot turned off |
| SteamOS, for gaming | yes | a beta version [ran on the MSI Claw 8](https://www.club386.com/look-out-steam-deck-steamos-now-runs-on-intel-handhelds/) with a processor from the same family |
| [Bliss OS](https://sourceforge.net/projects/blissos-x86/), Android for PCs | yes | runs without a virtual machine; support for this processor is unconfirmed |
| LineageOS | officially only for a [virtual machine](https://wiki.lineageos.org/libvirt-qemu) | would need separate porting to run on the phone itself |
| Ubuntu Touch | [only the old 16.04 version](https://devices.ubuntu-touch.io/device/x86/) | no current release for PCs, so it would need porting |

Touch, cameras, modem, sound and sleep will have to be checked separately in every system. For example, users report [the display freezing after sleep](https://discussion.fedoraproject.org/t/lunar-lake-arc-130v-140v-graphic-freezing-on-resume-from-suspend/199710) on laptops with this processor family.

## USB-C ports

![Bottom of the phone from the back without and with the steel bridge, and a section through a USB-C port with its silicone seal; captions in Polish](obrazy/porty-usb-c.png)

Frequent docking should not push the ports in or crack their board, so both sockets rest on the metal frame.

- **Mounting:** a steel bridge on three M1.4 screws and an M1.6 stud carries the plug force into the frame. The screws pass through small holes in the port board, whose corners next to the sockets are rounded. By estimate, a 100 N push (about 10 kg) moves the socket by about 0.01 mm.
- **Sealing:** each socket has a silicone ring in a recess of the frame.
- **IP68 is a goal, not a confirmed rating.** The buttons, slider, microphones and back cover must be sealed too, and only testing a prototype can settle the rating.
- **Repair:** worn ports are replaced together with the small lower board, with nothing to unglue.

The [Same Sky UJ40-C-MSMT-TR-68](https://www.sameskydevices.com/product/interconnect/connectors/usb-connectors/uj40-c-msmt-tr-68) socket is only a candidate so far. Its dimensions must be taken from the maker's drawing.

## GPS and navigation

![Top of the phone from the back with the two upper antennas, and the board from the screen side with the 5G and GPS modem; captions in Polish](obrazy/gps-w-telefonie.png)

The receiver is inside the 5G modem of the Quectel RM520N-GL class, so no separate chip is needed. Nobody has tested it in this phone yet.

- **Satellite systems:** [GPS, Galileo, GLONASS, BeiDou and QZSS](https://mm.digikey.com/Volume0/opasdata/d220001/medias/docus/7133/Quectel_RM520N_Series_5G_Specification_V1.3.pdf). The maker lists this as an option, so the version with the receiver has to be ordered.
- **Antennas:** the upper section of the frame receives GPS, because the hand covers it less often than the bottom. The first version relies on the L1 band alone. The modem [also has an input for the L5 band](https://e2e.ti.com/cfs-file/__key/communityserver-discussions-components-files/138/rm520_5F00_modem_5F00_datasheet.pdf), but the corner antenna is too small for it today.
- **Linux:** [ModemManager](https://freedesktop.org/software/ModemManager/api/latest/gdbus-org.freedesktop.ModemManager1.Modem.Location.html) can report the position from a modem. This has to be checked, because over PCIe this modem [does not send continuous GPS data](https://forums.quectel.com/t/rm520-gl-no-nmea-output/44083).
- **Windows:** maps get the position only if the modem supplier provides a [GNSS driver](https://learn.microsoft.com/en-my/Windows-hardware/drivers/gnss/gnss-driver-architecture).

## Games

These are design goals, not yet tested on a prototype.

- **PC games without processor emulation.** The phone has a regular x86-64 processor, so Windows games should run in Windows 11 as on other computers with this chip.
- **Steam** runs on Windows and Linux. On Linux, [Proton](https://partner.steamgames.com/doc/steamhardware/proton?language=english) runs many Windows games, but not all. Games with kernel-level anti-cheat, for example, do not work.
- **Epic Games Launcher** runs on Windows. Linux has an official Preview version, [including Fedora 43 and newer](https://www.gamingonlinux.com/2026/11/epic-games-launcher-preview-now-supported-across-fedora-ubuntu-and-debian/). Many games need a compatibility layer there.
- **No performance promises.** Integrated graphics and small cooling will limit demanding games. Only prototype tests will show the frame rates.

> **This is an early concept. Nothing has been built or tested.** The boards have no routing and no real footprints, so do not send them to manufacturing. Lithium batteries can catch fire: an engineer experienced with lithium battery packs must review the pack, charging and protection before anyone builds this. The 3D models and the STEP, STL and DXF files also need review by a qualified mechanical engineer before use. See [BEZPIECZENSTWO.md](BEZPIECZENSTWO.md) (safety, in Polish and English).

The full documentation is in Polish: [dokumentacja/projekt.md](dokumentacja/projekt.md). Capacity, charging, thermal and strength figures are calculations, not measurements.

| Folder | Contents |
| --- | --- |
| `model-3d` | STEP assemblies, text sources and Python generators for the phone, case, stand, dock, gamepad, travel stand and the eGPU box concept; the generators need Python 3 and `segno` |
| `plytka-drukowana` | KiCad 7 block-level placement and schematics, parts list |
| `plytka-doku` | preliminary dock port board in KiCad 7, fan control program and simulation |
| `druk-probny`, `akcesoria` | STL files for test prints, heatsink in STEP, QR code stickers, small dock sample |
| `gamepad` | STL files for the sliding gamepad, two rails in DXF and STEP; no electronics |
| `podstawka-podrozna` | STL files and calculations for the folding travel stand |
| `obliczenia-ramy` | frame strength calculations |
| `obliczenia-portow` | USB-C port mounting calculations |

Related projects (in Polish): [MSIG PC-TV](https://github.com/MSIG10/MSIG-PC-TV), a TV with a swappable computer, and [MSIG nanoPC](https://github.com/MSIG10/MSIG-nanoPC), a small PC concept in the size of the Dell Wyse 3040, with or without a fan.

Licences: hardware, documentation and images are under the [MSIG Licence 1.0](LICENSE) (in Polish): free for private use and for up to 10 devices a year, while larger production or sales need an agreement and a fee of 1% of sales (msig@tutamail.com). Calculations and helper scripts: MIT. Details: [LICENCJE.md](LICENCJE.md).

Made with help from Claude (Anthropic). Product names belong to their owners; this project is not affiliated with them.
