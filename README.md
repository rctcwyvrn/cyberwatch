# cyberwatch

A small computer worn on a neck lanyard, with five slots for expansion boards called **shards**. Shards plug into
microSD sockets, so an ordinary SD card fits too. Inspired by the original
[Cyberwatch](https://cyberwatch.codeberg.page/), with a new circuit, board and case.

![Renders of the watch and its case](hardware/case/out/previews.png)

**Status: design only.** Nothing has been ordered, printed or tested yet. The firmware has only run in an emulator, and there is no app code.

## The watch

- ESP32-S3 with Wi-Fi and Bluetooth Low Energy
- 1.69" colour touch display (Waveshare module, 240 x 280)
- One full slot and four small slots
- Motion sensor, clock, infrared receiver and transmitter, three buttons
- USB-C charging, battery of about 2000 mAh
- 62 x 78 mm board in a 3D-printed case of about 68 x 85 x 23 mm
- Designed for assembly by JLCPCB, so the small parts need no hand soldering

## Shards

| Shard | Slot | What it does | State |
|---|---|---|---|
| `text-badge` | small | Scrolling text on 144 red LEDs | board and cap designed |
| `oled-pair` | full | Two small OLED displays | board and cap designed |
| `rfid` | full | Reads, writes and emulates 13.56 MHz and 125 kHz cards | board and cap designed |
| `fit-test` | full | Bare board that shows which thickness fits the slot | ready to order |

Use the RFID shard only with cards and readers you own or have permission to test.

## What is where

- `hardware/watch/`: main board (KiCad 10)
- `hardware/shards/`: expansion boards
- `hardware/lib/`: shared KiCad symbols and footprints
- `hardware/case/`: case scripts (FreeCAD), with printable files in `out/`
- `hardware/orders/`: JLCPCB files; read [`order-notes.md`](hardware/orders/order-notes.md) before ordering
- `app/`: plan for the Android app

Most source files have a `.md` file beside them that explains the design. To work on the project, start with
[`CLAUDE.md`](CLAUDE.md).
