---
name: SpiTurn
---

The full slot and the small slots share one SPI controller, and the small slots share their wires.

```rust-sig
pub fn take(&mut self, slot: Slot) -> bool
pub fn release(&mut self, slot: Slot)
pub fn holder(&self) -> Option<Slot>
```

```ensures
at most one slot holds the turn
only the holder can release it
```

```test
(take Full, take Small1) => false
```

## Implementation
It only keeps the books. The caller lowers a small slot's `OE_N` after taking the turn and raises it before releasing.
