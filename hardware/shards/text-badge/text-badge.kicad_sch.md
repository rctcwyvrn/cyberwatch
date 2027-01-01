# text-badge.kicad_sch

## Function
A small-slot shard that shows scrolling text on 16 x 9 red lights. Meant to work with the Badge Magic phone app, with the
watch acting as the badge.

## Interface
- Uses only 3.3 V, GND, SDA and SCL of the slot. The SPI contacts are not connected.
- I2C: U1 IS31FL3731 at 0x74 (AD to GND), U2 ID EEPROM at 0x50 (writable, WP to GND). Pull-ups are on the watch.
- Light in row r (1 to 9, top first) and column c (1 to 16) is D((r - 1) x 16 + c). Columns 1 to 8 are matrix A, 9 to 16
  matrix B, in the order of the datasheet's figure 8 and register table 7.

## Implementation
- The app sends 11-row pictures. Nine rows show every letter and digit of its font fully except g, j, p, q, y and Q,
  which lose the bottom row (checked 2026-12-31 against the app's character table).
- R1 56k gives about 1.2 mA average per light, 166 mA with all on. The datasheet's 20k would need 460 mA.
- Red only: U1 needs up to 0.8 V for itself, which leaves about 2.5 V of the 3.3 V.
- U1's audio input is not used; C3 and C4 follow the datasheet's typical circuit.

## Assertions
- [ ] Rows are cathodes (pad 1) and columns are anodes (pad 2).
- [ ] Every ordered pair of lines within CA1-CA9, and within CB1-CB9, has exactly one light.
- [ ] R1 stays at 47k or more, or all lights on can pass the slot's 219 mA worst-case limit.
- [ ] No address clashes with the watch: 0x15, 0x20, 0x36, 0x52, 0x68, 0x70.
