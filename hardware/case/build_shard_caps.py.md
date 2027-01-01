# build_shard_caps.py

## Function
Builds `cap_led`, `cap_oled`, `oled_holder`, `cap_rfid`, the coil former and the winding handle, checks them and writes them to `out/`.

## Interface
Run `freecadcmd build_shard_caps.py` in this folder. Writes STL (to print), STEP and `shard_caps.FCStd` (to view).

## Implementation
- Checks the parts assembled, while sliding in, and seated in the case with all five slots filled.
- The LED and OLED caps are tried at six steps along the path. For the RFID cap, every solid's bounding box is swept along the
  whole path: no gaps between steps, and it errs on the safe side.

## Assertions
- [ ] Ends with `CHECK result: OK`.
- [ ] Keeps the sliding check: it found two faults that the assembled position hid.
