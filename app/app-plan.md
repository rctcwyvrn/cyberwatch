# Android app: plan (draft, no code yet)

Goal: use an Android phone as the controller for the watch and its shards.

## Shape
- Native Android app in Kotlin with Jetpack Compose. No account and no internet needed.
- **Bluetooth Low Energy** for finding the watch, control, status and small results.
- **Wi-Fi** only for large transfers such as captures and firmware files, started over Bluetooth.

## Bluetooth services
| Service | Contents |
|---|---|
| Watch | Battery, time, screen, buttons, settings |
| Shard | ID and version from the shard's EEPROM, power on/off, current limit fault |
| Commands | Numbered requests and replies, with progress and cancel |
| Files | Small captures and card dumps, resumable |

## Screens
1. Pair and connect. 2. Watch status and settings. 3. Remote control of the watch screen.
4. Shard page, chosen by the shard's ID. 5. Saved captures and card dumps.

## Safety
- Pairing uses a code shown on the watch, and the link is encrypted.
- Voltage output and card emulation need a clear on-screen confirmation, and stop if the phone disconnects.

## Order of work
1. Message format, written once and used by both sides. 2. Watch firmware that answers status requests, tested on an
ESP32-S3 development board before the watch arrives. 3. App with screens 1 to 3. 4. Shard pages.

## To decide
- The oldest Android version, how files are named and exported.
- Decided 2027-01-01: the firmware is ESP-IDF in Rust, see `../firmware/firmware-plan.md`.
