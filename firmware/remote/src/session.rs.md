---
name: Session
---

One phone's connection: packets in, an encoded reply out.

```rust-sig
pub fn packet(&mut self, packet: &[u8], watch: &mut impl Watch) -> Option<Vec<u8, MAX_MESSAGE>>
```

```requires
a new `Session` for every connection, so that half a message from the last phone is not continued
```

```ensures
a reply only after a message's last packet
a complete message that cannot be read gets "bad value", with its number if that was readable
broken or missing packets give no reply, and the next message works
```

## Implementation
The reply is encoded but not split, because packet sizes belong to the radio.
