# MSIG PC-PHONE 01 7"

![The full set: phone in its case on the Qi2 stand, case, phone and tempered glass shown apart, and phone in the monitor dock](obrazy/zestaw-en.jpg)

*Rendered from the 3D models in this repository. The screen content is an example and the device has not been built.*

A phone that is a PC.

[Polski opis](README.md)

A concept design for a phone with a 7-inch 19.5:9 OLED screen (about 1280 x 2772), built around a regular x86-64 processor (Intel Core Ultra 5 226V, 16 GB RAM, [full specification](dokumentacja/processor.en.md)) and two USB-C ports. The goal is to install ordinary Windows 11 or Linux from a USB drive.

## Back of the phone

![Back of the phone without the case: two cameras under one cover, flash, 18 cover screws, the MSIG PC-PHONE 01 name and a QR code, next to a close-up of the cameras, screws and buttons](obrazy/tyl-telefonu-en.jpg)

*Rendered from the 3D model. The cover is held by 18 screws so the battery and SSD can be replaced, and the QR code holds short opening instructions in Polish.*

## The phone as a desktop PC

![Top: the phone connected straight to a monitor with a USB-C cable. Bottom: the phone in the dock, connected to the monitor over HDMI. Both monitors show Fedora Linux 45 with KDE Plasma](obrazy/monitor-en.jpg)

*Rendering of the intended use, not yet tested on real hardware. The desktop was drawn for this picture and is not a screenshot.*

- **Directly over USB-C:** the monitor needs a USB-C video input. The second phone port stays free.
- **Through the dock:** video goes over HDMI, and the dock is powered by its own USB-C cable.

## Gamepad

![Top: the phone in the sliding gamepad, seen from the screen side. Bottom: the same set from the back, with the aluminium rail](obrazy/gamepad-en.jpg)

*Rendered from the 3D model. The game library on the screen was drawn for this picture.*

The sliding pad grips the phone in its case from both sides and connects over USB-C, with no battery of its own. A second plug is meant to pass charging through. The sticks and buttons follow an Xbox-like layout. Test files and a description in Polish are in [gamepad](gamepad/).

**The pad has no electronics yet:** its boards and plugs still have to be designed. Strength is an estimate and nobody has tested the prints.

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
| `model-3d` | STEP assemblies, text sources and Python generators for the phone, case, stand, dock and gamepad |
| `plytka-drukowana` | KiCad 7 block-level placement and schematics, parts list |
| `druk-probny`, `akcesoria` | STL files for test prints, heatsink in STEP |
| `gamepad` | STL files for the sliding gamepad, rail in DXF and STEP; no electronics |
| `obliczenia-ramy` | frame strength calculations |

Licences: hardware CERN-OHL-S-2.0, calculations and helper scripts MIT, documentation and images CC BY-SA 4.0. Details: [LICENCJE.md](LICENCJE.md).

Made with help from Claude (Anthropic). Product names belong to their owners; this project is not affiliated with them.
