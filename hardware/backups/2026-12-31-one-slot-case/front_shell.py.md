# front_shell.py

## Function
The front half: display window, side walls, lanyard loop, buttons, USB opening, shard opening, insert posts.

## Interface
`make()` returns one solid, in assembled position.

## Implementation
- The lip covers 1.5 mm of the display's black border; the display drops in from behind.
- Buttons are tabs cut into the wall, thinned at the hinge. They sit 0.25 mm from the switches.
- The USB opening is the size of a cable's plastic body, so any plug seats fully.
- Print with the front face down. The loop's layers then run along the pull.

## Assertions
- The loop is at least 4 mm thick all round and carries the load; the board does not.
- No metal beside the antenna: X below -18, Y above -24.7.
- The display and board can drop straight in from behind (`check.py`).
