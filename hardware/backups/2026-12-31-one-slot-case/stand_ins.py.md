# stand_ins.py

## Function
Simple solids for things the board's 3D export lacks, used only for checking.

## Interface
`make()` returns a dict of name to solid: display, its screw heads and cable, battery, J1, J2, U6, SW4, shard.

## Implementation
Positions come from the board's fabrication outlines, heights from the makers' drawings. The cable is a guess.

## Assertions
- Update these when a part moves on the board.
