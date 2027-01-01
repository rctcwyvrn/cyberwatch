# power.kicad_sch

## Function
Takes USB-C or battery power and makes the watch's 3.3V rail, plus a separate
switched 3.3V rail for the full shard slot. The small slots have their own switches. A faulty shard should
trip its own switch rather than reset the watch.

## Interface
- Rails: `VBUS`, `GND`, `+3V3`, `+3V3_SHARD` (global). `VSYS` and `VBAT` are local.
- USB data: `USB_DP`, `USB_DM`.
- To the MCU: `CHG_STAT1` (GPIO42), `CHG_STAT2` (GPIO48), `SHARD_FAULT_N` (through U12 on the small slots sheet).
- From the MCU: `SHARD_EN` (GPIO40), active high.
- Fuel gauge on `I2C_SDA` / `I2C_SCL`. Bus pull-ups belong on the MCU sheet.
- J2 (JST-PH 2.0mm) pin 1 is battery positive, pin 2 is negative.

## Implementation
- U2 BQ25185: R3 13k selects 4.2V and a 1.05A input limit (datasheet Table 6-1).
  R4 390R sets charge current to 300/390 = 770mA (about 810mA worst case), for a cell of about 2000mAh.
  U2 is a linear charger: at 770mA it turns about 1W into heat and slows itself down at 100C. R5 10k disables battery
  temperature sensing, as the datasheet specifies when no thermistor is fitted.
- U3 TPS63802: R8/R9 give 0.5V x (1 + 511/91) = 3.31V. MODE is low for power save.
- U4 TPS2553: R11 61.9k gives about 382 / 425 / 476 mA (min / nominal / max)
  from the datasheet equations. R10 keeps the shard off while the MCU resets.
- J2 is a JST-PH compatible part (C3029440). Its pads match KiCad's
  S2B-PH-SM4-TB footprint to within 0.1mm.
- C1, C2 and C4 are 25V 0805 parts because ceramic capacitance drops under bias.

## Assertions
- [ ] R4 charge current does not exceed the fitted battery's rated charge current.
- [ ] R3 matches the battery chemistry (4.2V cells only).
- [ ] `SHARD_EN` has a pull-down, so the shard is unpowered at reset.
- [ ] Shard pull-ups go to `+3V3_SHARD`, never `+3V3`, or an unpowered shard is
      fed through its signal pins.
- [ ] CC1 and CC2 each have their own 5.1k resistor.
- [ ] J2 has no reverse-polarity protection; battery polarity is checked by hand.
