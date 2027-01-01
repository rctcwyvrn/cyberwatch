# shard_models.py

## Function
Solid models of the display shards and the RFID shard for fit checks. Not printed.

## Interface
`led()`, `oled()` and `rfid()` return named solids in the caps' position. Writes `out/shard_*.step`.

## Implementation
Boards come from KiCad. Lights, connectors, glass and cables are plain shapes from the makers' drawings.
- The RFID shard adds the glued nut, the former and the coil. Its three chips without a KiCad model (U2, U4, U5) are missing; they
  are about 1 mm tall, lower than the 1.6 mm of the tallest modelled part.

## Assertions
- [ ] The contact side of the board faces the viewer (-Z).
- [ ] Positions follow `oled_layout.py` and `make_layout.py`; change both when a connector or the lights move.
