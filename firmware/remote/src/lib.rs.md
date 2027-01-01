# remote/lib.rs

## Function
Front of the `remote` crate: what a phone may ask of the watch, and the answers.

## Interface
- `Watch`: the trait the real watch has to implement. `FakeWatch` and `shard` stand in for it.
- `Session`: one connection, packets in and replies out. `answer`: the same without packets. `Changes`: events.
- `WatchSettings`, `Battery`, `Charging`, `SlotView`, `Screen`, `ShownText`: what passes through `Watch`.

## Implementation
`no_std` and without a radio, so everything a phone can send is tested on a computer.

## Assertions
- [ ] No dependency on ESP-IDF or on hardware.
- [ ] Callers of `Watch` methods have checked every value from the phone.
