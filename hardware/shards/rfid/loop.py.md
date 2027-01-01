# loop.py

## Function
Makes the printed 13.56 MHz loop, also saved in the library as `RFID_Loop_24x24mm`.

## Interface
- `make(board)` returns the footprint; `path()` gives the corners. The back track from the inner end (pad 3) to pad 2 is in `tracks.csv`.

## Implementation
- 4 turns, 24 x 24 mm, 0.4 mm tracks every 0.75 mm. By the modified Wheeler formula that is about 0.75 uH, the value the matching assumes.

## Assertions
- [ ] Changing turns, width or pitch means recalculating C37, C39, C44 and C46 and saving the library copy again.
