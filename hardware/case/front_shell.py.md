# front_shell.py

## Function
The front half: display window, battery pocket, side walls, lanyard loop, buttons, USB, infrared and shard openings.

## Interface
`make()` returns one solid, in assembled position.

## Implementation
- The lip covers 1.5 mm of the display's black border; display and battery drop in from behind.
- The ribs round the battery also support the lower half of the board from the front. The right rib stops short so the
  battery lead can get out, and the wall is thinned there (`LEAD_*`) for the lead to pass the board's edge.
- Case screws sit in ears outside the board, because the battery covers H5 and H6.
- Each shard opening has a second, narrower step behind the card for the cap's latch.
- The pocket below each opening's front side takes the cap's lug; 0.7 mm of wall is left behind it.
- Buttons are tabs cut into the wall, thinned at the hinge, with a small nub toward the switch.
- The USB opening runs to the split line, because a strip above it would be too thin to print.
- Print with the front face down. The loop's layers then run along the pull.

## Assertions
- The loop is at least 4 mm thick all round and carries the load; the board does not.
- No metal beside the antenna: X below -26.5, Y above -24.7.
- Battery, display and board can drop straight in from behind (`check.py`).
