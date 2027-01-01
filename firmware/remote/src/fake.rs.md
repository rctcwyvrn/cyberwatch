# fake.rs

## Function
A made-up watch for tests, the emulator and a bare development board.

## Interface
`FakeWatch::default()`, `insert(slot, card)`, `remove(slot)`, `text(slot, screen)`, and the public fields `battery`, `time` and
`storage_works`. `shard(kind, name, max_ma)` makes an ID.

## Implementation
The slots follow the real rules in `slot-logic`, so budgets and refusals are real. Battery, time and cards are invented, settings are lost
at restart, and an ID is read at once.

## Assertions
- [ ] The firmware version ends in `-fake`, so a phone can tell.
- [ ] Not used by the finished watch.
