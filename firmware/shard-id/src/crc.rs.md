---
name: crc16
---

Checksum of the shard ID, so that a damaged chip or a half-finished write is noticed.

```rust-sig
pub fn crc16(bytes: &[u8]) -> u16
```

```ensures
CRC-16/CCITT-FALSE: polynomial 0x1021, start 0xFFFF, nothing reflected
```

```test
(b"123456789") => 0x29B1
```

## Implementation
Bit by bit, without a table: it runs on 30 bytes when a card is inserted. Never change the variant, because written chips depend on it.
