# oled_layout.py

## Function
Builds `oled-pair.kicad_pcb` from the schematic's netlist: positions, the booster's tracks, ground vias and ground fill. An
autorouter (Freerouting) does the other tracks in between.

## Interface
- `python oled_layout.py place NETLIST BOARD`: BOARD must be empty. Also writes BOARD's `.dsn` for the autorouter.
- `python oled_layout.py route BOARD ROUTES`: adds the autorouter's `.ses` file. `oled-pair.ses` is the current one.
- Needs KiCad's pcbnew module and `KICAD10_FOOTPRINT_DIR`. Uses functions of `../text-badge/make_layout.py`.

## Implementation
- Positions are measured from the centre line and the tongue's tip.
- Two steps because KiCad's Python breaks when it clears a board that already has parts.
- `stitch` puts a ground via wherever a 1.6 mm grid leaves room.

## Assertions
- [ ] If `PLACE`, `HAND` or `VIAS` changes, run the autorouter again; the old `.ses` no longer fits.
- [ ] `DISPLAY_U` is 6.5 or more.
