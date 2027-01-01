# check.py

## Function
Finds collisions in the assembled case and checks that the display and board can be put in.

## Interface
`run(printed, fitted)` prints `CHECK` lines and ends with `CHECK result: OK` or a problem count.

## Implementation
Compares every printed part with every other part, and the battery with everything. Contacts under 0.02 mm3 are ignored.

## Assertions
- Does not cover strength, print tolerances, the swing-shut movement (tested once by hand) or the flex of the hooks.
