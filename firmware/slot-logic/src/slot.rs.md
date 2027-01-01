---
name: Slot
---

The five slots and the limits of their power switches.

```rust-sig
pub enum Slot { Full, Small1, Small2, Small3, Small4 }
pub const fn guaranteed_ma(self) -> u16
pub const fn nominal_ma(self) -> u16
```

```ensures
guaranteed_ma is 382 for the full slot, 219 for a small one
nominal_ma is 425 and 250
```

## Implementation
The numbers come from `power.kicad_sch.md` and `small_slot.kicad_sch.md`. If R11 or R115 changes there, change them here too.
