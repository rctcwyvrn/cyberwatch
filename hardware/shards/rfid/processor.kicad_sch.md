# processor.kicad_sch

## Function
RP2354A: talks to the watch, runs the card protocols, and makes and decodes 125 kHz.

## Interface
| GPIO | Signal | GPIO | Signal |
|---|---|---|---|
| 0 to 3 | HOST MOSI, CS, SCK, MISO | 18, 19 | LF_EN, LF_CLK |
| 8 to 11 | NFC MISO, CS, SCK, MOSI | 20, 21 | NFC_CLK, LF_MOD |
| 12 | NFC_IRQ | 26, 27 | LF_RX2, LF_RX1 (analog) |
| 16, 17 | LF_IN1, LF_IN2 | 28 | LF_LEVEL (analog) |

- Pads: TP4 RUN, TP5 BOOT, TP6 and TP7 USB, TP8 SWCLK, TP9 SWDIO.

## Implementation
- U3 makes the 1.1 V core supply. The chip's own regulator needs a specific polarity-marked inductor that JLCPCB does not list.
  This is Figure 24 of the RP2350 datasheet: VREG_FB to GND, VREG_LX open, VREG_VIN and VREG_AVDD still powered.
- The cost: the core's current comes straight from 3.3 V, with no step-down saving.
- R3 (1k) limits the drive into the 12 MHz crystal.

## Assertions
- [ ] VREG_LX (pin 48) stays open and VREG_FB (pin 50) stays on GND while U3 is fitted.
- [ ] The SPI slave runs in mode 3.
- [ ] No signal depends on an internal pull-down (erratum E9).
