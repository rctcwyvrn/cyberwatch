---
name: Splitter
---

A Bluetooth packet is often smaller than a message, so the message is cut into numbered pieces.

```rust-sig
pub fn new(message: &[u8]) -> Splitter
pub fn next(&mut self, packet: &mut [u8]) -> Option<&[u8]>
```

```requires
packet holds at least 5 bytes
the message is at most MAX_MESSAGE bytes
```

```ensures
the first byte of a packet is bit 7 "last piece" and bits 0 to 6 the counter from 0
an empty message gives one packet
```

## Implementation
The caller passes a buffer as long as the connection's packet size, which the phone may change at connection time.
