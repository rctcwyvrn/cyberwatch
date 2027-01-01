# self_check.rs

## Function
Takes the phone's place in the emulator: four requests in 20-byte packets, and the first events. Only built without `radio`.

## Interface
`run(watch)` gives an error if a reply is missing or wrong, or if there are not 6 first events. Needs a `text-badge` in small slot 1.

## Implementation
It shows that the code runs on the chip's processor and fits its stack. What the replies must contain is tested in `remote`.

## Assertions
- [ ] Runs before `cyberwatch ready`, so that a failure fails the emulator run.
