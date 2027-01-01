//! A made-up watch: real slot rules and settings, invented battery and cards. For tests, the emulator, and a bare dev board.
use crate::{Battery, Charging, Screen, ShownText, SlotView, Watch, WatchSettings};
use shard_id::{Kind, Name, ShardId};
use slot_logic::{Action, Found, Slot, Slots};

#[derive(Debug)]
pub struct FakeWatch {
    pub battery: Battery,
    /// UTC seconds and local offset in minutes, as last set.
    pub time: Option<(u32, i16)>,
    /// False makes storing settings fail.
    pub storage_works: bool,
    settings: WatchSettings,
    slots: Slots,
    cards: [Option<ShardId>; 5],
    texts: [[Option<ShownText>; 2]; 5],
}

impl Default for FakeWatch {
    fn default() -> Self {
        Self {
            battery: Battery { percent: 80, mv: 3950, charging: Charging::OnBattery },
            time: None,
            storage_works: true,
            settings: WatchSettings::default(),
            slots: Slots::default(),
            cards: [None; 5],
            texts: Default::default(),
        }
    }
}

/// An invented shard ID.
pub fn shard(kind: Kind, name: &str, max_ma: u16) -> ShardId {
    let name = Name::new(name).expect("1 to 16 ASCII characters");
    ShardId { kind, revision: 1, max_ma, serial: 1, uses_spi: false, full_slot_only: false, name }
}

impl FakeWatch {
    pub fn insert(&mut self, slot: Slot, card: ShardId) {
        self.remove(slot);
        self.cards[slot.index()] = Some(card);
        let action = self.slots.card_in(slot);
        self.identify_after(slot, action);
    }

    pub fn remove(&mut self, slot: Slot) {
        let _ = self.slots.card_out(slot);
        self.cards[slot.index()] = None;
        self.clear_text(slot);
    }

    pub fn text(&self, slot: Slot, screen: Screen) -> Option<&ShownText> {
        self.texts[slot.index()][usize::from(screen == Screen::Right)].as_ref()
    }

    /// A real watch reads the ID chip here, which takes a moment.
    fn identify_after(&mut self, slot: Slot, action: Action) {
        if let (Action::SwitchOn, Some(id)) = (action, &self.cards[slot.index()]) {
            let _ = self.slots.identified(slot, Found::Shard(id));
        }
    }
}

impl Watch for FakeWatch {
    fn firmware_version(&self) -> &str { concat!(env!("CARGO_PKG_VERSION"), "-fake") }
    fn battery(&self) -> Battery { self.battery }
    fn time_is_set(&self) -> bool { self.time.is_some() }
    fn set_time(&mut self, utc_seconds: u32, local_offset_minutes: i16) { self.time = Some((utc_seconds, local_offset_minutes)); }
    fn settings(&self) -> WatchSettings { self.settings.clone() }

    fn store_settings(&mut self, settings: &WatchSettings) -> bool {
        if self.storage_works {
            self.settings = settings.clone();
        }
        self.storage_works
    }

    fn slot(&self, slot: Slot) -> SlotView {
        SlotView { state: self.slots.state(slot), shard: self.cards[slot.index()] }
    }

    fn shards_ma(&self) -> u16 { self.slots.used_ma() }

    fn set_slot_power(&mut self, slot: Slot, on: bool) {
        if on {
            let action = self.slots.retry(slot);
            self.identify_after(slot, action);
        } else {
            let _ = self.slots.switch_off(slot);
            self.clear_text(slot);
        }
    }

    fn show_text(&mut self, slot: Slot, text: ShownText) {
        let screen = usize::from(text.screen == Screen::Right);
        self.texts[slot.index()][screen] = Some(text);
    }

    fn clear_text(&mut self, slot: Slot) { self.texts[slot.index()] = [None, None]; }
}
