# shard-id/lib.rs

## Function
Front of the `shard-id` crate.

## Interface
Exports `ShardId`, `Kind`, `Name`, `Error` and `LEN`. The checksum stays private.

## Implementation
`no_std`, so it builds for the computer, for ESP-IDF and for `esp-hal`.

## Assertions
- [ ] No dependency on ESP-IDF or on hardware.
