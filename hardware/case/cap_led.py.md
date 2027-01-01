# cap_led.py

## Function
Cap for the scrolling-text LED shard (`../shards/text-badge/`). Fits all four small slots.

## Interface
- `make()` returns the cap at the origin, opening toward +Y. Same rails, latch, lug and M2 x 6 screw as `shard_cap`.
- The window has a ledge for a clear sheet of about 14.2 x 10.9 x 0.5 mm, glued in from outside. It also works open.

## Implementation
- The lowered front comes from `low_front`.
- The standard front would leave the lights almost 9 mm deep. This one slopes down at 45 degrees to 4.5 mm in front of the board.
- It cannot go lower at the outer end: the tip of the M2 x 6 screw needs the room.
- The screw post is trimmed beside the last row of lights.
- The front rails are 0.55 mm instead of 1 mm wide up to the lights' end, because parts sit close to the board's edge.

## Assertions
- [ ] The shard slides in without its parts touching the rails (`build_shard_caps.py` checks this).
- [ ] At least 0.5 mm of plastic stays in front of the screw hole.
