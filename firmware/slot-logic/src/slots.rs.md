---
name: Slots
---

The state of each slot and the decision after each event.

```rust-sig
pub enum State { Empty, Identifying, Running, Refused(Refusal), SwitchedOff, Fault }
pub enum Action { Nothing, SwitchOn, SwitchOff }
pub fn card_in(&mut self, slot: Slot) -> Action
pub fn card_out(&mut self, slot: Slot) -> Action
pub fn identified(&mut self, slot: Slot, found: Found) -> Action
pub fn fault(&mut self, slot: Slot) -> Action
pub fn switch_off(&mut self, slot: Slot) -> Action
pub fn retry(&mut self, slot: Slot) -> Action
```

```requires
the caller carries out every returned Action before the next event
```

```ensures
SwitchOn and SwitchOff always alternate for a slot
a slot without power counts 0 mA
a late answer about a card that has left changes nothing
```

## Implementation
- While a card is identified it counts as 100 mA, not as the slot's maximum. Otherwise four LED shards and the OLED shard, 734 mA in
  all, could never all start.
- A shard may not state more than its slot is sure to deliver (382 or 219 mA). Anything unknown counts as 425 or 250 mA.
- A refused shard is not tried again by itself when power becomes free; the user retries it.
- One test plays 200,000 random events against a model of the switches.
