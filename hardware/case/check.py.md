# check.py

## Function
Finds collisions in the assembled case and checks that the battery, display and board can be put in.

## Interface
`run(shells, fitted, caps)` prints `CHECK` lines and ends with `CHECK result: OK` or a problem count.

## Implementation
Compares every printed part with every other part, and the battery, its lead, and the shards with
everything except a shard with the board. Also pulls every cap and shard straight out. Prints the battery's spare depth. Contacts under 0.02 mm3 are ignored.

## Assertions
- Does not cover strength, print tolerances, the swing-shut movement (tested once by hand) or the flex of the hooks and latches.
