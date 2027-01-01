# shard_cap.py

## Function
Printed cap that holds a shard and clicks into the case. One design, two sizes: full (26 x 14 mm) and small (14 x 10 mm).

## Interface
- `make(slot)` returns the cap for one of `params.SLOTS`, in assembled position.
- `build(width, length, with_lug=True, hole_at=None, post=True)`, `lug()` and `seat(shape, slot)` are used by the special caps and
  `oled_holder`. `hole_at` moves the screw hole to a distance below the shoulder; `post=False` leaves out the post in front of it.
- Slide the shard in from the open end, then fit one M2 x 6 screw from the wearer's side.
- Press the ridge on the wearer's side to release the cap from the case.

## Implementation
- The latch is on the wearer's side because neighbouring caps are 0.5 mm apart, so fingers cannot reach the sides.
- A lug on the front side sits in a pocket in the case wall. Lug and latch together take sideways knocks, not the
  microSD socket.
- The screw cuts its own thread in the boss. The old sprung peg would have needed too much bend in a 10 mm long cap.
- Most of the room for parts is on the contact side, 6.4 mm deep at the wall. On the other side there is about 1.5 mm.
- Print standing on the closed end. The latch then bends across the layers: about 1 % on the small cap (estimate).

## Assertions
- Fits shards up to 0.9 mm thick, with the 2.2 mm hole 2.1 mm from the outer end unless `hole_at` says otherwise.
- A hole further in needs `post=False`, or parts hit the post while the shard slides in.
- Shards keep parts out of the outer 1.3 mm at each side and within 2.6 mm of the hole.
- The same small cap fits all four small slots, so `GAP` and `GAP_BOTTOM` stay equal.
