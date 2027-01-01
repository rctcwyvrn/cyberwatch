# Case plan

First model built on 2026-12-28: 50.2 x 67.0 x 25.75 mm without the loop. It is longer than planned so the display
cable can wrap over the board, and thicker because of the 1 mm lip in front of the glass. Not printed yet.
`params.py` holds the current dimensions; the table below is the original plan.

Worn on a neck lanyard, screen facing out, shard hanging from the bottom.

## Size
| Layer, front to back | mm |
|---|---|
| Display module, glass to post ends (Waveshare drawing) | 9.3 |
| Spacers | 2.0 |
| Circuit board | 1.6 |
| Tallest part under the battery: display plug J3 (KiCad model) | 4.25 |
| Foam and room for the battery to swell | 0.8 |
| Battery, about 34 x 50 x 5, 1000 mAh | 5.0 |
| Back wall | 1.6 |
| **Total** | **about 24.5** |

Outside: about 50 x 65 x 24.5 mm plus the lanyard loop, from a 45 x 60 mm
board, 0.5 mm clearance and 2 mm side walls.

## Shape
- **Front shell:** window for the display with a thin lip over its black border.
  The glass drops in from the inside. Two posts take the case screws.
- **Back shell:** battery tray behind the board, so the battery never presses on
  parts. Hooks into the front shell at the top.
- **Screws:** two M2 at the bottom, through the back shell and board holes H5 and
  H6 into the front posts. The board has no case holes at the top, hence the hooks.
- **Lanyard loop:** top centre, printed as part of the front shell and at least
  4 mm thick. The load goes into the shell, not the board. Use cord or a plastic
  clip, and a breakaway lanyard.
- **Buttons:** three printed flex tabs on the wearer's left, over SW1 to SW3.
- **USB:** opening on the same side, with a recess so thick cable ends fit.
- **Reset:** pinhole in the back over SW4.
- **Shard:** opening at the bottom centre. The test shard's wide part starts about
  1.8 mm below the case.

## Rules
- No screws, metal ring, battery or metallic paint beside the antenna: the
  wearer's right side, top 45 mm.
- The battery must not cover J2, which is taller than the parts around it.
- Parametric FreeCAD model, checked against the board's 3D export for collisions.

## Alternative considered
A battery in front, in the space below the display, would make the watch about
3 to 4 mm thinner. It would hold less than half as much (estimate: 450 mAh), and
R4 would have to change to charge it more slowly.

## Decisions
1. How it is made: **decided, home filament printer**, PETG suggested (PLA softens in a hot car).
   Shells print outer face down, so the lanyard loop's layers run along the pull.
2. How the shard is held in: **decided, a printed cap per shard** with two spring hooks that click into slots
   beside the shard opening. A peg in the cap goes through the shard's 2.2 mm hole.
3. Case screws: **decided, two M2 brass heat-set inserts** in the front shell's posts.

## Hardware to buy
- 2 M2 brass heat-set inserts for a 3.2 mm hole, up to 5 mm long; 2 M2 x 16 screws.
- 4 M2 x 6 screws and 4 M2 spacers, 2 mm long, for the display. Check the screws do not bottom out: the posts are
  2.5 mm deep in the drawing.
- Battery: at most 34.5 x 52 x 5 mm, and rated for 400 mA charging.
