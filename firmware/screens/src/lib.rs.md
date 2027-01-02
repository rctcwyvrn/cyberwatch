# screens/lib.rs

## Function
Front of the `screens` crate: what the watch shows and what its buttons do.

## Interface
- `Ui`: the open screen. `press(button, facts)` may give an `Action`; `draw(facts, target)` draws everything.
- `Facts`: what there is to show. `Message`, `LocalTime`, `draw_badge(name, target)`.
- `WIDTH`, `HEIGHT`, `CORNER` of the display.

## Implementation
`no_std`, and draws on any `embedded-graphics` target. The same code writes the pictures in `pictures/` on a computer.
It always draws upright for whoever should read it. The display turns the picture.

## Assertions
- [ ] No dependency on ESP-IDF or on hardware.
- [ ] Screens only read `Facts`. Everything that changes the watch is an `Action`.
