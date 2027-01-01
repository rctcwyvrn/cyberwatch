# Signal and RFID shards: plan (draft, nothing designed yet)

Update 2026-12-30: option A chosen. Proxmark and Flipper functions come first, Glasgow later. The watch gets one full
and four small slots, so RFID goes in the full slot, and sub-GHz radio becomes a small shard. The order of work below is out of
date and will be rewritten once the slots are approved.

Goal: shards with the functions of a Glasgow Interface Explorer and a Proxmark 5, controlled from the watch and an
Android app.

Update 2026-12-31: RFID shard circuit decided. NFC reader chip only (ST25R3916B, RP2350, separate 125 kHz circuit). No raw
listening circuit and no Proxmark 5 copy, so it will not run the Proxmark software. Antenna shape: a 26 x 40 mm strip with a 24 x 24 mm loop below the electronics
(`hardware/drafts/2026-12-31-rfid-antenna-shape/`). Its cap needs the screw beside the electronics, away from the antenna.

## What the originals have
| | Glasgow revC3 | Proxmark 5 |
|---|---|---|
| Logic | iCE40HX8K FPGA | AT32F435 at 288 MHz and a Gowin FPGA (part not stated) |
| Front end | 16 pins, 1.8 to 5 V, one SN74LVC1T45 each, 33R in series | LF 125 to 500 kHz, HF 13.56 MHz, 10-bit ADC |
| Link | USB 480 Mbit/s (FX2) | USB-C |
| Extras | Pull resistors, voltage and current sensing (INA233) | Swappable antennas; UHF antenna not developed yet |
| Software | Python on a computer, 0BSD / Apache-2.0 | Iceman firmware, GPLv3 or later, still beta |

Sources (read 2026-12-30): glasgow-embedded.org/latest/revisions/revC3.html, github.com/GlasgowEmbedded/glasgow,
proxmark.com/proxmark-3-hardware/proxmark-5, github.com/muelli/proxmark5. No Proxmark 5 schematic was found.

## Limits set by the watch
- 3.3 V, about 380 mA, so about 1.25 W for the whole shard. A Glasgow alone may take 500 mA at 5 V (2.5 W).
- Six signal wires. Live streaming is far slower than Glasgow's USB, so fast captures must be stored on the shard.

## Option A: phone first (recommended)
Both shards share one small base: ID EEPROM, RP2350 (C42411118) as the slot's partner, power switch.
- **Signal shard:** Gowin GW1NR-9 FPGA (C5799578, 353 in stock, $23.43) with built-in RAM for captures. 8 pins first,
  1.8 to 5 V, SN74LVC1T45 per pin, 33R, clamps, pull resistors, INA233 sensing.
  Functions in order: logic analyser, UART, I2C, SPI and flash chips, SWD/JTAG, signal generator.
- **RFID shard:** ST25R3916B (C5267436, 2352 in stock, $6.47) for 13.56 MHz: ISO14443A/B, ISO15693, FeliCa and card
  emulation. Separate 125 kHz circuit on the RP2350 for LF cards. Printed HF antenna, wound LF coil.
- Gives up: 480 Mbit/s streaming, the original computer software without porting, full raw sniffing, UHF.

## Option B: close copies
- **Signal shard:** Glasgow's own circuit (FX2 and iCE40HX8K) with its own USB-C for power and the computer.
- **RFID shard:** FPGA, fast ADC and antenna drivers, with the Iceman firmware ported.
- Gives up: small size, low cost, running from the watch alone. iCE40HX8K has no JLCPCB stock, so it must be sourced
  separately. The Iceman port is a large job.

## Rules for both
- A shard with its own USB power must never feed the watch's 3.3 V.
- Target voltage is off until chosen on the phone or watch.
- RFID tools are for cards and readers you own or have permission to test.

## To check before designing
- GW1NR-9 size and RAM, and which of its features the open tools support.
- ST25R3916B current at the shard's 3.3 V, and read range near the watch, the battery and a body.
- Antenna position: the shard hangs below the watch, clear of its metal.

## Order of work
1. Base plus signal shard with 8 pins. 2. RFID shard on the same base. 3. More pins or raw sniffing if missed.
