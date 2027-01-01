//! The safe order of steps to switch a slot on and off.

#[derive(Clone, Copy, Debug, PartialEq, Eq)]
pub enum Step {
    PowerOn,
    /// Wait until the shard's supply is stable.
    Settle,
    ConnectI2c,
    /// Small slot: raise `OE_N`. Full slot: SPI pins to high impedance.
    DisconnectSpi,
    /// Small slot: close its branch of the I2C switch. Full slot: I2C pins to high impedance.
    DisconnectI2c,
    PowerOff,
}

/// SPI is not connected here: a slot joins it only for a transfer, see `SpiTurn`.
pub const ON: [Step; 3] = [Step::PowerOn, Step::Settle, Step::ConnectI2c];

/// Signals first, power last, or the shard is fed through its signal pins.
pub const OFF: [Step; 3] = [Step::DisconnectSpi, Step::DisconnectI2c, Step::PowerOff];
