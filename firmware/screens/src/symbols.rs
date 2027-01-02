//! Small drawings: battery, Bluetooth, arrows.
use crate::{text::{Right, SMALL}, theme::{ACCENT, BAD, GOOD, TEXT, WARNING}};
use core::fmt::Write;
use embedded_graphics::{pixelcolor::Rgb565, prelude::*, primitives::{Line, PrimitiveStyle, Rectangle, Triangle}};
use heapless::String;
use remote::{Battery, Charging};

pub const LOW_BATTERY: u8 = 15;

/// Percentage and battery, 16 pixels high, ending at the top right corner `at`.
pub fn battery<D: DrawTarget<Color = Rgb565>>(battery: &Battery, at: Point, target: &mut D) -> Result<(), D::Error> {
    let colour = match battery.charging {
        Charging::Fault => BAD,
        Charging::Charging | Charging::Full => GOOD,
        _ if battery.percent <= LOW_BATTERY => WARNING,
        _ => TEXT,
    };
    let body = Rectangle::new(at - Point::new(33, 0), Size::new(30, 16));
    body.into_styled(PrimitiveStyle::with_stroke(colour, 2)).draw(target)?;
    Rectangle::new(at + Point::new(-3, 5), Size::new(3, 6)).into_styled(PrimitiveStyle::with_fill(colour)).draw(target)?;
    let level = u32::from(battery.percent.min(100)) * 22 / 100;
    Rectangle::new(at + Point::new(-29, 4), Size::new(level, 8)).into_styled(PrimitiveStyle::with_fill(colour)).draw(target)?;
    let mut text: String<8> = String::new();
    let plus = if battery.charging == Charging::Charging { "+" } else { "" };
    let _ = write!(text, "{plus}{}%", battery.percent);
    SMALL.draw(&text, at + Point::new(-40, 15), Right, colour, target)
}

/// The Bluetooth rune, 11 x 17 pixels, with its top left corner at `at`.
pub fn bluetooth<D: DrawTarget<Color = Rgb565>>(at: Point, target: &mut D) -> Result<(), D::Error> {
    let p = |x, y| at + Point::new(x, y);
    for (from, to) in [(p(5, 0), p(5, 16)), (p(5, 0), p(10, 4)), (p(10, 4), p(0, 12)), (p(0, 4), p(10, 12)), (p(10, 12), p(5, 16))] {
        Line::new(from, to).into_styled(PrimitiveStyle::with_stroke(ACCENT, 2)).draw(target)?;
    }
    Ok(())
}

/// A triangle 12 wide and 8 high around `centre`, pointing up or down.
pub fn arrow<D: DrawTarget<Color = Rgb565>>(up: bool, centre: Point, target: &mut D) -> Result<(), D::Error> {
    let tip = if up { -4 } else { 4 };
    Triangle::new(centre + Point::new(-6, -tip), centre + Point::new(6, -tip), centre + Point::new(0, tip))
        .into_styled(PrimitiveStyle::with_fill(ACCENT)).draw(target)
}
