# fit-test.kicad_pcb

## Function
A bare board with no parts, ordered in 0.6 mm and 0.8 mm, to find which
thickness fits the watch's shard slot (J4, Hirose DM3D-SF). It also shows how
a wide shard hangs.

## Interface
- J1: microSD-shaped tongue, contact side up. When inserted, the contacts face
  the watch board, so the view is mirrored against the watch layout.
- TP1-TP8: plated holes, usable from both sides, one per contact in order
  1 to 8: SCL, CS, MOSI, 3V3, SCK, GND, MISO, SDA.
- BD1: 26 x 14 mm body outline and a 2.2 mm hole for the cap's M2 screw (also a pull hole without the cap).
- Order settings: 2 layers, 0.6 mm and 0.8 mm, gold (ENIG) finish. The file does
  not hold the thickness; it is chosen when ordering.

## Implementation
- Card dimensions come from Transcend's USDC10M table and agree with Viking's
  drawing. The standard allows a card 0.6 to 0.8 mm thick.
- The tongue is 16 mm long. Fully inserted, the body starts about 4.3 mm below
  the watch board's edge, which leaves room for the case wall.
- The outline is split over two library footprints so other shards can reuse
  the tongue with a different body.
- No silkscreen on the tongue: the slot's springs slide over it.

## Assertions
- Each J1 contact lines up with the same-numbered J4 pad when mirrored.
- DRC gives 0 errors and 0 unconnected items.
- The two outlines meet at both shoulders, (92.85, 66) and (105.85, 66).
- Use the continuity test only with the watch unpowered.
