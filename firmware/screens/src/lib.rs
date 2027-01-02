//! What the watch shows and what its buttons do. Draws on any `embedded-graphics` target, so the pictures can be made on a computer.
#![no_std]

mod badge;
mod calendar;
mod clock;
mod facts;
mod list;
mod message;
mod one_slot;
mod pairing;
mod settings;
mod slot_map;
mod slots;
mod symbols;
mod text;
mod theme;
mod ui;
mod words;

pub use badge::draw_badge;
pub use calendar::LocalTime;
pub use facts::Facts;
pub use message::Message;
pub use theme::{CORNER, HEIGHT, WIDTH};
pub use ui::{Action, Button, Ui};
