---
name: FaultSearch
---

The small slots share one fault line, so the watch finds the faulty one by switching them off in turn.

```rust-sig
pub fn new(has_power: impl Fn(Slot) -> bool) -> FaultSearch
pub fn next(&mut self, line_low: bool) -> Next
pub enum Next { SwitchOff(Slot), Found { faulty, restore }, Stuck, Gone }
```

```requires
after each SwitchOff the caller runs OFF, waits for the line to settle, and calls next with the new reading
```

```ensures
one faulty slot is always found, and only that one stays off
Stuck: the line is low with every small slot off, so no shard is blamed
```

## Implementation
With two faulty shards, the first search finds one. Restoring the others pulls the line low again, and the next search finds the
second. The full slot has its own line and needs no search.
