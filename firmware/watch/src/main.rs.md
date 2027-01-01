# main.rs

## Function
Start-up of the watch. So far: log, settings storage, and the phone thread with a made-up watch behind it.

## Interface
With the feature `radio` (default) it starts the Bluetooth service. Without it, it runs the self-check and then logs `cyberwatch ready`, which
`emulator.sh` waits for.

## Implementation
- The made-up watch has a `text-badge` in small slot 1 and an `oled-pair` in the full slot, so a phone has something to control.
- `main` waits for the phone thread. If that ends, its error ends the program, and ESP-IDF's log shows it.
- The phone thread's stack is 24 KB. The self-check used about 14 KB (emulator, 2027-01-01). With 12 KB it ran over the end unnoticed.

## Assertions
- [ ] The ready line is the last step of start-up, never earlier.
- [ ] A quarter of the phone thread's stack stays unused in the self-check.
- [ ] Touches no pins yet. Before it does, the start-up order in `firmware-plan.md` applies.
