# Processor: Intel Core Ultra 5 226V

[Wersja polska](procesor.md)

The first part is Intel's data, the second is this project's assumptions. Keep them apart: we have no confirmation from Intel that this processor can be used in a phone.

## Intel's data

Source: [processor page on Intel's website](https://www.intel.com/content/www/us/en/products/sku/240960/intel-core-ultra-5-processor-226v-8m-cache-up-to-4-50-ghz/specifications.html), as of 23 December 2026. Key figures were cross-checked with [Notebookcheck](https://www.notebookcheck.net/Intel-Core-Ultra-5-226V-Processor-Benchmarks-and-Specs.893266.0.html), which is also the source for the memory being on the processor package. Intel's current page always takes precedence. Some features depend on the whole device, so they may not work in every computer with this processor.

### Essentials

| Item | Value |
| --- | --- |
| Model | Intel Core Ultra 5 226V, Series 2 |
| Code name | Lunar Lake |
| Segment | mobile |
| Launch | Q3 2024 |
| CPU lithography | TSMC N3B |
| Intel use conditions | PC, client, tablet |
| Overall peak AI performance | 97 TOPS (Int8) |

### Cores and cache

| Item | Value |
| --- | --- |
| Cores | 8: 4 performance (P) and 4 low-power efficient (LPE) |
| Threads | 8, no Hyper-Threading |
| P-core max turbo | 4.5 GHz |
| LPE-core max turbo | 3.5 GHz |
| P-core and LPE-core base | 2.1 GHz |
| Cache | 8 MB Intel Smart Cache |
| Instruction set | 64-bit, SSE4.1, SSE4.2, AVX2 |

### Power and temperature

| Item | Value |
| --- | --- |
| Processor base power | 17 W |
| Maximum turbo power | 37 W |
| Minimum assured power | 8 W |
| Max operating temperature | 100 °C |

### Memory

| Item | Value |
| --- | --- |
| Capacity | 16 GB, on package |
| Type and speed | LPDDR5X, up to 8533 MT/s |
| Channels | 2 |

### Graphics

| Item | Value |
| --- | --- |
| GPU | Intel Arc 130V |
| Xe-cores | 7 |
| Frequency | 400 MHz base, up to 1.85 GHz |
| AI performance | 53 TOPS (Int8) |
| Display outputs | eDP 1.5, DP 2.1 UHBR20, HDMI 2.1 FRL |
| Displays | up to 3 |
| Max resolution, DP | 7680 x 4320, 60 Hz |
| Max resolution, HDMI | 7680 x 4320, 60 Hz (FRL); 4096 x 2304, 60 Hz (TMDS) |
| Max resolution, eDP | 3840 x 2400, 120 Hz |
| DirectX / OpenGL / OpenCL | 12.2 / 4.6 / 3.0 |
| Hardware encode and decode | H.264, H.265 (HEVC), AV1 |
| Decode only | H.266 (VVC) |
| Quick Sync Video | yes |

### AI unit (NPU)

| Item | Value |
| --- | --- |
| Name | Intel AI Boost |
| Performance | 40 TOPS (Int8) |
| Sparsity support | yes |
| Windows Studio Effects | yes |
| Frameworks | OpenVINO, WindowsML, DirectML, ONNX RT, WebNN |

### Expansion and package

| Item | Value |
| --- | --- |
| Thunderbolt 4 | yes |
| PCI Express | 8 lanes: 4 of 5.0 and 4 of 4.0 |
| Lane configurations | 1x4 (x2, x4) 5.0 and 1x4 (x1, x2, x4) 4.0 |
| Package | FCBGA2833, 27.5 x 27 mm |

### Technologies

| Item | Value |
| --- | --- |
| Thread Director | yes |
| Speed Shift | yes |
| Enhanced SpeedStep | yes |
| Turbo Boost | 2.0 |
| Turbo Boost Max 3.0 | no |
| Smart Sound | yes |
| Wake on Voice | yes |
| High Definition Audio | yes |
| Adaptix | yes |
| Thermal Monitoring | yes |
| Volume Management Device (VMD) | no |

### Security and virtualization

| Item | Value |
| --- | --- |
| VT-x | yes |
| VT-x with EPT | yes |
| VT-d | yes |
| VT-rp | no |
| AES New Instructions | yes |
| Secure Key | yes |
| Boot Guard | yes |
| OS Guard | yes |
| Execute Disable Bit | yes |
| Mode-based Execute Control (MBEC) | yes |
| Control-Flow Enforcement Technology | yes |
| Trusted Execution Technology | yes |
| Threat Detection Technology (TDT) | yes |
| Partner Security Engine | yes |
| Standard Manageability (ISM) | yes |
| Active Management Technology (AMT) | no |
| Total Memory Encryption - Multi Key | no |
| Remote Platform Erase (RPE) | no |
| One-Click Recovery | no |
| Stable IT Platform Program (SIPP) | no |

## How this project uses it

These are our assumptions and estimates, not Intel's data. None of them has been measured yet.

| Topic | Project assumption |
| --- | --- |
| Sustained power | about 5–6 W, the heat we estimate the fanless body can shed |
| Compared with Intel's data | this is **below 8 W**, Intel's minimum assured power. Running at 5–6 W is unconfirmed |
| Full power | short bursts only, the processor slows down under long loads |
| Runtime on the 37.5 Wh battery | about 7 hours at 5 W, about 4.5 hours at 8 W |
| Storage | replaceable NVMe M.2 2230 SSD on four PCIe lanes |
| Ports | 2x USB-C with USB4, each with a JHL9040R retimer. 40 Gb/s needs simulation and testing |
| Phone screen | eDP output through an LT7911EXC bridge to MIPI DSI |
| RAM upgrade | not possible, the memory is on the processor package |

**To confirm with Intel or a distributor:** buying in small quantities, access to the full documentation and operation below 8 W. If tests at 6 W go badly, the processor has to change or cooling has to be added.

More in the [project description](projekt.md) (in Polish). Intel, Core and Arc are trademarks of Intel Corporation. This project is not affiliated with Intel.
