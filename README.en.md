# MSIG PC-PHONE 01 7"

![The full set: phone in its case on the Qi2 stand, case, phone and tempered glass shown apart, and phone in the monitor dock](obrazy/zestaw-en.jpg)

*Rendered from the 3D models in this repository. The screen content is an example and the device has not been built.*

A phone that is a PC.

[Polski opis](README.md)

A concept design for a 7-inch phone built around a regular x86-64 processor (Intel Core Ultra 5 226V, 16 GB RAM, [full specification](dokumentacja/processor.en.md)) and two USB-C ports. The goal is to install ordinary Windows 11 or Linux from a USB drive.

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

## System and games

These are design goals, not yet tested on a prototype.

- **Updates straight from the system makers.** Windows 11 updates should come from Microsoft and Fedora updates from the Fedora Project, as on any PC, without waiting for a phone maker. There is no preset date when the phone stops getting them, but nobody can promise them forever. You need to move to newer versions: a [Fedora](https://endoflife.date/fedora) release usually gets about 13 months of support, and a [Windows 11 Home and Pro](https://learn.microsoft.com/en-us/lifecycle/products/windows-11-home-and-pro) version about 24 months. UEFI and some drivers depend on separate suppliers.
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
