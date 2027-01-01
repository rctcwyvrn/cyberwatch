# make_layout.py

## Function
Fills `rfid.kicad_pcb` from the schematic's netlist: outline, loop, parts, saved tracks, planes and JLCPCB limits.

## Interface
`python make_layout.py NETLIST.xml BOARD.kicad_pcb`, with KiCad's pcbnew module and `KICAD10_FOOTPRINT_DIR` set. The netlist comes
from `kicad-cli sch export netlist --format kicadxml`.

## Implementation
- `geometry.py` holds sizes, `placement.py` positions, `loop.py` the antenna, `outline.py` the edge and screw hole, `routing.py` the tracks.
- The loop's pad 3 is not in the schematic; it gets pad 2's net. KiCad gives one harmless parity warning for it.

## Assertions
- [ ] KiCad does not have the board open while this runs.
- [ ] Every netlist pin gets its net, so the parity check finds no other net difference.
- [ ] It replaces everything on the board. Tracks changed by hand survive only if saved first with `routing.py`.
