//! Walks through the screens by button.
use remote::{FakeWatch, Watch, WatchSettings, shard};
use screens::{Action, Button::*, Facts, Message, Ui};
use shard_id::Kind;
use slot_logic::Slot;

fn facts(w: &FakeWatch) -> Facts {
    Facts { time: None, battery: w.battery(), phone_connected: false, slots: Slot::ALL.map(|s| w.slot(s)), shards_ma: w.shards_ma(), settings: w.settings() }
}

#[test]
fn a_shard_is_switched_off_and_on() {
    let (mut w, mut ui) = (FakeWatch::default(), Ui::default());
    w.insert(Slot::Small1, shard(Kind::TextBadge, "text-badge", 166));
    let f = facts(&w);
    assert_eq!([Down, Down, Select].map(|b| ui.press(b, &f)), [None, None, None]);
    assert_eq!(ui.press(Select, &f), Some(Action::SlotPower(Slot::Small1, false)));
    w.set_slot_power(Slot::Small1, false);
    assert_eq!(ui.press(Select, &facts(&w)), Some(Action::SlotPower(Slot::Small1, true)));
    w.remove(Slot::Small1);
    assert_eq!(ui.press(Select, &facts(&w)), None);
}

#[test]
fn a_setting_is_stored_on_select_and_dropped_on_back() {
    let (f, mut ui) = (facts(&FakeWatch::default()), Ui::default());
    for b in [Up, Select, Up, Back, Select] { assert_eq!(ui.press(b, &f), None); }
    assert_eq!(ui.press(Select, &f), None, "nothing was changed");
    for b in [Select, Down] { ui.press(b, &f); }
    assert_eq!(ui.press(Select, &f), Some(Action::Store(WatchSettings { brightness_percent: 50, ..f.settings.clone() })));
}

#[test]
fn back_always_leads_to_the_clock() {
    let f = facts(&FakeWatch::default());
    // Every way of pressing five buttons.
    for n in 0..4u32.pow(5) {
        let mut ui = Ui::default();
        for i in 0..5 { ui.press([Up, Down, Select, Back][(n / 4u32.pow(i) % 4) as usize], &f); }
        for _ in 0..2 { ui.press(Back, &f); }
        assert_eq!(ui, Ui::default(), "{n}");
    }
}

#[test]
fn the_button_that_closes_a_message_does_nothing_else() {
    let (mut w, mut ui) = (FakeWatch::default(), Ui::default());
    w.insert(Slot::Small1, shard(Kind::Rfid, "rfid", 225));
    ui.show_message(Message::Shard(Slot::Small1));
    ui.press(Down, &facts(&w));
    assert_eq!(ui, Ui::default());
    // Once the card is out the message is not shown, so the button works at once.
    ui.show_message(Message::Shard(Slot::Small1));
    w.remove(Slot::Small1);
    ui.press(Down, &facts(&w));
    assert_ne!(ui, Ui::default());
}

#[test]
fn buttons_wait_while_a_code_is_shown() {
    let (f, mut ui) = (facts(&FakeWatch::default()), Ui::default());
    ui.show_pairing(Some(1));
    for b in [Up, Down, Select, Back] { assert_eq!(ui.press(b, &f), None); }
    ui.show_pairing(None);
    assert_eq!(ui, Ui::default());
}
