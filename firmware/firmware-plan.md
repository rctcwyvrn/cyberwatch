# Watch firmware: plan (approved 2027-01-01)

Runs the watch: time, screen, buttons, battery, the five slots, and the Bluetooth link to the phone.
Decided 2027-01-01: **ESP-IDF, written in Rust**.

## Base
| Piece | Choice | Why |
|---|---|---|
| System | ESP-IDF 5.5.x, used through Rust's standard library | Mature sleep, Bluetooth and Wi-Fi; not yet 6.x, because its drivers are still moving |
| Rust crates | `esp-idf-svc` 0.54, `esp-idf-hal` 0.48 | Current releases, made for each other |
| Bluetooth | `esp32-nimble` 0.14 | Needs `esp-idf-svc` 0.54 and Rust 1.95 or newer |
| Compiler | Espressif's Rust fork, 1.100.0.0 | The ESP32-S3's processor (Xtensa) is not in normal Rust |
| Drawing | `embedded-graphics` with `mipidsi` 0.10 | Supports the display's ST7789 family |

Versions read from crates.io and GitHub on 2027-01-01. Step 1 confirmed that this set builds together, with ESP-IDF 5.5.5: the version
`esp-idf-sys` 0.39 uses by default.

**The cost of this choice:** the `esp-idf-*` crates are kept up by volunteers. Espressif's paid Rust work goes into `esp-hal`, which
runs without ESP-IDF. Its radio crate was still a release candidate (1.0.0-rc.0) with an open sleep bug on this chip. If a wrapper
is missing, we call ESP-IDF's C functions directly.

## Limits that shape the code
- **Three SPI users, two SPI controllers.** The display keeps SPI2. The full slot and the small slots take turns on SPI3, whose
  pins are switched between them. So a full-slot shard and a small-slot shard never transfer at the same moment.
- **Two I2C controllers, both used:** one for the watch's own parts and the small slots' branches, one for the full slot.
- **512 KB of RAM and no extra memory chip.** A full screen image takes 134 KB, so the screen is drawn in strips. Bluetooth runs
  always; Wi-Fi starts only for a large transfer and stops afterwards.
- **Sleep with Bluetooth connected costs about 3.3 mA** for the chip alone, against 0.23 mA with a 32 kHz crystal (Espressif's
  typical figures). The board has no such crystal, and its pins are used by two buttons. On 2000 mAh, 3.3 mA alone would last about
  25 days, so this is acceptable. Real battery life depends mostly on the screen and the shards.
- **The control chip's change signal (GPIO47) cannot wake the watch from deep sleep**, only from light sleep. Buttons, touch, motion,
  clock and the full slot's card switch can wake it from both.

## Layout
A Cargo workspace in `firmware/`. Code that needs no hardware is separate, so its tests run on a computer. Those five crates are
`no_std`, so they would also work with `esp-hal` if we ever switch; only `watch` depends on ESP-IDF.

| Crate | Contents | Tested on |
|---|---|---|
| `shard-id` | Reading and writing the ID format below | computer |
| `slot-logic` | Slot states, power budget, SPI turns: decides, touches no pins | computer |
| `link` | Messages between watch and phone: Protocol Buffers (decided 2027-01-01), one definition for Rust and Kotlin | computer |
| `remote` | What a phone may ask, the answers, and events; works on a `Watch` trait with a made-up watch for tests | computer |
| `screens` | What the watch shows and what its buttons do; draws to pictures on a computer | computer |
| `watch` | Pins, drivers, screens, Bluetooth, start-up | emulator, dev board, watch |

Every file has one purpose and a sidecar. `firmware/shell.nix` holds the pinned tools.

## Who owns what
One thread owns each shared thing; the others send it messages. No driver reaches past its owner.

| Thread | Owns |
|---|---|
| `slots` | Control chip, I2C switch, slot power, SPI3, full-slot pins, shard drivers |
| `screen` | SPI2, display, backlight |
| `sensors` | Fuel gauge, motion, clock, touch |
| `link` | Bluetooth, later Wi-Fi |
| `main` | Buttons, settings, sleep, which screen is shown |

`slots` and `sensors` share the internal I2C bus through a lock. If a shard hangs that bus, `slots` resets the I2C switch with
GPIO39. That resets the touch chip too, so `sensors` sets touch up again afterwards.

## Start-up
1. Full slot: power off, its six signal pins high impedance.
2. Control chip: all four `OE_N` high and all `EN` low first, then make them outputs. This also cleans up after a restart of the
   ESP32 alone, when the chip still holds its old state. Drive the unused P16 and P17. Reset the I2C switch
   (GPIO39) before all this, so that a hung shard cannot block the control chip.
3. Turn off the clock chip's output signal, then start gauge, motion and touch.
4. Display, then Bluetooth.
5. Look for shards, one slot at a time.

## Slots
`empty -> identifying -> running`, or `refused`, `switched off` (by the user) or `fault`.

- **On:** check the power budget, switch on, wait, connect I2C, read the ID. No answer at 0x50: try it as an SD card.
- **Off:** always disconnect first. Small slot: raise `OE_N`, close the I2C branch, then drop power. Full slot: pins high
  impedance, then drop power.
- **Budget:** the shards' stated maximum currents add up to at most 800 mA. An unknown shard counts as its slot's maximum
  (425 or 250 mA), an SD card as 200 mA. A shard that does not fit stays off, and the screen says why.
- **While being identified** a card counts as 100 mA, so **a shard must stay below 100 mA until the watch starts it**. A shard may not
  state more than its slot is sure to deliver: 382 mA in the full slot, 219 mA in a small one.
  Both rules are explained for shard designers in `../hardware/shards/power-rules.md`.
- **Fault:** the small slots share one fault line, so the firmware switches them off one at a time until the line clears. A faulty
  slot stays off until the card is taken out or the user retries.
- **Before deep sleep** every slot is switched off, because the control chip would keep them on.

## Shard ID format, version 1
The first 32 bytes of the chip at 0x50, four of its 8-byte pages. Numbers are little-endian.

| Byte | Field |
|---|---|
| 0-1 | `CW` |
| 2 | Format version, 1 |
| 3 | Flags: bit 0 uses SPI, bit 1 full slot only |
| 4-5 | Kind: 1 `text-badge`, 2 `oled-pair`, 3 `rfid` |
| 6-7 | Board revision |
| 8-9 | Maximum current in mA |
| 10-13 | Serial number |
| 14-29 | Name, ASCII, padded with zeros |
| 30-31 | CRC-16 of bytes 0 to 29 |

The watch writes it with a console command over USB. The RFID shard allows writing only while TP3 is connected to GND.

## First version
- **In:** time and date, battery, brightness, buttons and touch, slots with IDs and faults, text on `text-badge` and `oled-pair`,
  pairing with a code on the screen, status and slot control from the phone, sleep.
- **Later:** RFID shard, infrared, step counting, SD card files, Wi-Fi and updates over the air, sub-GHz and other shards.
- The 8 MB flash is divided now for two copies of the firmware (3 MB each) plus settings and files, so updates can be added later
  without erasing a watch.

## Order of work, with a review after each step
1. **Tools:** `shell.nix`, and an empty program that starts in Espressif's emulator. **Done 2027-01-01**, results below.
2. **`shard-id` and `slot-logic`** with tests on the computer. **Done 2027-01-01.**
3. **Message format** for `link`, see `message-plan.md`. **Done 2027-01-01.**
4. **Bluetooth status service.** Request handling **done 2027-01-01**, with a made-up watch behind it. The radio part is written and compiles
   but has never run: that needs an ESP32-S3 development board.
5. **Drivers and screens**, written against the datasheets; display and sensors can be tried as loose modules.
   Plan: `screens-and-drivers-plan.md`.
6. **On the watch:** the start-up and power-off order is measured before any shard is plugged in.

Steps 1 to 3 need nothing bought.

### To try on the development board (step 4)
1. Pair with nRF Connect on a phone: the code in the serial log is asked for, a wrong code is refused.
2. Before pairing, writing to `request` is refused and nothing is notified.
3. Send `Hello` and `GetStatus`, get replies and the first six events.
4. Disconnect and reconnect without a new code, also after a restart of the board.
5. Stay connected without pairing: disconnected after 60 seconds.
6. Note free RAM with Bluetooth on, and the unused stack logged when the phone leaves.

## Measured in step 1 (emulator, 2027-01-01)
| | Empty program | With Bluetooth linked in |
|---|---|---|
| Firmware size, of 3 MB | 0.47 MB | 0.75 MB |
| Free RAM at start | 365 KB | about 332 KB (calculated from the sections) |

Bluetooth takes more RAM once it runs. That cannot be measured in the emulator, which has no radio, so it waits for step 4.
The service with its request handling makes the firmware 0.80 MB (built 2027-01-01).

## Risks
1. The first build downloads ESP-IDF, its C compiler and Python packages, which Nix does not pin. It works on NixOS (step 1), but a later
   first build depends on those downloads still being there.
2. RAM with Bluetooth and Wi-Fi running together is unknown until step 4 measures it.
3. Nothing about slots, sleep current or touch is proven until a watch exists.

## To decide later
- Screen design and fonts (step 5).
