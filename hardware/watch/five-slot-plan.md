# Five-slot watch: circuit plan (approved 2026-12-30; schematic done, board routed and approved, case and caps modelled, order files ready; nothing ordered)

One full slot for wide shards plus four small slots for card-size shards. Replaces the one-slot board, which was
finished on 2026-12-28 and never ordered.

## Slots
| | Full slot | Small slots 1 to 4 |
|---|---|---|
| Shard size | 26 x 14 mm (may widen past the small caps) | 14 x 10 mm |
| Data | own SPI and I2C wires, as now | one shared SPI, one small slot at a time; I2C to each |
| Power at 3.3 V | about 425 mA, as now | about 250 mA each |
| Meant for | RFID: Flipper style, then Proxmark style | sub-GHz, iButton, GPS, sensors, SD card |

All five use the same socket (DM3D-SF) and the same contact order, so an SD card or small shard also works in the
full slot.

## How the small slots work
- **Shared SPI:** GPIO12 clock, 11 MOSI, 13 MISO, 10 chip select.
- **Bus switch per slot** (SN74CBTLV3125PWR): connects one small slot to the shared SPI. It isolates empty,
  unpowered or faulty shards.
- **I2C switch** (TCA9548APWR, address 0x70): one branch per small slot. Every shard's ID chip answers at 0x50, so
  they cannot share one bus.
- **Control chip** (TCA9535PWR, address 0x20): power on, card present and bus switch for each slot, plus one shared
  fault line for the four slots. Change signal on GPIO47. The full slot's fault line moves here and frees GPIO41.
- **Protection per slot:** TPS2553 power switch and two TPD4E05U06 static clamps, as in the full slot.

## Infrared, built in
- Receiver TSOP75238TR (side view, C511498, 771 in stock) on GPIO41, looking out of the top edge. Transmitter LED with a transistor on GPIO26. Both need a window in the case.

## Power
- Battery about 2000 mAh (chosen 2026-12-30): a 103450 cell, about 10 x 34 x 52 mm, in front of the board below the display (decided 2026-12-31). Charge current rises from 400 mA to about 800 mA.
- The firmware caps all shards together at about 800 mA.
- The 3.3 V converter stays.

## Cost and stock (JLCPCB, 2026-12-30)
- About $13 more in parts per watch, mostly the four sockets.
- Lowest stock: SN74CBTLV3125PWR (C406866) 1,198; four per watch. TCA9548APWR 13,913; TCA9535PWR 12,781.

## Size
- Board about 62 x 78 mm, case 67.6 x 85.2 x 22.6 mm.
- Still needs JLCPCB Standard assembly and a frame, because one side is under 70 mm.

## To check while drawing
- Charger limits: 800 mA charging needs a higher USB input limit than today's 500 mA.
- Battery, plug J2 and charger can carry the peak current. The 3.3 V converter stays cool enough.
- Bus switches are off, and slots unpowered, at reset. The control chip has no reset pin, so the firmware must set it
  up again after every restart.
- The side sockets are metal and near the antenna: keep them outside the ESP32 module's keep-out.
- Side shards need caps that hold them and do not catch on clothes.

## Rules for shards
- A shard must not use I2C addresses 0x15, 0x20, 0x36, 0x52, 0x68 or 0x70 (the watch's own parts).
- Small shards cannot wake the watch by themselves; the firmware polls them.

## What carries over
Display, sensors, buttons, USB, 3.3 V supply, full slot, shard ID, the fit-test shard. Redone: layout, case, frame and
order files.
