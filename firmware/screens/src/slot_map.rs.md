# slot_map.rs

## Function
A small picture of the watch with its five slots, as the wearer sees the lifted watch.

## Interface
`draw(facts, top_left, target)`, 80 x 86 pixels.

## Implementation
The lifted watch is turned, so its lower edge with the full slot and small slots 1 and 2 is at the top. Left and right stay: slot 1 and 3 are on the
wearer's left. Places follow `SLOTS` in `../../hardware/case/params.py`.

## Assertions
- [ ] Matches the slots' places on the board.
