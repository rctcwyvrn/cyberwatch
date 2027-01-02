//! The clock: time, date, battery, phone, slots, and what the upper two buttons open.
use crate::{facts::Facts, slot_map, symbols, text::{Center, DIGITS, NORMAL, Right, SMALL}, theme::{ACCENT, QUIET, TEXT, WIDTH}};
use core::fmt::Write;
use embedded_graphics::{pixelcolor::Rgb565, prelude::*};
use heapless::String;

const DAYS: [&str; 7] = ["Sun", "Mon", "Tue", "Wed", "Thu", "Fri", "Sat"];
const MONTHS: [&str; 12] = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October",
                            "November", "December"];
/// Heights of the buttons SW3 and SW2 beside the picture: 4.0 and 10.5 mm below its middle.
const UPPER_BUTTON: i32 = 174;
const MIDDLE_BUTTON: i32 = 230;

pub fn draw<D: DrawTarget<Color = Rgb565>>(facts: &Facts, target: &mut D) -> Result<(), D::Error> {
    if facts.phone_connected {
        symbols::bluetooth(Point::new(30, 16), target)?;
    }
    symbols::battery(&facts.battery, Point::new(WIDTH - 30, 16), target)?;

    let (mut time, mut date): (String<8>, String<24>) = (String::new(), String::new());
    match &facts.time {
        Some(t) => {
            let hour = if facts.settings.clock_24h { t.hour } else { t.hour12().0 };
            let _ = if facts.settings.clock_24h { write!(time, "{hour:02}:{:02}", t.minute) } else { write!(time, "{hour}:{:02}", t.minute) };
            let _ = write!(date, "{} {} {}", DAYS[usize::from(t.weekday % 7)], t.day, MONTHS[usize::from(t.month.clamp(1, 12)) - 1]);
            if !facts.settings.clock_24h {
                let half = if t.hour12().1 { "PM" } else { "AM" };
                SMALL.draw(half, Point::new(WIDTH - 12, 58), Right, QUIET, target)?;
            }
        }
        None => {
            let _ = time.push_str("--:--");
            let _ = date.push_str("Set by the phone");
        }
    }
    DIGITS.draw(&time, Point::new(WIDTH / 2, 118), Center, TEXT, target)?;
    NORMAL.draw(&date, Point::new(WIDTH / 2, 147), Center, QUIET, target)?;

    slot_map::draw(facts, Point::new(20, 172), target)?;
    for (word, up, y) in [("Settings", true, UPPER_BUTTON), ("Slots", false, MIDDLE_BUTTON)] {
        symbols::arrow(up, Point::new(WIDTH - 14, y), target)?;
        NORMAL.draw(word, Point::new(WIDTH - 26, y + 9), Right, ACCENT, target)?;
    }
    Ok(())
}
