# sdkconfig.defaults

## Function
ESP-IDF settings that differ from its defaults.

## Interface
Read by `esp-idf-sys` through `ESP_IDF_SDKCONFIG_DEFAULTS` in `.cargo/config.toml`.

## Implementation
- Bluetooth uses NimBLE, because `esp32-nimble` needs it and it takes less memory than the other stack.
- Power management is built in but does nothing until the firmware turns on sleep.
- The main thread gets 8000 bytes of stack, because Rust's start-up needs more than ESP-IDF's default.

## Assertions
- [ ] No PSRAM setting: the module has none, and GPIO33 to 37 drive the display.
