---
name: Changes
---

Finds what the phone has not been told yet.

```rust-sig
pub fn next(&mut self, watch: &impl Watch) -> Option<Event>
```

```requires
a new `Changes` for every connection, and after an event could not be sent
```

```ensures
a new `Changes` reports all five slots and the status once
a slot event for each slot whose state or shard changed
a status event when the battery percentage or charging state changed, not for the voltage alone
```

```test
(new, then nothing changes) => 6 events, then none
```

## Implementation
It compares instead of being told, so no part of the watch has to remember to report. Changes between two looks are merged: the phone
gets the latest state, not every step.
