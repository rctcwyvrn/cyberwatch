# memory.rs

## Function
Reports free internal RAM, unused stack and the ESP-IDF version.

## Interface
- `internal()` returns `Ram { free, largest }` in bytes. `largest` is the biggest single piece that can be allocated.
- `stack_never_used()` returns how many bytes of the calling thread's stack were never used so far.
- `idf_version()` returns ESP-IDF's version text.

## Implementation
Calls ESP-IDF's C functions directly, because the Rust crates have no wrapper for them.

## Assertions
- [ ] Counts internal RAM only. The module has no other RAM.
