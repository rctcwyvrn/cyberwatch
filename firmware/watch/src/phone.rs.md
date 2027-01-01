# phone.rs

## Function
The thread that serves the phone: `link` in the plan's list of threads.

## Interface
`serve(watch)` starts Bluetooth and runs for ever. It returns only if Bluetooth does not start.

## Implementation
- Looks for changes once a second while a phone is connected. Without one it sleeps until something happens.
- If an event cannot be sent, for example because the phone has not subscribed yet, everything is reported again a second later.
- A phone that has not paired after 60 seconds is disconnected, because the watch accepts one connection at a time.
- Until the watch's other threads exist, it owns the (fake) watch itself.

## Assertions
- [ ] Nothing is carried out for, or sent to, a phone that is not `Trusted`.
- [ ] Session and trust end with the connection.
