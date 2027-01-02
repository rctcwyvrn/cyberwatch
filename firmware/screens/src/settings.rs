//! The settings a wearer can change on the watch, and their list.
use crate::{list::{self, LEFT, RIGHT}, symbols, text::{BOLD, Left, NORMAL, Right}, theme::{ACCENT, QUIET, TEXT}};
use core::fmt::Write;
use embedded_graphics::{pixelcolor::Rgb565, prelude::*};
use heapless::String;
use remote::WatchSettings;

#[derive(Clone, Copy, Debug, PartialEq, Eq)]
pub enum Item { Brightness, ScreenOff, Clock }

pub const ITEMS: [Item; 3] = [Item::Brightness, Item::ScreenOff, Item::Clock];
/// Seconds; 0 is "never" and comes last.
const SCREEN_OFF: [u16; 7] = [5, 10, 15, 30, 60, 300, 0];

impl Item {
    fn label(self) -> &'static str {
        match self {
            Item::Brightness => "Brightness",
            Item::ScreenOff => "Screen off",
            Item::Clock => "Clock",
        }
    }

    fn value(self, settings: &WatchSettings) -> String<12> {
        let mut text = String::new();
        let _ = match (self, settings.screen_off_seconds) {
            (Item::Brightness, _) => write!(text, "{} %", settings.brightness_percent),
            (Item::ScreenOff, 0) => write!(text, "never"),
            (Item::ScreenOff, s) if s % 60 == 0 => write!(text, "{} min", s / 60),
            (Item::ScreenOff, s) => write!(text, "{s} s"),
            (Item::Clock, _) => write!(text, "{}", if settings.clock_24h { "24 h" } else { "12 h" }),
        };
        text
    }

    /// One step up or down. Brightness stays at 10 % or more, so that the wearer can still see the screen.
    pub fn step(self, settings: &mut WatchSettings, up: bool) {
        match self {
            Item::Brightness => {
                let tens = settings.brightness_percent / 10;
                settings.brightness_percent = if up { tens + 1 } else { tens.saturating_sub(1) }.clamp(1, 10) * 10;
            }
            Item::ScreenOff => {
                // The phone may have set a time that is not in the list: go on from the next longer one.
                let now = settings.screen_off_seconds;
                let at = SCREEN_OFF.iter().position(|&s| s == 0 || now != 0 && s >= now).unwrap_or(0);
                let to = if up { (at + 1).min(SCREEN_OFF.len() - 1) } else { at.saturating_sub(1) };
                settings.screen_off_seconds = SCREEN_OFF[to];
            }
            Item::Clock => settings.clock_24h = !settings.clock_24h,
        }
    }
}

/// `editing` holds the changed settings while the value under the cursor is being changed.
pub fn draw<D: DrawTarget<Color = Rgb565>>(
    settings: &WatchSettings, cursor: usize, editing: Option<&WatchSettings>, target: &mut D,
) -> Result<(), D::Error> {
    list::title("Settings", target)?;
    for (i, item) in ITEMS.into_iter().enumerate() {
        let y = list::row(i, i == cursor, target)?;
        NORMAL.draw(item.label(), Point::new(LEFT, y), Left, TEXT, target)?;
        match editing.filter(|_| i == cursor) {
            Some(new) => {
                symbols::arrow(true, Point::new(RIGHT - 6, y - 16), target)?;
                symbols::arrow(false, Point::new(RIGHT - 6, y - 3), target)?;
                BOLD.draw(&item.value(new), Point::new(RIGHT - 18, y), Right, ACCENT, target)?;
            }
            None => NORMAL.draw(&item.value(settings), Point::new(RIGHT, y), Right, QUIET, target)?,
        }
    }
    Ok(())
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn steps_stay_in_range() {
        let mut s = WatchSettings { brightness_percent: 0, ..Default::default() };
        let mut step = |item: Item, up| { item.step(&mut s, up); (s.brightness_percent, s.screen_off_seconds) };
        assert_eq!(step(Item::Brightness, false).0, 10);
        assert_eq!(step(Item::Brightness, true).0, 20);
        for _ in 0..20 { step(Item::Brightness, true); }
        assert_eq!(step(Item::Brightness, true).0, 100);
        for _ in 0..20 { step(Item::ScreenOff, true); }
        assert_eq!(step(Item::ScreenOff, true).1, 0);
        assert_eq!(step(Item::ScreenOff, false).1, 300);
        for _ in 0..20 { step(Item::ScreenOff, false); }
        assert_eq!(step(Item::ScreenOff, false).1, 5);
    }

    #[test]
    fn a_time_from_the_phone_steps_to_its_neighbours() {
        let step = |from, up| { let mut s = WatchSettings { screen_off_seconds: from, ..Default::default() }; Item::ScreenOff.step(&mut s, up); s.screen_off_seconds };
        assert_eq!([step(20, false), step(3600, false), step(3600, true)], [15, 300, 0]);
    }
}
