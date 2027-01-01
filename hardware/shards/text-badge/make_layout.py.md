# make_layout.py

## Function
Builds `text-badge.kicad_pcb` from the schematic's netlist: outline, part positions, tracks, ground fill and JLCPCB limits.

## Interface
`python make_layout.py NETLIST OUT.kicad_pcb`, with KiCad's pcbnew module and `KICAD10_FOOTPRINT_DIR` set. The netlist
comes from `kicad-cli sch export netlist`. Reads the existing board for its sheet settings and replaces everything on it.

## Implementation
- Positions are measured from the driver's centre, 19.5 mm below the tongue's tip.
- Write to a copy, check it, then copy it over the project's board. KiCad must not have the board open.

## Assertions
- [ ] Every netlist pin gets its net, so KiCad's schematic parity check finds no net difference.
- [ ] `ROW1`, `PITCH` and `COL` are the only places that set the light grid.
