# watch.rs

## Function
What the phone's requests need from the rest of the watch.

## Interface
The trait `Watch` and the types it uses. `SlotView.shard` is known from when the ID was read until the card is taken out.
`store_settings` gives false if the settings could not be kept.

## Implementation
`set_slot_power` has no result. Switching on takes a moment, and its outcome reaches the phone as a `Slot` event.

## Assertions
- [ ] Every method returns quickly, because the phone waits at most 5 seconds and events wait behind it.
- [ ] `set_slot_power(_, false)` follows the power-off order in `firmware-plan.md`.
