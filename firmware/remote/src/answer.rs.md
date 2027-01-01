---
name: answer
---

Checks one request, carries it out on the watch, and gives the reply.

```rust-sig
pub fn answer(request: &Request, watch: &mut impl Watch) -> Reply
```

```ensures
the reply has the request's number and always a body
after an error reply the watch is unchanged
repeating a request is safe: the second answer is no error
```

| Request | Refused when |
|---|---|
| `SetTime` | before 2027, or offset outside -12 to +14 hours: bad value |
| `SetSettings` | a value is not allowed: bad value; storing failed: internal |
| `SetSlotPower` | unknown slot: bad value; empty slot: wrong slot state |
| `ShowText`, `ClearText` | nothing running there: wrong slot state; shard shows no text: not supported |
| `ShowText` | wrong screen for the shard, blank or control characters, speed over 200, brightness over 100: bad value |

```test
(SetSlotPower off, twice) => Ok, Ok
(ShowText Left on a text-badge) => bad value
(a request this firmware does not know) => unknown request
```

## Implementation
- `oled-pair` needs `Left` or `Right`. `text-badge` has one screen and needs the field left out.
- Switching on a refused or faulty slot tries it again, as the watch's own retry will.
