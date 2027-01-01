# Case plan for the five-slot board (modelled 2026-12-31, waiting for review)

Replaces `case-plan.md`, which was for the one-slot board. That case's scripts are in
`hardware/backups/2026-12-31-one-slot-case/`. Board positions here are KiCad coordinates in mm.

**Model result:** 67.6 x 85.2 x 22.6 mm without the loop and ears; no collisions and no board change needed. Spacers
grew from 2 to 3 mm, which leaves 1.9 mm of spare depth at the battery. Not printed yet. `params.py` holds the current
dimensions; the tables below are the original estimates.

## Battery position
| | A: in front, below the screen (recommended) | B: behind the board |
|---|---|---|
| Cell | "103450", 2000 mAh, listed as 10 x 34 x 50; about 52 long with its protection board | PKCELL LP803860 (Adafruit 2011), 2000 mAh, at most 8.5 x 38.5 x 62 |
| Space | 11.5 deep, 36.8 high, about 63 wide | x 80 to 118.5, y 76.3 to 138.3, above the 4.25 mm display plug |
| Case thickness | about 22 | about 29 |
| Fit | tight: about 0.9 mm of depth for swelling and tolerance | easy, but the battery passes the board's top edge by about 3 mm |
| Source | marketplace sellers, little data | Adafruit, full datasheet (1C maximum charge) |

Thickness A: front wall 1.0, glass gap 0.2, display 9.3, spacers 2.0, board 1.6, battery plug J2 5.5, gap 0.4, back 1.6.
Thickness B: the same front and board, display plug 4.25, slack 0.8, battery 8.5, back 1.6.

A works only because the board grew to 78 mm: there is now an empty area below the screen, and the board has no parts on that side.
- H5 and H6 sit behind the battery, so the case screws move to two small ears outside the board's lower side edges.
- The battery lead goes round the board edge at y 123 to 126, between J2 and J6, in a thinned part of the wall.
- An insulating sheet covers the board behind the battery.
- No board change expected; the model has to confirm it.

## Shape
- Outside about 68 x 86 mm without the loop and the ears.
- Front shell: screen window, lanyard loop at the top centre (at least 4 mm thick), three button tabs, USB opening.
- Back shell: hooks in at the top, two M2 screws at the bottom, pinhole over SW4 for reset.
- Two openings in the top edge for infrared: receiver at x 82, transmitter at x 116.2. The loop sits between them.
- Shard openings: three in the bottom, one in each side.
- No screws, inserts or battery in the antenna strip: x below 73.5 for y 79.3 to 124.7.

## Shard widths
The bottom sockets are 23.4 mm apart. A 30 mm full shard and a 15 mm small shard fit side by side only as bare boards,
not with a cap on each. Agreed, with 1.2 mm cap walls:
- full shard at most 26 mm wide next to the case; it may widen below the small caps
- small shard at most 14 mm wide

The fit-test shard was 30 mm wide and has been redrawn. It was never ordered.

## Before buying a battery
- Plug: JST PH, 2.0 mm pitch. Some 103450 cells have the smaller 1.25 mm plug.
- Polarity: the board is marked + and - beside J2. Check the battery's plug with a meter first; sellers differ.
- Charging at 770 mA must be allowed.

## Hardware to buy (after review)
- 2 M2 brass heat-set inserts for a 3.2 mm hole, up to 5 mm long; 2 M2 x 6 screws for the case.
- 1 M2 x 6 screw per shard cap.
- 4 M2 spacers, 3 mm long, and 4 M2 screws for the display, about 7 mm long; its posts are 2.5 mm deep.

## Decisions
1. Battery position: **decided 2026-12-31, in front (A)**.
2. Shard widths: **decided 2026-12-31**, 26 mm full and 14 mm small. The fit-test shard is redrawn to 26 mm.
3. Carried over: filament printer, PETG, one printed cap per shard (now with a press latch on the wearer's side and one
   M2 x 6 screw instead of squeeze arms and a peg), M2 brass inserts, breakaway lanyard.
