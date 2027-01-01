# params.py

## Function
The only place case dimensions are set.

## Interface
- Constants in mm, plus derived inside/outside limits (`IN_*`, `OUT_*`, `FRONT_*`, `BACK_*`).
- X and Y follow KiCad's board view with the origin at KiCad (100, 100). Z = 0 is the board's front face and grows
  toward the wearer.

## Implementation
- USB height 3.26 (HRO drawing), battery plug 5.5 (JST ePH), display 9.3 (Waveshare), J3 4.25 (KiCad model).
- `GAP_TOP` is wider than `GAP` because the display cable wraps over the board's top edge.
- `BAT_W` x `BAT_H` allows for a "503450" cell being up to about 34.5 x 52 mm with its protection board (an
  assumption; check the cell you buy).
- Insert hole 3.2 mm suits common M2 inserts, 3.6 mm outside. Check against the ones you buy.

## Assertions
- `CASE_SCREWS`, `BTN_Y`, `USB_Y`, `RESET_*` and `SHARD_*` match the positions in `watch.kicad_pcb`.
- `SHARD_*` matches `Shard_microSD_Tongue_L16mm` and `Shard_Body_30x14mm`.
