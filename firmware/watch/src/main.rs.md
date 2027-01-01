# main.rs

## Function
Start-up of the watch. In this step it only proves the tools: log, settings storage, memory and threads.

## Interface
Logs `cyberwatch ready` once everything has started. `emulator.sh` waits for that line.

## Implementation
`main` never returns, because ESP-IDF would end the main task and drop what it owns.

## Assertions
- [ ] The ready line is the last step of start-up, never earlier.
- [ ] Touches no pins yet. Before it does, the start-up order in `firmware-plan.md` applies.
