# message.rs

## Function
Something the wearer should know now: a shard was refused or has a fault, or the battery is low.

## Interface
`Message`, `draw(message, facts, target)`, `still_true(facts)`.

## Implementation
The reason is read from `Facts`, so the message always shows the present one.

## Assertions
- [ ] A message about a shard disappears by itself when the card is taken out.
