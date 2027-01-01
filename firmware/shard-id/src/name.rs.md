---
name: Name
---

The shard's name as shown on the watch and the phone.

```rust-sig
pub struct Name([u8; 16])
pub fn new(text: &str) -> Option<Name>
pub fn from_bytes(bytes: [u8; 16]) -> Option<Name>
pub fn as_str(&self) -> &str
```

```ensures
1 to 16 printable ASCII characters, then only zeros
```

```test
("x") => Some
("") => None
("seventeen letters") => None
```

## Implementation
Limited to ASCII, so the watch's small fonts can show every name.
