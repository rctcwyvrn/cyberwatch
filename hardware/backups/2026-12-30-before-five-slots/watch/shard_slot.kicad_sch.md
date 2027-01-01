# shard_slot.kicad_sch

## Function
The uSD socket that takes expansion boards (shards) as well as ordinary cards.

## Interface
- J4 contacts: DAT3 = CS, CMD = MOSI, CLK = SCK, DAT0 = MISO, DAT1 = SDA,
  DAT2 = SCL, VDD = `+3V3_SHARD`.
- A shard carries an ID EEPROM at I2C address 0x50. An SD card does not answer.
- `SHARD_DET_N` is low when something is inserted.

## Implementation
- `SHARD_*` nets are on the MCU side of the 33R resistors, `SLOT_*` nets on the
  socket side. The resistors damp edges and soften contention from a bad shard.
- U7/U8 clamp static on the six signals, the detect line and shard power. Their
  NC pins are joined to the matching line so tracks run straight through.
- J4's detect switch closes on insertion (Hirose drawing EDC3-156814).
  R32 pulls up to `+3V3` because detection must work with shard power off.

## Assertions
- [ ] Every pull-up on a `SLOT_*` line goes to `+3V3_SHARD`, never `+3V3`.
- [ ] Firmware sets the six shard pins to high impedance before dropping `SHARD_EN`.
- [ ] U7 and U8 sit between J4 and the 33R resistors.
- [ ] No copper in the hatched areas of Hirose's recommended layout.
- [ ] A 0.8mm thick shard fits J4: NOT YET CONFIRMED, needs the fit-test shard.
