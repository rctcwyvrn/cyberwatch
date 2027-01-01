# RFID shard: strip or paddle (draft, 2026-12-31)

Size study for choosing the antenna shape. Not a circuit, and not for printing.

- `build.py`: run `freecadcmd build.py` here. Writes `shapes.FCStd` (both watches side by side) and checks for collisions.
- Strip: 26 x 40 mm board, 24 x 24 mm loop, 26 mm wide throughout.
- Paddle: 26 x 14 mm neck, then 48 x 36 mm, 46 x 34 mm loop. 
- Case, small caps and display come from `hardware/case/`. Chips and the wound coil are placeholders; the card is a bank card for scale.
- Both caps keep the current full cap's latch and screw for the first 14 mm, then a plain box. Finding: the screw must sit there,
  because at the outer end its post hits the wound coil and the steel would sit inside the antenna.
- `strip-vs-paddle.png`: the renders. Small caps are grey and the RFID caps orange.
