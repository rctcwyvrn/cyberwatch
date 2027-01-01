# shapes.py

## Function
Small solid-building helpers shared by the case parts.

## Interface
`box`, `cyl`, `rbox` (rounded vertical edges), `prism`, `fuse`, `cut`, `slot_box` (a box placed relative
to a shard slot) and `ear` (screw ear). All take absolute coordinates in mm.

## Implementation
`fuse` and `cut` remove leftover seams so later fillets and exports stay clean.

## Assertions
- No case dimensions live here.
