# small_slot.kicad_sch

## Function
One small shard slot. `small_slots.kicad_sch` uses this sheet four times, so an edit here changes all four slots.

## Interface
- Sheet pins: `EN` (power on, high), `OE_N` (join the shared SPI, low), `DET_N` (low when a card is in), `SDA`, `SCL`.
- Shared by all four: `SMALL_SCK`, `SMALL_MOSI`, `SMALL_MISO`, `SMALL_CS_N`, `SMALL_FAULT_N` (open drain).
- Socket contacts are the same as the full slot: DAT3 = CS, CMD = MOSI, CLK = SCK, DAT0 = MISO, DAT1 = SDA, DAT2 = SCL.
- A shard gets 3.3 V at about 250 mA (219 / 249 / 284 mA min / nominal / max, from the TPS2553 equations).

## Implementation
- Part numbers below are slot 1's. KiCad gives the other three slots their own numbers.
- U101 SN74CBTLV3125 is a plain switch, not a buffer: any 3.3 V signal can pass either way, so the firmware can also
  use these four lines as UART or GPIO while the slot is selected.
- U101 is powered from `+3V3`, so it stays off and isolates the shard while the slot has no power.
- R115 107k sets the current limit. R113 and R114 keep the slot off until U12 drives it.
- U103/U104 clamp static on every contact that leaves the watch.

## Assertions
- [ ] Every pull-up on a `SLOT_*` line goes to `SLOT_3V3`, never `+3V3`.
- [ ] `SLOT_*`, `SW_*` and `SLOT_3V3` stay local labels. A global label would short the four slots together.
- [ ] At most one slot has `OE_N` low at a time.
- [ ] Firmware raises `OE_N` and closes the I2C branch before dropping `EN`.
- [ ] U103 and U104 sit between the socket and the 33R resistors.
