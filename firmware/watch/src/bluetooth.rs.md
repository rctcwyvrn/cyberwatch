# bluetooth.rs

## Function
The radio side of the phone link: visibility, pairing, and packets. Left out when the cargo feature `radio` is off.

## Interface
- `Bluetooth::start(name, inputs)` switches the radio on. What happens arrives in `inputs` as `Input`: `Connected`, `Trusted`, `Packet`,
  `Gone`, each with the connection's number.
- `send(phone, channel, message)` splits and notifies. `disconnect(phone)`.
- Service `84a79a82-8118-4d99-b0d9-5e6c828f4bf9` with `request` `73729b35-2280-468f-b9e8-a57d124f45f5`, `reply`
  `dde34849-28ca-47a9-8dc2-922e2f82d3b3` and `event` `c04d1a4e-62a6-4b4d-b03b-5dfb90ce03c7`.

## Implementation
- **Only known to compile.** The emulator has no radio; pairing, packet sizes and RAM wait for a development board.
- Notifications cannot demand a paired phone by themselves. `reply` and `event` therefore carry read permissions, which make
  `esp32-nimble` ask for pairing when a phone subscribes, and the caller sends only after `Trusted`. Reading them gives nothing.
- Callbacks never wait. If the queue is full, a packet is refused with an error the phone sees.
- Sending waits up to half a second per packet while the radio's buffers are full.
- The code goes to the serial log until there is a screen. A new watch name is visible only after a restart.

## Assertions
- [ ] `Trusted` needs encryption and the entered code. Encryption alone is not enough.
- [ ] `request` cannot be written without both.
- [ ] The identifiers never change; the app finds the watch by them.
