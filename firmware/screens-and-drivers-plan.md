# Screens and drivers: plan for step 5 (approved 2027-01-01)

Everything that can be written and tested before a watch exists: the screens as pictures on a computer, and the drivers against a pretend
bus. What only hardware can show is listed at the end.

## Which way up the screen is
The watch hangs from its top edge with the screen facing out. People opposite see it upright. The wearer lifts the lower edge to look at it,
and then sees it **upside down**. So the picture has to turn with the situation:

| Situation | Picture | Shows |
|---|---|---|
| Hanging | upright for others | dark, or a badge screen with the watch's name |
| Lifted | turned by 180 degrees, upright for the wearer | clock, menus, warnings |

The motion sensor can tell the two apart by where "down" is. Touch positions turn with the picture. The
buttons stay on the wearer's right, beside the screen, but their order turns too: SW1 is the top one while the watch hangs, and the
lowest one in the picture when it is lifted. The angles at which it switches are guesses until someone wears it.

## Screens, first version
240 x 280 pixels with round corners, so nothing important goes in the corners.

| Screen | Contents |
|---|---|
| Clock | Time, date, battery, a mark when the phone is connected, five small slot marks |
| Slots | The five slots with shard name and state, and the power used of 800 mA |
| One slot | Name, state, current, reason if refused; switch on or off, try again |
| Settings | Brightness, screen time, 24-hour clock |
| Pairing | The six-digit code, large. Comes up by itself and covers the rest |
| Message | Shard refused, fault, battery low |
| Badge | The watch's name, for others to read |

Control, as seen when lifted: top button (SW3) **up**, middle (SW2) **down**, lowest (SW1) **select** and, held, **back**. Touch does the same
by tapping, but nothing may need it. Holding SW1 while pressing reset puts the chip into download mode; that is fixed by the hardware.

## New crates
Both are `no_std` and tested on a computer.

| Crate | Contents | Tested by |
|---|---|---|
| `screens` | What each screen shows, which one is open, and what a button does. Draws with `embedded-graphics` | pictures written to PNG files and compared with approved ones |
| `drivers` | One file per chip, on the `embedded-hal` traits | a pretend bus that checks every byte against the datasheet |

`watch` then connects them to pins and runs the threads from `firmware-plan.md`.

### Drivers
| Chip | Job | Source |
|---|---|---|
| ST7789V2 | Display | crate `mipidsi` 0.10 |
| Touch, 0x15 | Position | own, small. It does not answer while asleep, which is no fault |
| MAX17048, 0x36 | Battery | own, small |
| RV-3028, 0x52 | Time; switch its output signal off | own, small; no crate found |
| BMI270, 0x68 | Where "down" is; later steps | crate `bmi2` 0.1.2 to try first. The chip needs an 8 KB file from Bosch at every start |
| TCA9535, 0x20 | Slot power, separation, cards | own, because the order of writes matters for safety |
| TCA9548A, 0x70 | I2C branch of a small slot | own, one register |
| ID chip, 0x50 | Shard ID | own, with `shard-id` |
| IS31FL3731, 0x74 | `text-badge` | own; the crate found has hardly any users |
| PCA9536, 0x41, and two OLEDs | `oled-pair` | own. The order of 3.3 V and booster matters |

Own drivers because each needs only a few registers, and the datasheet is checked either way. Their cost is that every mistake is ours, so each
test names the datasheet page. Versions read on crates.io on 2027-01-01.

### Drawing
- The screen is drawn in 7 strips of 240 x 40 pixels, 19 KB of RAM instead of 134 KB. Only strips that changed are sent.
- A full picture takes about 27 ms at 40 MHz (calculated). That speed is untested with our cable.
- Fonts from `u8g2-fonts`. Each font has its own licence, so the ones used are listed with theirs.

## Order, with a review after each part
1. **Screens** as PNG pictures: you choose the look before anything depends on it.
   Drawn 2027-01-01, see `screens/overview.png`; waiting for review.
2. **Slot drivers:** TCA9535, TCA9548A, ID chip, and the switching order joined with `slot-logic`. The pretend bus proves that signals are
   always separated before power is cut.
3. **Display, touch, battery, clock, motion.**
4. **Shards:** `text-badge` and `oled-pair`, with the text from `ShowText`.
5. **Threads in `watch`,** replacing the made-up watch piece by piece. A build for a bare development board keeps what is missing made up.

## Only hardware can show
- Whether colours, picture offset and turning are right on the real display, and at what speed.
- Touch, motion angles, sleep current, and everything electrical in the slots.
- The display can be tried on the development board with the loose Waveshare module. GPIO33 to 37 are free there only if the board has no
  8-line extra RAM (an `R8` module uses them), otherwise the test needs other pins.

## Left out
Sleep and waking, SD cards, infrared, steps, RFID and Wi-Fi. Sleep comes with the real watch, where its current can be measured.
