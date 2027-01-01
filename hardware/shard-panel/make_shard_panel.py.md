# make_shard_panel.py

## Function
Makes `shard-panel.kicad_pcb`: one OLED shard and two LED shards in a snap-off frame. The 0201 lights need JLCPCB's Standard
assembly, which takes nothing smaller than 70 x 70 mm.

## Interface
- Run with a Python that has KiCad's `pcbnew` module and `KICAD10_FOOTPRINT_DIR` set. No arguments.
- Reads `../shards/oled-pair` and `../shards/text-badge`. Writes only `shard-panel.*` here, replacing the old copy.
- Part names get a letter: A is the OLED shard, B and C are the LED shards (U1A, D1B, D1C).

## Implementation
- Panel 88 x 70 mm, 2 mm routed gap that follows each shard's outline, four tabs per shard with 0.5 mm holes 0.3 mm apart.
- OLED tabs are on the wide body. LED tabs are at the tongue's root and at the outer end, away from the parts at its edges.
- Fiducials and tooling holes as on the watch panel.
- Nets are named per copy, so the design check would see a short between shards.
- `fp-lib-table` is a copy of the watch's.

## Assertions
- [ ] Never edit `shard-panel.kicad_pcb`. Change a shard and run this again.
- [ ] DRC: 0 errors, 0 unconnected. Six known warnings: the outlines were removed from the tongue and body footprints.
- [ ] Every pad, track, via and ground area matches the single shards.
- [ ] No tab on the first 11.7 mm of a tongue, which goes into the slot.
