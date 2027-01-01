# back_shell.py

## Function
The back half: a shallow lid with a locating rim, top hooks, two board pegs, reset pinhole.

## Interface
`make()` returns one solid, in assembled position.

## Implementation
- Hook the top edge in first, then swing the bottom shut and fit two M2 x 6 screws in the ears.
- Two pegs go into the board's H5 and H6 holes, so pushing a shard in cannot shift the board.
- Two pads hold the top of the board.
- The rim is interrupted at the shard latches, USB, the battery plug and its lead.
- Print with the back face down.

## Assertions
- Pegs end behind the board's front face, so they cannot touch the battery.
- Nothing presses on a part of the board.
