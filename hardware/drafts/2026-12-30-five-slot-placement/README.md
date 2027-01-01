# Five-slot placement draft
Superseded: the routed board is now `hardware/watch/watch.kicad_pcb`, with a side-view receiver and slightly looser spacing.
- `five-slot-placement.kicad_pcb`: the draft. `layout.png`: labelled plan. `render.png`: KiCad render.
- `plan.py` sets the positions and checks overlaps; `build.py` builds the board. Both use scratch paths and are kept as a record.
- Checked: no overlapping parts; all pads match the schematic's nets.
- Both open points (receiver direction, socket ground pads) are fixed in the routed board.
