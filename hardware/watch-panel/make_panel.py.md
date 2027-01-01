# make_panel.py

## Function
Makes `watch-panel.kicad_pcb`: the finished watch board inside a snap-off frame, because JLCPCB Standard assembly
needs at least 70 x 70 mm with rails, fiducials and tooling holes.

## Interface
- Run with a Python that has KiCad's `pcbnew` module. No arguments.
- Reads `../watch/watch.kicad_pcb` and `.kicad_pro`. Writes only `watch-panel.*` here, replacing the old copy.
- The watch keeps its KiCad coordinates, so the single board's placement file also fits the panel.

## Implementation
- Panel 78 x 94 mm, 2 mm routed gap, five 5 mm tabs with six 0.5 mm holes, 0.3 mm apart.
- Three 1 mm fiducials with 2 mm mask openings, 3.85 mm from the edges, and three 2 mm tooling holes. Sizes follow
  jlcpcb.com/capabilities/pcb-capabilities (read 2026-12-30). Tooling hole positions were not given there.
- Tabs avoid the buttons, USB and every socket opening. The right tab sits between J2 and J6.
- No tab or hole on the antenna side; KiCad reports them as inside the module's keep-out.
- Written without KiKit: its nixpkgs dependency pybars3 is marked insecure.

## Assertions
- Never edit `watch-panel.kicad_pcb`. Change the watch board and run this again.
- DRC gives 0 errors and 0 unconnected items.
- Copper, paste and plated holes of the watch match the single-board export; the frame only adds fiducials and holes.
- Tabs stay at least 5.5 mm from a board corner, or the cut-outs cross themselves.
