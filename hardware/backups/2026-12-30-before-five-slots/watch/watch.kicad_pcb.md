# watch.kicad_pcb

## Function
The main board, worn on a neck lanyard: 4 layers, 45 x 60 mm, 2 mm corner radius. Placed and routed; not yet ordered.

## Interface
- All parts are on `F.Cu`, which **faces the wearer's chest**. The KiCad view is therefore the device seen from behind.
- Shard slot J4: bottom edge, centred, opening downward.
- USB J1 and buttons SW1-SW3: right edge in KiCad, left edge seen from the front.
- ESP32 antenna: left edge in KiCad. Battery plug J2: bottom right corner, opening toward J4.
- Display cable J3 opens toward the top edge; the cable wraps round that edge to the display.
- H1-H4: M2 holes on the display posts, 22.57 x 29.93 mm apart, centred on (100, 100).
- H5, H6: M2 holes for the case, either side of the slot, because the board extends 18 mm below the display.

## Implementation
- The slot is centred at the bottom so a wide shard hangs straight. The case must retain the shard.
- 2 mm spacers between display posts and board clear the display's own plug (about 1.8 mm past the posts).
- Room for a 34 x 50 x 5 mm battery (about 1000 mAh) over the low parts: x 83 to 117, y 79 to 129.
- One-sided placement keeps assembly to one side.
- In1.Cu is an unbroken GND plane and In2.Cu an unbroken +3V3 plane. Signals run on F.Cu and B.Cu, with GND fill around them.
- Signals were routed with Freerouting on a copy, then checked in KiCad. The 3.3 V converter (U3, L1, C4-C6) was routed by hand to keep its loops short.
- Supply tracks are 0.3 to 0.8 mm, widened where there is room, and narrower only at fine-pitch pins.
- Rules in `watch.kicad_pro`: 0.13 mm clearance, 0.15 mm signal track, 0.55/0.3 mm vias, 0.5 mm copper to edge. At 0.15 mm clearance with 0.5 mm vias the router could not finish.
- Most reference designators are hidden because they overlapped. TP1-TP4 and H1-H6 are left out of the BOM and position files, so KiCad's parity check warns about the TPs and the H holes.

## Assertions
- DRC gives 0 errors and 0 unconnected items.
- No tracks on In1.Cu or In2.Cu; both planes stay in one piece.
- No copper, parts or battery over the antenna strip: x < 82 for y 79.3 to 124.7.
- No copper on F.Cu under J4 in Hirose's marked areas.
- H1-H4 stay on the display's post pattern.
- J4 stays centred on the bottom edge, and nothing taller than the slot blocks it.
- The battery stays clear of J2, which is taller than the other parts.
- Footprints carry their library keep-outs, `smd` attribute and `LCSC` field. Konnect's import drops them; restore with KiCad's Update Footprints from Library and Update PCB from Schematic before routing or export.
