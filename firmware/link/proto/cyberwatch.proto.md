# cyberwatch.proto

## Function
The one definition of every message, for the watch (Rust) and the app (Kotlin).

## Interface
`Request` goes to the watch; `Reply` and `Event` go to the phone. What each does is in `../../message-plan.md`.

## Implementation
- In `Settings` every field is `optional`, so "set to 0" and "do not change" differ.
- The shard's kind is a plain number, so a new shard needs no new protocol.

## Assertions
- [ ] Field numbers are never reused; removed ones are marked `reserved`.
- [ ] Every enum has 0 for "unknown".
- [ ] `SlotState` and `Refusal` cover every case of `State` and `Refusal` in `slot-logic`.
