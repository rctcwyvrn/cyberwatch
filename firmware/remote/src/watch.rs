//! What the phone's requests need from the rest of the watch.
use crate::WatchSettings;
use heapless::String;
use shard_id::ShardId;
use slot_logic::{Slot, State};

#[derive(Clone, Copy, Debug, PartialEq, Eq)]
pub enum Charging { Unknown, OnBattery, Charging, Full, Fault }

#[derive(Clone, Copy, Debug, PartialEq, Eq)]
pub struct Battery {
    pub percent: u8,
    pub mv: u16,
    pub charging: Charging,
}

#[derive(Clone, Copy, Debug, PartialEq, Eq)]
pub struct SlotView {
    pub state: State,
    /// Known once the shard's ID was read, and until the card is taken out.
    pub shard: Option<ShardId>,
}

#[derive(Clone, Copy, Debug, PartialEq, Eq)]
pub enum Screen { Only, Left, Right }

#[derive(Clone, Debug, PartialEq, Eq)]
pub struct ShownText {
    pub screen: Screen,
    pub text: String<200>,
    /// Pixels per second; 0 stands still.
    pub scroll_speed: u8,
    pub brightness_percent: u8,
}

/// Every value passed in was already checked. Calls must return quickly; slow work is only started here.
pub trait Watch {
    fn firmware_version(&self) -> &str;
    fn battery(&self) -> Battery;
    fn time_is_set(&self) -> bool;
    fn set_time(&mut self, utc_seconds: u32, local_offset_minutes: i16);
    fn settings(&self) -> WatchSettings;
    /// False if the settings could not be stored.
    fn store_settings(&mut self, settings: &WatchSettings) -> bool;
    fn slot(&self, slot: Slot) -> SlotView;
    fn shards_ma(&self) -> u16;
    fn set_slot_power(&mut self, slot: Slot, on: bool);
    fn show_text(&mut self, slot: Slot, text: ShownText);
    fn clear_text(&mut self, slot: Slot);
}
