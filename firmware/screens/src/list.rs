//! Title and rows, the same on every list.
use crate::{text::{BOLD, Center}, theme::{ACCENT, SELECTED, TEXT, WIDTH}};
use embedded_graphics::{pixelcolor::Rgb565, prelude::*, primitives::{PrimitiveStyle, Rectangle}};

pub const ROW: i32 = 39;
const TOP: i32 = 46;
/// Left and right end of what is written in a row.
pub const LEFT: i32 = 20;
pub const RIGHT: i32 = 226;

pub fn title<D: DrawTarget<Color = Rgb565>>(text: &str, target: &mut D) -> Result<(), D::Error> {
    BOLD.draw(text, Point::new(WIDTH / 2, 32), Center, TEXT, target)
}

/// Draws the row's background and gives the line its text stands on.
pub fn row<D: DrawTarget<Color = Rgb565>>(index: usize, selected: bool, target: &mut D) -> Result<i32, D::Error> {
    let y = TOP + index as i32 * ROW;
    if selected {
        let height = ROW as u32 - 3;
        Rectangle::new(Point::new(8, y), Size::new(WIDTH as u32 - 16, height)).into_styled(PrimitiveStyle::with_fill(SELECTED)).draw(target)?;
        Rectangle::new(Point::new(8, y), Size::new(4, height)).into_styled(PrimitiveStyle::with_fill(ACCENT)).draw(target)?;
    }
    Ok(y + 27)
}
