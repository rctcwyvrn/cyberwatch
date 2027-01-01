---
name: convert
---

Turns the watch's own types into message types, and a message's slot into a `Slot`.

```rust-sig
pub fn slot_from(id: SlotId) -> Option<Slot>
pub fn slot_id(slot: Slot) -> SlotId
pub fn slot_status(slot: Slot, view: &SlotView) -> SlotStatus
pub fn status(watch: &impl Watch) -> Status
```

```ensures
slot_from gives None for "unknown" and for numbers from a newer app
the refusal is set only in the state `Refused`
status lists all five slots, in the order of Slot::ALL
```

## Implementation
The matches have no catch-all, so a new state in `slot-logic` does not compile until it has a message value.
