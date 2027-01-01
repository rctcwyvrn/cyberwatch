# oled-pair.kicad_sch

## Function
A full-slot shard with two 72 x 40 white OLEDs side by side. Together they show a whole 44 x 11 Badge Magic picture at
three times its size. The displays (buydisplay ER-OLED0.42-2W) are plugged in by hand after assembly.

## Interface
- SPI, write only: SCK and MOSI go to both displays. The slot's CS selects the left one. The slot's MISO contact is an
  output of the watch here: it is D/C for both displays.
- I2C: U1 PCA9536 at 0x41, U2 ID EEPROM at 0x50 (writable, WP to GND). Pull-ups are on the watch.
- U1: IO0 resets both displays (low = reset), IO1 selects the right one (low = selected), IO2 turns on the booster, IO3 free.
- J2 is the left display and J3 the right, seen from the front.

## Implementation
- The displays' own pump wants 3.5 to 4.2 V and the slot gives 3.3 V, so U3 makes 3.9 V: 0.595 V x (1 + 560k / 100k).
- Each display's supply takes 25 mA at most, so the pair needs about 70 mA from the slot at 85 % converter efficiency.
- U1 starts with all pins as inputs. R3 to R6 then hold the booster off, the displays in reset and both unselected.
- Capacitor values come from the maker's circuit for a similar panel; this panel's datasheet gives none.
- The connector is numbered from its own pad 1, so pad n carries display pin 17 - n.

## Assertions
- [ ] Display pin 1 is on the left, seen from the front with the cable down. Folding the cable under keeps it on the left.
- [ ] Turn on 3.3 V before the booster, and turn the booster off first. The displays must not be driven the other way round.
- [ ] VBAT stays between 3.5 and 4.2 V.
- [ ] No address clashes with the watch: 0x15, 0x20, 0x36, 0x52, 0x68, 0x70.
