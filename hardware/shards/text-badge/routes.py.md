# routes.py

## Function
All tracks and vias of the shard as plain data. Does not use KiCad.

## Interface
`tracks(cols, row1, pitch, pad, cy)` returns `(net, layer, width, points)`; layer is `F`, `B` or `via`.

## Implementation
- `grid`: rows run on the front, columns on the back, one via to the right of each light. With vias on both sides, the two
  halves need the same gap in the middle, so all vias stay on the right.
- `fan`: with the driver turned 90 degrees, its pins leave in the same order as the columns, so nothing crosses.
- `supply`: power, I2C and the small parts, placed by hand.

## Assertions
- [ ] Vias are 0.3 mm from the pad centre: closer and the hole reaches the solder, farther and it is too near the next light.
- [ ] No two different nets closer than 0.1 mm.
