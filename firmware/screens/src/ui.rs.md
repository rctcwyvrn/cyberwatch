# ui.rs

## Function
Which screen is open, and what each button does there.

## Interface
- `press(button, facts)` gives an `Action` when the watch has to do something: switch a slot, or store settings.
- `show_pairing(code)`, `show_message(message)`, `go_home()`, `draw(facts, target)`.

| Screen | Up | Down | Select | Back |
|---|---|---|---|---|
| Clock | settings | slots | | |
| Slots | row up | row down | open the slot | clock |
| One slot | | | switch on or off, try again | slots |
| Settings | row up | row down | change the value | clock |
| Changing a value | more | less | store | leave as it was |

## Implementation
The code covers a message, and a message covers the screen. The press that closes a message does nothing else.

## Assertions
- [ ] Back, pressed twice, leads to the clock from everywhere.
- [ ] While a code is shown, buttons do nothing.
- [ ] `Store` is given only if something changed.
