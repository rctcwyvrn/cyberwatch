# mcu.kicad_sch

## Function
The ESP32-S3 that runs the watch, with its reset circuit, three buttons, the
pull-ups for the internal I2C bus, and debug pads.

## Interface
- Shard: `SHARD_CLK` 4, `SHARD_CMD` 5, `SHARD_DAT0` 6, `SHARD_DAT3` 7,
  `SHARD_DAT1` 1, `SHARD_DAT2` 2, `SHARD_DET_N` 14, `SHARD_EN` 40
  (numbers are GPIOs).
- Small slots: `SMALL_CS_N` 10, `SMALL_MOSI` 11, `SMALL_SCK` 12, `SMALL_MISO` 13,
  `EXP_INT_N` 47. Infrared: `IR_TX` 26, `IR_RX` 41.
- Display: `LCD_RST_N` 33, `LCD_CS_N` 34, `LCD_MOSI` 35, `LCD_CLK` 36,
  `LCD_DC` 37, `LCD_BL` 38, `TOUCH_INT_N` 17, `TOUCH_RST_N` 39 (also resets the I2C switch U11).
- Internal I2C: `I2C_SDA` 8, `I2C_SCL` 9.
- Sensors: `MOTION_INT` 18, `RTC_INT_N` 21.
- Power: `CHG_STAT1` 42, `CHG_STAT2` 48. USB: `USB_DM` 19, `USB_DP` 20.
- Buttons: SW1 GPIO0 (also BOOT), SW2 GPIO15, SW3 GPIO16, all active low.
  SW4 is reset.
- TP1 to TP4: TXD0, RXD0, GND, 3V3. No spare GPIOs.

## Implementation
- KiCad names U6's footprint `ESP32-S2-MINI-1`. Its pads match Figure 11-1 of
  the ESP32-S3-MINI-1 datasheet v1.7, so it is the right one despite the name.
- R13 10k and C11 1uF are the datasheet's recommended reset delay.
- R17/R18 are 10k because the display module adds its own 4.7k pull-ups to the
  same bus.
- Buttons have external 10k pull-ups, so waking from deep sleep does not depend
  on the internal ones staying powered.

## Assertions
- [ ] GPIO3, 45 and 46 stay unconnected (strapping pins).
- [ ] Nothing but SW1 pulls GPIO0 low at reset, or the watch boots to download mode.
- [ ] `MCU_EN` is never left floating.
- [ ] No copper or parts under the module's antenna area.
