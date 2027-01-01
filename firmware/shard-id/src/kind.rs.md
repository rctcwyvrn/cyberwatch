---
name: Kind
---

What a shard is. The watch picks its driver by this.

```rust-sig
pub enum Kind { TextBadge, OledPair, Rfid, Other(u16) }
impl From<u16> for Kind
impl From<Kind> for u16
```

```ensures
1 is text-badge, 2 is oled-pair, 3 is rfid
every number converts to a Kind and back unchanged
```

## Implementation
A number without a driver becomes `Other`, so an unknown but valid shard is still named on the screen. Add new kinds here and in
the plan, and never reuse a number.
