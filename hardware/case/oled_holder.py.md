# oled_holder.py

## Function
Holds the two displays behind the windows of `cap_oled` and carries the lug that sits in the case wall.

## Interface
- `make()` returns the holder in the cap's position.
- Assembly: plug both cables into the shard, lay the holder on it, fold the displays over the holder's outer end onto its
  front (thin double-sided tape), slide everything into the cap, fit the screw.

## Implementation
- The strip, rib and legs stand 0.25 mm proud of the glass, so the cap presses on the holder and not on the glass.
- The cap's rails, front wall and screw post hold it in place; the case wall stops it from sliding back out.
- The cable is about 1.2 mm longer than the path round the outer end. It bulges there, with 2 mm of free room.

## Assertions
- [ ] The glass never touches the cap: 0.35 mm by design.
- [ ] The cable's bend radius stays at 2.5 mm or more.
