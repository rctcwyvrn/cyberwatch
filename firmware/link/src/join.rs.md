---
name: Joiner
---

Puts the pieces of a message back together and notices when one is missing.

```rust-sig
pub fn push(&mut self, packet: &[u8]) -> Result<Option<&[u8]>, JoinError>
pub fn reset(&mut self)
pub enum JoinError { Empty, Order, TooLong }
```

```requires
one Joiner per connection and direction; reset when the phone disconnects
```

```ensures
a lost, doubled or swapped piece never gives a wrong message
after any error, the next complete message is received
```

## Implementation
- Counter 0 always starts a new message and gives up an unfinished one. So a lost last piece costs one message, not two.
- The counter may not wrap, because 127 would be followed by 0. Packets of 5 bytes or more never get there.
