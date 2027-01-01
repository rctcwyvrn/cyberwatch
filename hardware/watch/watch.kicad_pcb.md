# watch.kicad_pcb

## Function
The five-slot main board, worn on a neck lanyard: 4 layers, 62 x 78 mm, 2 mm corner radius. Placed and routed; not ordered.

## Interface
- All parts are on `F.Cu`, which **faces the wearer's chest**. The KiCad view is the device seen from behind.
- Full slot J4: bottom edge, centred, opening down. Small slots 1 (J101) and 2 (J7) sit either side of it, opening down.
- Small slot 3 (J5) opens left and small slot 4 (J6) opens right, low on the side edges in KiCad.
- USB J1, buttons SW1-SW3 and battery plug J2: right edge in KiCad, left edge seen from the front.
- ESP32 antenna: left edge in KiCad. Infrared receiver U13 and transmitter D1 look out of the top edge.
- Display cable J3 opens toward the top edge; the cable wraps round that edge to the display.
- H1-H4: M2 holes on the display posts, 22.57 x 29.93 mm apart, centred on (100, 100).
- H5, H6: 2.2 mm holes at (88.5, 140.9) and (111.5, 140.9) for the case's locating pegs.

## Implementation
- The battery sits in front of the board, below the display (y 122 to 157), so B.Cu must stay free of parts there.
- Shards outside the case: 26 mm wide in the full slot and 14 mm in the small ones, so that
  capped shards fit side by side (see `hardware/case/case-plan-five-slots.md`).
- Each small slot's bus switch, power switch and series resistors sit in one of four equal blocks between J5 and J6.
  Pull-ups and static clamps sit beside each socket.
- In1.Cu is an unbroken GND plane and In2.Cu an unbroken +3V3 plane. Signals run on F.Cu and B.Cu, with GND fill.
- Routed with Freerouting on a copy, then checked in KiCad. The 3.3 V converter (U3, L1, C4-C6) is routed by hand.
- Battery, USB and charger output tracks are 0.4 mm or wider except at chip pins. Slot supplies are 0.3 mm or wider.
- Vias are kept out of small solder pads, because open vias draw solder away from the joint. Only the heat pads of U2 and
  U6 have them.
- Rules in `watch.kicad_pro`: 0.13 mm clearance, 0.15 mm signal track (0.127 mm at tight spots), 0.55/0.3 mm vias,
  0.5 mm copper to edge.
- TP1-TP4 and H1-H6 are left out of the BOM and position files, so KiCad's parity check warns about them.

## Assertions
- DRC gives 0 errors and 0 unconnected items.
- No tracks on In1.Cu or In2.Cu; both planes stay in one piece.
- No copper, parts or battery over the antenna strip: x < 73.5 for y 79.3 to 124.7.
- No copper on F.Cu under the five sockets in Hirose's marked areas.
- H1-H4 stay on the display's post pattern.
- J4 stays centred on the bottom edge, and nothing taller than the slot blocks any socket.
- No parts on B.Cu.
- No via hole overlaps a solder pad, except on U2 pad 11 and U6 pad 61.
- Footprints carry their library keep-outs, `smd` attribute and `LCSC` field. Konnect's import drops them.
