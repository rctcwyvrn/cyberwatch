# shard_models.py

## Function
Solid models of the two display shards for fit checks. Not printed.

## Interface
`led()` and `oled()` return named solids in the caps' position. Writes `out/shard_*.step`.

## Implementation
Boards come from KiCad. Lights, connectors, glass and cables are plain shapes from the makers' drawings.

## Assertions
- [ ] The contact side of the board faces the viewer (-Z).
- [ ] Positions follow `oled_layout.py` and `make_layout.py`; change both when a connector or the lights move.
