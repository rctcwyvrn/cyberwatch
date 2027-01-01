# routing.py

## Function
Puts the saved tracks on the board and sets the width and spacing for each kind of signal.

## Interface
- `set_classes(board)` and `add(board)`, used by `make_layout.py`.
- `python routing.py BOARD.kicad_pcb` saves a routed board's tracks and vias into `tracks.csv`.
- `tracks.csv` columns: net, layer or `via`, width, x1, y1, x2, y2, in KiCad's units (nm).

## Implementation
- Signals are 0.1 mm wide, antenna and coil 0.25 mm, slot power 0.6 mm on the tongue. JLCPCB's limits still allow all of these.

## Assertions
- [ ] `add` runs after the nets exist and before the planes are filled.
- [ ] All vias are 0.45 mm with a 0.2 mm hole.
