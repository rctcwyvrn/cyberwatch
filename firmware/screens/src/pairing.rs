//! The code a phone has to enter.
use crate::{list, text::{Center, NORMAL, TALL_50}, theme::{ACCENT, QUIET, WIDTH}};
use core::fmt::Write;
use embedded_graphics::{pixelcolor::Rgb565, prelude::*};
use heapless::String;

pub fn draw<D: DrawTarget<Color = Rgb565>>(code: u32, target: &mut D) -> Result<(), D::Error> {
    let middle = WIDTH / 2;
    list::title("Pair phone", target)?;
    let mut text: String<12> = String::new();
    let _ = write!(text, "{:03} {:03}", code / 1000 % 1000, code % 1000);
    TALL_50.draw(&text, Point::new(middle, 155), Center, ACCENT, target)?;
    NORMAL.draw("Enter this code", Point::new(middle, 205), Center, QUIET, target)?;
    NORMAL.draw("on the phone", Point::new(middle, 230), Center, QUIET, target)
}
