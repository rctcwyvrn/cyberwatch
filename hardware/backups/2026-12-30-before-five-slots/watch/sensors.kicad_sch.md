# sensors.kicad_sch

## Function
The motion sensor (wrist raise, steps, taps) and the clock that keeps time and
wakes the watch while the MCU sleeps.

## Interface
- Both are on `I2C_SDA` / `I2C_SCL`: U9 BMI270 at 0x68, U10 RV-3028-C7 at 0x52.
- `MOTION_INT` (GPIO18): polarity is set by firmware.
- `RTC_INT_N` (GPIO21): open drain, active low, pulled up by R33.

## Implementation
- U9 uses KiCad's BMI160 symbol and footprint. All 14 pins match Table 22 of the
  BMI270 datasheet, and the pads match its landing pattern (section 8.3) with
  0.2mm more length on the outside.
- U9 SDO to ground selects address 0x68. CSB to 3.3V keeps it in I2C mode.
- U10 VBACKUP goes to ground through 10k and EVI goes to ground, as its manual
  requires when unused. #FLG04 tells ERC that VBACKUP is tied off on purpose.
- There is no backup cell, so time is lost if the battery is unplugged or runs
  flat. Firmware resets it over Wi-Fi or USB.
- ERC warns that U9 SDO is tied to a power net. That is the address strap.

## Assertions
- [ ] No two parts share an I2C address (0x15 touch, 0x36 gauge, 0x52, 0x68).
- [ ] C16 and C17 sit at U9 pins 5 and 8, and C18 at U10 pin 7.
- [ ] U9 ASDx and ASCx are never tied to ground.
- [ ] Firmware disables U10 CLKOUT, which is on by default and wastes power.
