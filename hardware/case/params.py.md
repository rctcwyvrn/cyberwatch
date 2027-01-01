# params.py

## Function
The only place case dimensions are set, for the five-slot board.

## Interface
- Constants in mm, plus derived inside/outside limits (`IN_*`, `OUT_*`, `FRONT_*`, `BACK_*`).
- X and Y follow KiCad's board view with the origin at KiCad (100, 100). Z = 0 is the board's front face and grows
  toward the wearer.
- `SLOTS`: per socket, where its centre line meets the board edge, the outward direction, shard width and length outside.

- `LED_*`, `OLED_*`, `HOLDER_*`: the windowed caps, measured along the shard from the tip of its tongue.
- `RFID_*`, `NUT_*`, `FORMER_*`, `COIL_DEPTH`, `HANDLE_*`: the RFID cap, its nut, the coil former and the winding tool.

## Implementation
- USB height 3.26 (HRO drawing), battery plug 5.5 (JST ePH), display 9.3 (Waveshare).
- `SPACER` is 3 mm, not 2, so the 10 mm battery has 1.9 mm of spare depth for swelling and tolerance.
- `BAT_*` allows for a "103450" cell of up to 52 x 34.5 x 10 mm with its protection board (sellers' figures; measure
  the one you buy).
- `GAP_TOP` is wider than `GAP` because the display cable wraps over the board's top edge.
- Insert hole 3.2 mm suits common M2 inserts, 3.6 mm outside. Check against the ones you buy.
- Shard widths of 26 and 14 mm were agreed on 2026-12-31, so that capped shards fit side by side.

## Assertions
- `PEGS`, `BTN_Y`, `USB_Y`, `IR`, `RESET_*` and `SLOTS` match the positions in `watch.kicad_pcb`.
- At least 1.5 mm of spare depth stays behind the battery.
