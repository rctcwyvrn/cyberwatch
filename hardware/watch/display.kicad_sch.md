# display.kicad_sch

## Function
Connects the Waveshare 1.69" Touch LCD Module (240x280, ST7789V2 plus touch).

## Interface
- J3, JST GH 12-pin: 1 +3V3, 2 GND, 3 MOSI, 4 CLK, 5 CS, 6 DC, 7 RST, 8 BL,
  9 SDA, 10 SCL, 11 touch RST, 12 touch INT. This is the order of connector P1
  in Waveshare's schematic.
- Signals come from the MCU sheet. Touch shares the internal I2C bus, and its reset line also
  resets the I2C switch U11.

## Implementation
- The cable must have GH plugs on both ends and connect pin 1 to pin 1. The one
  supplied with the module ends in loose 2.54mm sockets and does not fit.
- The module has its own regulator, level shifter and backlight transistor, so
  J3 needs only power and logic signals.
- `LCD_BL` is active high and can be PWMed. The module's divider keeps the
  backlight off when the pin is undriven, so it stays dark during reset.
- R19/R20 damp the two fast lines into the cable. Place them next to the MCU.

## Assertions
- [ ] J3 pin order matches Waveshare's P1, given a pin 1 to pin 1 cable.
- [ ] J3 is powered from the same 3.3V rail as the MCU's I/O.
- [ ] C12 and C13 sit next to J3.
