//! What the phone may ask of the watch, and the answers. No radio and no hardware: the watch is behind the `Watch` trait.
#![no_std]

mod answer;
mod changes;
mod convert;
mod fake;
mod session;
mod settings;
mod watch;

pub use answer::answer;
pub use changes::Changes;
pub use fake::{FakeWatch, shard};
pub use session::Session;
pub use settings::WatchSettings;
pub use watch::{Battery, Charging, Screen, ShownText, SlotView, Watch};
