---
name: ShardId
---

The 32-byte ID record at the start of every shard's memory chip. The layout is set in `firmware-plan.md`.

```rust-sig
pub struct ShardId { kind, revision, max_ma, serial, uses_spi, full_slot_only, name }
pub fn encode(&self) -> Result<[u8; 32], Error>
pub fn decode(bytes: &[u8; 32]) -> Result<ShardId, Error>
pub enum Error { Blank, NotAShard, Version(u8), Checksum, NoCurrent, Name }
```

```ensures
decode(encode(id)) == id
any single changed bit makes decode fail
max_ma is never 0
unknown flag bits are ignored
```

```test
([0xFF; 32]) => Err(Blank)
([0; 32]) => Err(NotAShard)
```

## Implementation
- The version is checked before the checksum, because a later version may keep its checksum elsewhere.
- A current of 0 is refused, because it would slip past the power budget.
- Once shards carry this layout, a change needs a new version number.
