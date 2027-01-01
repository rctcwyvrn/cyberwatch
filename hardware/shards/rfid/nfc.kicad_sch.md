# nfc.kicad_sch

## Function
13.56 MHz reader and card emulation: ST25R3916B, its crystal, and the filter and matching parts for the printed loop.

## Interface
- SPI and interrupt through the `NFC_*` labels. `NFC_CLK` is the chip's clock output to the processor.
- AE1 is the printed loop. Its footprint `RFID_Loop_24x24mm` is made at the board stage.

## Implementation
- Runs from 3.3 V, so firmware must set bit sup3V.
- C33 is 22 nF, as active wave shaping requires (datasheet 4.2.12).
- C37/C44 (200 pF) and C39/C46 (220 pF) are calculated for a 0.75 uH loop. C38, C40, C45 and C47 are empty tuning positions.

| Loop | Load | Supply | RFI pin |
|---|---|---|---|
| 0.70 uH | 37+27j ohm | 50 mA | 1.6 Vpp |
| 0.75 uH | 19+2j ohm | 106 mA | 2.6 Vpp |
| 0.80 uH | 7+7j ohm | 193 mA | 3.0 Vpp |

- These assume a coil Q of 35. A small change in the loop moves everything, so measure the real loop before trusting them.

## Assertions
- [ ] Each RFI pin stays at or below 3 Vpp (AN5276). A Q of 50 at 0.80 uH calculates to 3.4 Vpp, so measure it.
- [ ] VDD_AM has only C33 while active wave shaping is used.
- [ ] VDD_RF and VDD_DR stay joined.
- [ ] Tuning is done with the 125 kHz coil fitted.
