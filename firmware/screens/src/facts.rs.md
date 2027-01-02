# facts.rs

## Function
Everything a screen may show.

## Interface
The struct `Facts`, filled in by the watch. `slot(slot)` looks one slot up.

## Implementation
Battery, slots and settings are the types the phone link uses too, so both always show the same.

## Assertions
- [ ] `slots` is in the order of `Slot::ALL`.
