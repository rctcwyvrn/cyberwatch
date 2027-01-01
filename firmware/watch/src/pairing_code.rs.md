---
name: pairing_code::new
---

A random six-digit code for pairing.

```rust-sig
pub fn new() -> u32
```

```requires
the radio is on; otherwise the chip's numbers are not truly random
```

```ensures
0 to 999999, each equally likely
```

## Implementation
A new code for every attempt, because a fixed one would be the same as none after the first time someone sees it. Shown with leading zeros.
