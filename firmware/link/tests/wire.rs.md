# link/tests/wire.rs

## Function
Checks our bytes against `protoc`, which stands in for the phone.

## Interface
`cargo test`.

## Implementation
- Each message is encoded by `protoc` from text and by us; the bytes must be equal.
- 300,000 random and damaged inputs must not crash the decoder.

## Assertions
- [ ] Every kind of request appears in `requests()`.
