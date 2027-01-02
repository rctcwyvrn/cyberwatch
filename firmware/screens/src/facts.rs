//! Everything a screen may show. The watch fills it in; screens only read it.
use crate::LocalTime;
use remote::{Battery, SlotView, WatchSettings};
use slot_logic::Slot;

#[derive(Clone, Debug)]
pub struct Facts {
    /// `None` until the time was set.
    pub time: Option<LocalTime>,
    pub battery: Battery,
    pub phone_connected: bool,
    /// In the order of `Slot::ALL`.
    pub slots: [SlotView; 5],
    pub shards_ma: u16,
    pub settings: WatchSettings,
}

impl Facts {
    pub fn slot(&self, slot: Slot) -> &SlotView {
        &self.slots[slot.index()]
    }
}
