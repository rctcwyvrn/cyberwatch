# Messages between watch and phone: plan (approved 2027-01-01, built in `link/`)

Encoding: **Protocol Buffers**, decided 2027-01-01. One file, `link/proto/cyberwatch.proto`, generates the code for the watch (Rust) and the
app (Kotlin).

## How they travel
- **One Bluetooth service with three characteristics:** `request` (phone writes), `reply` and `event` (watch notifies). This replaces the
  four services in `app-plan.md`: what a message is about is in the message, so a new function needs no new Bluetooth service.
- **Encrypted only.** All three need a phone paired with the code shown on the watch. Unpaired phones see only the watch's name.
  The characteristics' identifiers are in `watch/src/bluetooth.rs.md`.
- **Long messages are split.** Each Bluetooth packet starts with one byte: bit 7 "last piece", bits 0 to 6 a counter from 0. A wrong
  counter drops the message. Largest message: 512 bytes. Anything larger will be a file transfer, added later.
- **One request at a time.** The phone waits for the reply before the next request. After 5 seconds it may assume the request failed.

## Messages
Every request carries a number, and its reply carries the same one. The reply is the answer, `Ok` or an `Error`.

| Request | Contents | Answer |
|---|---|---|
| `Hello` | App's protocol version | Protocol and firmware version, watch name |
| `GetStatus` | | `Status` |
| `SetTime` | UTC seconds, offset to local time in minutes | `Ok` |
| `GetSettings` | | `Settings` |
| `SetSettings` | `Settings`, only the fields to change | `Settings` as they are now |
| `SetSlotPower` | Slot, on or off | `Ok`, and the result follows as an event |
| `ShowText` | Slot, screen (left, right), text up to 200 bytes, scroll speed, brightness | `Ok` |
| `ClearText` | Slot | `Ok` |

| Event | When |
|---|---|
| `Status` | The battery changed by 1 %, or charging started or stopped |
| `Slot` | A slot changed state |

Right after pairing, the watch sends all five `Slot`s and the `Status` once.

| Part | Fields |
|---|---|
| `Status` | Battery in %, battery voltage in mV, charging state, time set or not, power used by shards in mA, all five `Slot`s |
| `Slot` | Which slot, state (empty, identifying, running, switched off, refused, fault), reason if refused, shard ID if known |
| `Settings` | Screen brightness, seconds until the screen goes dark, 24-hour clock, watch name |
| `Error` | Code (unknown request, bad value, wrong slot state, not supported by this shard, busy, internal) and a short text for the log |

Which values are refused, and with which code, is in `remote/src/answer.rs.md` and `remote/src/settings.rs.md`.

## Rules for changes
- Field numbers are never reused, and a removed field is marked `reserved`. Old and new versions then ignore what they do not know.
- Every enum has 0 for "unknown", because that is what a missing value reads as.
- The protocol version goes up only when an old app or watch would do something wrong, not for additions.

## Code
- `link` uses `micropb` 0.8 (read on crates.io 2027-01-01). It reserves a fixed size for every field, so a message from a phone can never
  use up the watch's memory. Its cost: a small, young project (0.x). `prost` is far more widely used but allocates memory as it reads.
  Both use the same bytes on the air, so a later change would not affect the app.
- `link` also holds the splitting and joining of packets. Tests: every message there and back, lost, doubled and swapped packets, and
  random bytes, which must never crash it.
- `protoc` comes from `shell.nix`.

## Changes this needs elsewhere
Done 2027-01-01:
- `slot-logic` has a state "switched off by the user", for `SetSlotPower`. The card stays off until it is switched on or taken out.
- `app-plan.md` describes the one service instead of four.

## Later
Files and captures, firmware updates, RFID commands, infrared, and seeing and controlling the watch's screen from the phone. Card emulation
must stop when the phone disconnects, as the app plan says. Text on a shard stays.
