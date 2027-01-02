# slot-logic/lib.rs

## Function
Front of the `slot-logic` crate.

## Interface
Exports the slot decisions: `Slots`, `Budget`, `TOTAL_MA`, `FaultSearch`, `SpiTurn`, `ON`, `OFF`.

## Implementation
`no_std`, so it builds for the computer, for ESP-IDF and for `esp-hal`.

## Assertions
- [ ] No dependency on ESP-IDF or on hardware.
