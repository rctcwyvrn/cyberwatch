//! Draws every screen and compares it with the picture in `pictures/`. `UPDATE_PICTURES=1` writes the pictures instead.
use embedded_graphics::{pixelcolor::Rgb565, prelude::*};
use embedded_graphics_simulator::{OutputSettingsBuilder, SimulatorDisplay};
use remote::{Battery, Charging, FakeWatch, Watch, WatchSettings, shard};
use screens::{Button::{self, *}, CORNER, Facts, HEIGHT, LocalTime, Message, Ui, WIDTH, draw_badge};
use shard_id::Kind;
use slot_logic::Slot;

type Display = SimulatorDisplay<Rgb565>;

fn facts(watch: &FakeWatch) -> Facts {
    Facts {
        time: watch.time.map(|(utc, offset)| LocalTime::new(utc, offset)),
        battery: watch.battery(),
        phone_connected: true,
        slots: Slot::ALL.map(|slot| watch.slot(slot)),
        shards_ma: watch.shards_ma(),
        settings: watch.settings(),
    }
}

/// Shards in four slots, one of them refused.
fn usual() -> Facts {
    let mut w = FakeWatch::default();
    w.set_time(1_798_815_480, 60);
    w.insert(Slot::Full, shard(Kind::OledPair, "oled-pair", 70));
    w.insert(Slot::Small1, shard(Kind::TextBadge, "text-badge", 166));
    w.insert(Slot::Small2, shard(Kind::Rfid, "rfid", 225));
    w.insert(Slot::Small4, shard(Kind::Other(40), "gps", 50));
    w.set_slot_power(Slot::Small4, false);
    facts(&w)
}

/// Every text as long as it can get.
fn widest() -> Facts {
    let mut w = FakeWatch::default();
    w.set_time(1_790_801_999, 0);
    w.battery = Battery { percent: 100, mv: 4200, charging: Charging::Charging };
    for slot in Slot::ALL {
        w.insert(slot, shard(Kind::Other(40), "WWWWWWWWWWWWWWWW", 219));
    }
    w.store_settings(&WatchSettings { clock_24h: false, screen_off_seconds: 300, brightness_percent: 100, ..Default::default() });
    facts(&w)
}

fn after(buttons: &[Button], facts: &Facts) -> Ui {
    let mut ui = Ui::default();
    for &b in buttons {
        ui.press(b, facts);
    }
    ui
}

fn screen(ui: &Ui, facts: &Facts) -> Display {
    let mut display = Display::new(Size::new(WIDTH as u32, HEIGHT as u32));
    ui.draw(facts, &mut display).unwrap();
    display
}

fn badge(name: &str) -> Display {
    let mut display = Display::new(Size::new(WIDTH as u32, HEIGHT as u32));
    draw_badge(name, &mut display).unwrap();
    display
}

fn all() -> Vec<(&'static str, Display)> {
    let (usual, widest) = (usual(), widest());
    let no_time = facts(&FakeWatch::default());
    let low = Facts { battery: Battery { percent: 9, mv: 3500, charging: Charging::OnBattery }, phone_connected: false, ..usual.clone() };
    let with = |message| { let mut ui = Ui::default(); ui.show_message(message); ui };
    let mut pairing = Ui::default();
    pairing.show_pairing(Some(48_213));
    vec![
        ("clock", screen(&Ui::default(), &usual)),
        ("clock-12h-widest", screen(&Ui::default(), &widest)),
        ("clock-not-set", screen(&Ui::default(), &no_time)),
        ("clock-battery-low", screen(&Ui::default(), &low)),
        ("slots", screen(&after(&[Down, Down], &usual), &usual)),
        ("slots-widest", screen(&after(&[Down], &widest), &widest)),
        ("slot-running", screen(&after(&[Down, Down, Select], &usual), &usual)),
        ("slot-refused", screen(&after(&[Down, Down, Down, Select], &usual), &usual)),
        ("slot-off", screen(&after(&[Down, Down, Down, Down, Down, Select], &usual), &usual)),
        ("slot-empty", screen(&after(&[Down, Down, Down, Down, Select], &usual), &usual)),
        ("slot-widest", screen(&after(&[Down, Down, Down, Down, Down, Select], &widest), &widest)),
        ("settings", screen(&after(&[Up, Down], &usual), &usual)),
        ("settings-changing", screen(&after(&[Up, Select, Up], &usual), &usual)),
        ("pairing", screen(&pairing, &usual)),
        ("message-refused", screen(&with(Message::Shard(Slot::Small2)), &usual)),
        ("message-battery", screen(&with(Message::BatteryLow), &low)),
        ("badge", badge("cyberwatch")),
        ("badge-two-words", badge("Hi, I'm Zoë")),
        ("badge-widest", badge("WWWWWWWWWWWWWWWWWWWW")),
    ]
}

#[test]
fn screens_match_their_pictures() {
    let folder = std::path::Path::new(env!("CARGO_MANIFEST_DIR")).join("pictures");
    let update = std::env::var_os("UPDATE_PICTURES").is_some();
    let mut different = vec![];
    for (name, display) in all() {
        let file = folder.join(name).with_extension("png");
        if update {
            display.to_rgb_output_image(&OutputSettingsBuilder::new().build()).save_png(&file).unwrap();
        } else if Display::load_png(&file).ok().is_none_or(|old| old.size() != display.size() || old.diff(&display).is_some()) {
            different.push(name);
        }
    }
    assert!(different.is_empty(), "changed, look at them and run again with UPDATE_PICTURES=1: {different:?}");
}

#[test]
fn nothing_is_drawn_in_the_corners_or_at_the_edge() {
    for (name, display) in all() {
        for p in display.bounding_box().points() {
            // Distance from the nearest corner's centre, if the point is in a corner.
            let d = Point::new((CORNER - p.x).max(p.x - (WIDTH - 1 - CORNER)).max(0), (CORNER - p.y).max(p.y - (HEIGHT - 1 - CORNER)).max(0));
            let hidden = d.x.pow(2) + d.y.pow(2) > CORNER.pow(2);
            let edge = p.x < 4 || p.x >= WIDTH - 4;
            assert!(!(hidden || edge) || display.get_pixel(p) == Rgb565::BLACK, "{name}: {p:?}");
        }
    }
}
