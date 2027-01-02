//! The watch's name, for others to read while it hangs.
use crate::{text::{BOLD, Center, Font, LARGE, TALL_30, TALL_38, TALL_50, shorten}, theme::{ACCENT, BACKGROUND, HEIGHT, WIDTH}};
use embedded_graphics::{pixelcolor::Rgb565, prelude::*};

const MARGIN: i32 = 12;

/// One word per line, in the largest font in which every word fits.
pub fn draw_badge<D: DrawTarget<Color = Rgb565>>(name: &str, target: &mut D) -> Result<(), D::Error> {
    target.clear(BACKGROUND)?;
    let width = WIDTH - 2 * MARGIN;
    let words = name.split_whitespace().count() as i32;
    let step = |font: &Font| font.capitals * 3 / 2;
    let fits = |font: &&&Font| words * step(font) <= HEIGHT - 80 && name.split_whitespace().all(|w| font.width(w) <= width);
    let font = [&TALL_50, &TALL_38, &TALL_30, &LARGE].iter().find(fits).copied().unwrap_or(&BOLD);
    let mut y = (HEIGHT - (words - 1) * step(font) + font.capitals) / 2;
    for word in name.split_whitespace() {
        font.draw(&shorten(word, font, width), Point::new(WIDTH / 2, y), Center, ACCENT, target)?;
        y += step(font);
    }
    Ok(())
}
