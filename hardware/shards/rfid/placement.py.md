# placement.py

## Function
Position and rotation of every part.

## Interface
`FRONT[ref] = (x, y, degrees)` and `BACK[ref] = (x, y)`, in the coordinates of `geometry.py`.

## Implementation
Found by a packing search that shortened connections and kept courtyards apart. Matching parts were moved as mirrored pairs. The radio chip's block was then nudged by hand for routing.

## Assertions
- [ ] Moving a part means routing again: `tracks.csv` does not follow it.
- [ ] No courtyards overlap, and parts stay 1.3 mm from the side edges.
