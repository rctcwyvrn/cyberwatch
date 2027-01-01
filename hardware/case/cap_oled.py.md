# cap_oled.py

## Function
Cap for the two-OLED shard (`../shards/oled-pair/`). Full slot only.

## Interface
`make()` returns the cap at the origin, opening toward +Y. Use it with `oled_holder`, which carries the lug.

## Implementation
- Windows show the 10.2 x 6.2 mm visible area of each display and widen by 0.8 mm toward the outside.
- No lug: a lug inside the opening would block the displays from sliding in.

## Assertions
- [ ] Never used without the holder: nothing else stops the cap from rocking in the case.
