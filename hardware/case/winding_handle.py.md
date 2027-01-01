# winding_handle.py

## Function
Tool for winding the RFID shard's coil. Not part of the watch.

## Interface
- `drive()` has the square plug that turns the former; `clamp()` goes on the lid. Both are in position around the former.
- Needs an M3 bolt of 25 mm or longer and a nut. The bolt's free end is the axle: turn it by hand or in a slow drill.
- Line the clamp's two slots up with the slits in the lid, and tighten only gently.

## Implementation
- The plates back the thin flanges, which would otherwise bend outward under the wire.
- The plug ends 0.3 mm below the top of the lid, so the clamp presses on the lid and not on the plug.

## Assertions
- [ ] The plates are smaller than the flanges, so the wire cannot catch on them.
- [ ] Both parts print flat without support, the drive plate with its plug up.
