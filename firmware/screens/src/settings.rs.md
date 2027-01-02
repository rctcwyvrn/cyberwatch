# settings.rs

## Function
The settings a wearer can change on the watch, and their list.

## Interface
`ITEMS`, `Item::step(settings, up)`, `draw(settings, cursor, editing, target)`.

## Implementation
Brightness goes in steps of 10 %. On the watch it stops at 10 %, so that the screen stays readable; the phone may set 0. A screen time set by the phone that is
not in the list steps to its neighbours. The watch's name can only be changed on the phone.

## Assertions
- [ ] Every step gives values that `WatchSettings::with` allows.
