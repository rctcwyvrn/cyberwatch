---
name: Budget
---

Keeps all shards together within 800 mA.

```rust-sig
pub const TOTAL_MA: u16 = 800
pub fn set(&mut self, slot: Slot, ma: u16) -> bool
pub fn clear(&mut self, slot: Slot)
pub fn used(&self) -> u16
```

```ensures
used() <= TOTAL_MA
set replaces the slot's old amount; when it returns false, nothing changed
```

```test
(Full: 800, then Full: 300) => used 300
```

## Implementation
It counts stated maximums, not measured current. The hardware limit per slot stays the real protection.
