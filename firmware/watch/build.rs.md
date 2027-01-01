# build.rs

## Function
Passes ESP-IDF's linker arguments and settings to the `watch` crate.

## Interface
Run by Cargo.

## Implementation
One call into `embuild`. The ESP-IDF build itself happens in `esp-idf-sys`.

## Assertions
- [ ] Only `watch` needs this; the other crates stay free of ESP-IDF.
