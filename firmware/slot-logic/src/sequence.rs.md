---
name: ON, OFF
---

The order of steps for switching a slot. Kept apart from the drivers, so that the order is written down once.

```rust-sig
pub enum Step { PowerOn, Settle, ConnectI2c, DisconnectSpi, DisconnectI2c, PowerOff }
pub const ON: [Step; 3]
pub const OFF: [Step; 3]
```

```ensures
OFF disconnects every signal before PowerOff
ON connects signals only after the supply has settled
```

## Implementation
`ON` does not connect SPI, because a slot joins it only for a transfer. After `OFF`, the caller also releases the slot's `SpiTurn`.
