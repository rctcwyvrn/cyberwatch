# fit-test.kicad_sch

## Function
Connects each contact of the microSD tongue to its own test point.

## Interface
- J1 pins 1 to 8 go to TP1 to TP8 in order.

## Implementation
- Signal names follow the watch's SPI and I2C use of the slot, not SD names.

## Assertions
- Pin meanings match J4 in `hardware/watch/shard_slot.kicad_sch`.
- No two contacts are joined.
