# RFID shard: circuit plan (approved 2026-12-31; schematic approved; routed board, cap and coil former approved 2027-01-01)

Reads, writes and emulates common 13.56 MHz and 125 kHz cards, controlled from the watch and the phone app. For cards you
own or have permission to test. Full slot, 26 x 54 mm strip, 24 x 24 mm antenna area, 125 kHz coil wound by hand.

## Blocks
| Block | Part | JLCPCB stock 2026-12-31 | Job |
|---|---|---|---|
| Processor | RP2354A, C41378174, 2 MB flash inside | 14,648 | Talks to the watch, runs card protocols, makes and decodes 125 kHz, stores cards |
| 13.56 MHz | ST25R3916B-AQWT, C5267436 | 2,243 | Reader and card emulation |
| 125 kHz driver | DRV8837DSGR, C39159 | 131,558 | Drives the coil from 3.3 V; rated to 250 kHz |
| 125 kHz receiver | LBAS21HT1G (C12742) and TLV9062IDGKR (C398356); BAV99 (C2500) as clamp | plenty | Recovers and amplifies the card's signal |
| Shard ID | AT24C02C-XHM-T, C48914 | 3,900 | Tells the watch what is plugged in, address 0x50 |
| Core supply | TLV74311PDBVR, C485147 | 15,832 | Makes 1.1 V for the processor |
| Crystals | 27.12 MHz C113669, 12 MHz C20625731 | plenty | One for each main chip |

## Connection to the watch
- SPI: the watch is master and the RP2354A is slave, SPI mode 3. The slot has no spare interrupt wire, so the watch polls.
- I2C carries only the ID chip. The RP2354A stays off that bus.
- First firmware goes in through test pads (SWD, and USB for the built-in loader). Later updates go over SPI from the watch,
  with two firmware copies so that a failed update can be undone.

## 13.56 MHz
- Four turns printed on the board, about 0.7 uH (estimate), with ST's usual filter and matching parts.
- Matching is calculated for 0.75 uH: about 106 mA. See `nfc.kicad_sch.md` for how strongly this depends on the loop.
- Tune with the 125 kHz coil fitted, because the two sit on the same spot and affect each other.

## 125 kHz
- Coil about 345 uH and 16 ohm, about 87 turns (estimate), in series with 4.7 nF, which resonates at 125 kHz. Three capacitor positions for tuning.
- The coil sees about 63 V peak at full drive, so capacitors are rated 250 V (C415370, C0G) and the receiver divides first.
- Series resistor position: 0 ohm gives about 233 mA peak, 10 ohm 150 mA, 22 ohm 105 mA. Start at 10 ohm.
- 134.2 kHz animal tags work weaker, because the coil is tuned to 125 kHz: about 40 to 70 % of the current.
- Emulation: the driver switches between its "brake" and "coast" states to load the reader's field. **Untested idea**, so there is
  also an unfitted transistor position for doing it the usual way.
- First: EM4100, HID Prox and T5577. Indala-type (PSK) tags need more receiver bandwidth and come later.

## Power (slot gives at least 382 mA at 3.3 V)
| | 13.56 MHz on | 125 kHz on |
|---|---|---|
| Antenna | 150 mA, design target | about 100 mA with 10 ohm |
| Radio chip | up to 23 mA | off |
| Processor and rest | 50 mA, allowance | 50 mA, allowance |
| Total | about 225 mA | about 150 mA |

The firmware never runs both antennas together. The ST chip's driver may take 350 mA, so its antenna matching sets the 150 mA.

## Board
- 4 layers: solid ground under the electronics, no planes in the antenna area. 26 mm wide, body 54 mm long (decided 2026-12-31, was 40).
- The screw hole sits beside the electronics, never inside the antenna; 13.0 mm below the shoulder. Its nut is glued to the board.
- All parts are on the contact side, in an area about 23 x 28 mm above the antenna, about 77 % full. The other side has only
  about 1.5 mm of room in the cap.
- The cap hangs about 57 mm below the case, so it swings more and pulls harder on the slot and latch than a 40 mm one.

## Changed while drawing
- The 1.1 V supply is a separate small regulator. The processor's own one needs an inductor JLCPCB does not list.
- The receiver's diode is a 250 V part, because BAV99 is not rated for the coil's voltage.

## Risks
1. **Board thickness is unknown** (0.6 or 0.8 mm) until the fit-test shard is tried. This does not block the schematic.
2. Range is unknown until a prototype is measured.
3. The electronics area is tight.
4. Two antennas on one spot weaken each other.
5. RP2350-family erratum E9 affects the processor's internal pull-downs, so the board uses external ones.

## Left out
Listening to other readers and cards, the Proxmark software, UHF, its own battery or USB socket.

## Order of work
1. Schematic, then review. 2. Placement, then review. 3. Routing. 4. Cap and winding former. 5. Order files. Firmware is separate.
