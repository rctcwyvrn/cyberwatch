# link/lib.rs

## Function
Front of the `link` crate: the messages between watch and phone.

## Interface
`messages` (generated), `encode`, `decode_request`, `Splitter`, `Joiner`, `PROTOCOL_VERSION`, `MAX_MESSAGE`.

## Implementation
`no_std` and without allocation. The generated code is not in the repo; `build.rs` makes it.

## Assertions
- [ ] No dependency on ESP-IDF or on a radio.
- [ ] `PROTOCOL_VERSION` goes up only when an old app or watch would do something wrong.
