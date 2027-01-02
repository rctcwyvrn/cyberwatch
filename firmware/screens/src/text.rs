//! Text: the fonts in use, and placing, shortening and wrapping it.
use core::fmt::Write;
use embedded_graphics::{pixelcolor::Rgb565, prelude::*};
use heapless::String;
use u8g2_fonts::{Error, FontRenderer, fonts, types::{FontColor, HorizontalAlignment, VerticalPosition}};

pub use HorizontalAlignment::{Center, Left, Right};

/// A font and the height of its capitals in pixels. The display has about 8.6 pixels per millimetre.
pub struct Font {
    renderer: FontRenderer,
    pub capitals: i32,
}

macro_rules! font {
    ($name:ident, $font:ident, $capitals:expr) => {
        pub static $name: Font =
            Font { renderer: FontRenderer::new::<fonts::$font>().with_ignore_unknown_chars(true), capitals: $capitals };
    };
}

font!(SMALL, u8g2_font_helvR14_tf, 14);
font!(NORMAL, u8g2_font_helvR18_tf, 19);
font!(BOLD, u8g2_font_helvB18_tf, 19);
font!(LARGE, u8g2_font_helvB24_tf, 25);
font!(TALL_30, u8g2_font_logisoso30_tf, 30);
font!(TALL_38, u8g2_font_logisoso38_tf, 38);
font!(TALL_50, u8g2_font_logisoso50_tf, 50);
font!(DIGITS, u8g2_font_logisoso62_tn, 62);

impl Font {
    pub fn width(&self, text: &str) -> i32 {
        self.renderer.get_rendered_dimensions(text, Point::zero(), VerticalPosition::Baseline).map_or(0, |d| d.advance.x)
    }

    /// `at` is on the line the letters stand on. Characters the font lacks are left out.
    pub fn draw<D: DrawTarget<Color = Rgb565>>(
        &self, text: &str, at: Point, align: HorizontalAlignment, colour: Rgb565, target: &mut D,
    ) -> Result<(), D::Error> {
        match self.renderer.render_aligned(text, at, VerticalPosition::Baseline, align, FontColor::Transparent(colour), target) {
            Err(Error::DisplayError(e)) => Err(e),
            _ => Ok(()),
        }
    }
}

/// The text, or as much of its start as fits, followed by two dots.
pub fn shorten(text: &str, font: &Font, width: i32) -> String<40> {
    let mut all = String::new();
    if font.width(text) <= width && all.push_str(text).is_ok() {
        return all;
    }
    let mut best = String::new();
    for (end, c) in text.char_indices() {
        let mut shorter: String<40> = String::new();
        if write!(shorter, "{}..", &text[..end + c.len_utf8()]).is_err() || font.width(&shorter) > width {
            break;
        }
        best = shorter;
    }
    best
}

/// Calls `line` with each line of the text, broken between words. A word wider than `width` gets a line of its own.
pub fn wrap<E>(text: &str, font: &Font, width: i32, mut line: impl FnMut(&str) -> Result<(), E>) -> Result<(), E> {
    let (mut start, mut end) = (0, 0);
    for (at, _) in text.match_indices(' ').chain([(text.len(), "")]) {
        if end > start && font.width(&text[start..at]) > width {
            line(&text[start..end])?;
            start = end + 1;
        }
        end = at;
    }
    if end > start { line(&text[start..end]) } else { Ok(()) }
}

#[cfg(test)]
mod tests {
    use super::*;
    use heapless::Vec;

    #[test]
    fn short_text_stays_and_long_text_gets_dots() {
        assert_eq!(shorten("gps", &NORMAL, 100), "gps");
        let long = shorten("WWWWWWWWWWWWWWWW", &NORMAL, 100);
        assert!(long.ends_with("W..") && NORMAL.width(&long) <= 100);
        assert_eq!(shorten("gps", &NORMAL, 0), "");
    }

    #[test]
    fn wrapping_keeps_every_word_once() {
        let text = "Needs more power than this slot gives.";
        let mut lines: Vec<String<40>, 10> = Vec::new();
        wrap(text, &NORMAL, 150, |l| { assert!(NORMAL.width(l) <= 150); lines.push(l.try_into().unwrap()) }).unwrap();
        assert!(lines.len() > 1);
        let mut joined: String<80> = String::new();
        for l in &lines { if !joined.is_empty() { joined.push(' ').unwrap(); } joined.push_str(l).unwrap(); }
        assert_eq!(joined, text);
    }

    #[test]
    fn accents_are_drawn() {
        assert!(NORMAL.width("é") > 0 && TALL_30.width("ü") > 0);
    }
}
