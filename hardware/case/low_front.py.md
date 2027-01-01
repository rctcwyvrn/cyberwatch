# low_front.py

## Function
Brings the front of a shard cap down close to the board. Used by `cap_led` and `cap_rfid`.

## Interface
`low_front(cap, width, length, face, flat)`: `cap` comes from `shard_cap.build` with the same width and length. The front stays
at full depth up to distance `flat` from the board edge, slopes at 45 degrees, then runs at Z = `face` to the closed end.

## Implementation
- The full depth at the case is needed for the lug and its pocket.
- It adds only the front wall. Windows and trimmed rails belong to the cap that needs them.

## Assertions
- [ ] The wall keeps the thickness `CAP_WALL` through the slope.
- [ ] `face` lies between the cap's front and the rails (`CAP_Z0` < `face` < 0.8 - `CAP_WALL`).
