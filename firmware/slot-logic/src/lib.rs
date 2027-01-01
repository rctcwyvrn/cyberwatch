//! Decides what happens to the five slots. Touches no pins: the `watch` crate carries the decisions out.
#![no_std]

mod budget;
mod fault_search;
mod sequence;
mod slot;
mod slots;
mod spi_turn;

pub use budget::{Budget, TOTAL_MA};
pub use fault_search::{FaultSearch, Next};
pub use sequence::{OFF, ON, Step};
pub use slot::Slot;
pub use slots::{Action, Found, PROBE_MA, Refusal, SD_CARD_MA, Slots, State};
pub use spi_turn::SpiTurn;
