# slot.kicad_sch

## Function
Slot contacts, the ID chip the watch reads, and where power enters.

## Interface
- J1 contacts: 1 SCL, 2 CS, 3 MOSI, 4 3.3 V, 5 SCK, 6 GND, 7 MISO, 8 SDA.
- Global labels: `HOST_CS_N`, `HOST_MOSI`, `HOST_SCK`, `HOST_MISO`.
- U1 is at I2C address 0x50. TP3 to GND allows writing.

## Implementation
- Pull-ups are on the watch, so there are none here. R1 (33 ohm) softens the edges of the one signal this shard sends.

## Assertions
- [ ] Nothing here uses I2C address 0x15, 0x20, 0x36, 0x52, 0x68 or 0x70; the watch has them.
- [ ] U1's write-protect pin is pulled high.
- [ ] Total draw stays under 382 mA, the least the slot guarantees.
