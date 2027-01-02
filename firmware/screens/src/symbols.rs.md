# symbols.rs

## Function
Small drawings: battery with percentage, Bluetooth, arrow.

## Interface
`battery(battery, top_right, target)`, `bluetooth(top_left, target)`, `arrow(up, centre, target)`, `LOW_BATTERY`.

## Implementation
The battery is orange at 15 % or less, green with a plus while charging, red if the charger reports a fault.

## Assertions
- [ ] `LOW_BATTERY` is also the level for the message "Battery low".
