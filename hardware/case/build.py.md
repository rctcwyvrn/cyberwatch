# build.py

## Function
Builds both shells and the caps, checks them and writes `out/`.

## Interface
Run `freecadcmd build.py` in this folder. Writes STL (to print), STEP and `case.FCStd` (to view).

## Implementation
Exports the current board from KiCad each time, so the check always uses the latest layout.

## Assertions
- `out/` is generated; change `params.py` or a part script instead.
