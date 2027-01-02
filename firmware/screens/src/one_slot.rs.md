# one_slot.rs

## Function
One slot: what is in it, how it is, and the one thing the select button does there.

## Interface
`draw(facts, slot, target)`. `choice(state)` gives the button's label and whether it switches on.

## Implementation
There is no question before switching off, because switching on again is one press.

## Assertions
- [ ] `Ui` uses the same `choice`, so the button does what its label says.
