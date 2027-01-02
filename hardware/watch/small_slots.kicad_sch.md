# small_slots.kicad_sch

## Function
Holds the four small slots, the two chips that control them, and the watch's infrared receiver and transmitter.

## Interface
- On the watch I2C bus: U11 TCA9548A at 0x70, U12 TCA9535 at 0x20.
- U11 channels 0 to 3 are the I2C branches of slots 1 to 4.
- U12: P00 to P03 `EN` 1 to 4, P04 to P07 `OE_N` 1 to 4, P10 to P13 `DET_N` 1 to 4, P14 `SMALL_FAULT_N` (all four
  slots together), P15 `SHARD_FAULT_N` (full slot), P16 and P17 unused.
- To the MCU: `EXP_INT_N` (GPIO47), low when any U12 input changes. `IR_RX` (GPIO41), low while 38 kHz light arrives.
- From the MCU: `IR_TX` (GPIO26), high lights D1. `TOUCH_RST_N` (GPIO39), low resets U11 and the touch chip together.

## Implementation
- U12's pins are inputs at power-up, so the resistors on each slot sheet hold every slot off.
- U12 has no reset pin. If only the MCU restarts, slots keep their last state until the firmware sets U12 up again.
- GPIO39 resets U11 if a shard hangs an I2C branch: all branches close and the watch's bus is free again. It has to come straight from
  the MCU, because a hung branch blocks U12 as well (changed 2027-01-02, it was U12's P17). R38 pulls it up, so U11 works before the
  firmware runs.
- D1 runs at about 60 mA through R35 33R. That is below its 65 mA continuous rating, so a firmware fault cannot
  burn it out. Its beam is narrow (20 degrees).
- U13 is a TSOP75238TR. The `TR` version is taped for side view, so it looks along the board, out of the same edge as
  D1. The `TT` version would look straight up, at the wearer's chest. Its pins are 1 and 4 GND, 2 supply, 3 output.
- R37 and C19 filter U13's supply, which its datasheet recommends when the supply has ripple.
- D1's footprint is `LED_Everlight_IR26-61C_SideView`: pad 1 is the cathode, which is the symbol's K pin.

## Assertions
- [ ] No shard uses I2C address 0x15, 0x20, 0x36, 0x52, 0x68 or 0x70.
- [ ] Firmware drives P16 and P17 as outputs, because an unconnected input floats.
- [ ] U11's reset never depends on a chip on the I2C bus.
- [ ] D1 and U13 look out of the same board edge and have a clear window in the case.
- [ ] U13 is ordered as `TR`, never `TT`.
- [ ] R35 keeps D1 at or below 65 mA.
