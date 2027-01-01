# build_shard_caps.py

## Function
Builds `cap_led`, `cap_oled` and `oled_holder`, checks them and writes them to `out/`.

## Interface
Run `freecadcmd build_shard_caps.py` in this folder. Writes STL (to print), STEP and `shard_caps.FCStd` (to view).

## Implementation
Checks the parts assembled, while sliding in, and seated in the case with all five slots filled.

## Assertions
- [ ] Ends with `CHECK result: OK`.
- [ ] Keeps the sliding check: it found two faults that the assembled position hid.
