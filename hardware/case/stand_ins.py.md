# stand_ins.py

## Function
Simple solids for things the board's 3D export lacks, used only for checking.

## Interface
`make()` returns a dict of name to solid: display, its screw heads and cable, battery and lead, J1, J2, U6, SW4, U13,
D1, and a shard for each slot.

## Implementation
Positions come from the board's fabrication outlines, heights from the makers' drawings. The cable shape and D1's height
are guesses.

## Assertions
- Update these when a part moves on the board.
