# clock.rs

## Function
The clock: time, date, battery, phone, slots, and what the upper two buttons open.

## Interface
`draw(facts, target)`.

## Implementation
"Settings" and "Slots" stand at the height of the buttons that open them: SW3 and SW2 sit 4.0 and 10.5 mm below the middle of the lifted display
(`BTN_Y` in `params.py`). Whether they line up exactly depends on the display and is checked on the first case.

## Assertions
- [ ] Without a set time it shows dashes, never a wrong time.
- [ ] The labels move if the buttons do.
