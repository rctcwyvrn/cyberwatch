# back_shell.py

## Function
The back half: battery pocket, screw columns, top hooks, reset pinhole.

## Interface
`make()` returns one solid, in assembled position.

## Implementation
- Hook the top edge in first, then swing the bottom shut and fit the two screws.
- The battery sticks to the back wall with thin foam tape, 0.8 mm clear of the tallest part.
- Two pads hold the top of the board, which has no case holes there.
- Print with the back face down.

## Assertions
- The battery never touches a part on the board.
- Columns stay outside the battery space.
- M2 x 16 screws pass through H5 and H6 into the inserts.
