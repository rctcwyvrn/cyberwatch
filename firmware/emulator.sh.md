# emulator.sh

## Function
Builds the firmware without its radio, starts it in Espressif's emulator, and says whether it got ready.

## Interface
`./emulator.sh [seconds]` inside `fw-env`. Prints the serial output. Exit code 0 only if the line
`cyberwatch ready` appears in time and nothing panicked before it.

## Implementation
- It leaves the build without radio in `target/`. Run `cargo build --release` in `watch/` again before putting firmware on a board.
- Uses the bootloader from this build and our own partition table, as on the watch.
- Gives the emulated chip an eFuse image that says it has its factory calibration, as real ones do. With blank eFuses, ESP-IDF
  calibrates the analog converter before `main` and waits forever, because the emulator has no such converter.
- The emulator has no radio, USB, or any chip outside the ESP32-S3, so a pass says nothing about those. Starting Bluetooth there stops the program (tried 2027-01-01).

## Assertions
- [ ] A panic or a crash before the ready line gives exit code 1.
- [ ] No emulator is left running afterwards.
