---
name: encode, decode_request
---

Turns messages into bytes and the phone's bytes into a request.

```rust-sig
pub fn encode(message: &impl Message) -> Vec<u8, MAX_MESSAGE>
pub fn decode_request(bytes: &[u8]) -> Result<Request, BadRequest>
```

```ensures
no input makes decode_request panic
a request of an unknown kind gives the body None, not an error
BadRequest holds the request's number if it was readable, so the phone can be told
```

## Implementation
- The largest possible size of each message is checked while compiling, so `encode` cannot fail.
- Values are not checked here: a slot of 99 or a brightness of 300 % gets through. The code that acts on a request must refuse it.
