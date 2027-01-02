//! A small picture of the watch with its five slots, as the wearer sees it when it is lifted.
use crate::{facts::Facts, theme::QUIET, words::state_colour};
use embedded_graphics::{pixelcolor::Rgb565, prelude::*, primitives::{PrimitiveStyle, Rectangle}};
use slot_logic::{Slot, State};

/// Where the shard sticks out, from the top left corner of the map, and its size. The watch's lower edge is at the top here,
/// because it is turned.
fn place(slot: Slot) -> Rectangle {
    let (x, y, w, h) = match slot {
        Slot::Full => (27, 0, 26, 13),
        Slot::Small1 => (11, 0, 13, 13),
        Slot::Small2 => (56, 0, 13, 13),
        Slot::Small3 => (0, 29, 9, 14),
        Slot::Small4 => (71, 29, 9, 14),
    };
    Rectangle::new(Point::new(x, y), Size::new(w, h))
}

/// 80 x 86 pixels. Filled: there is a card, in the colour of its state. Outline: empty.
pub fn draw<D: DrawTarget<Color = Rgb565>>(facts: &Facts, at: Point, target: &mut D) -> Result<(), D::Error> {
    Rectangle::new(at + Point::new(11, 15), Size::new(58, 71)).into_styled(PrimitiveStyle::with_stroke(QUIET, 2)).draw(target)?;
    for slot in Slot::ALL {
        let state = facts.slot(slot).state;
        let style = match state {
            State::Empty => PrimitiveStyle::with_stroke(QUIET, 1),
            _ => PrimitiveStyle::with_fill(state_colour(state)),
        };
        place(slot).translate(at).into_styled(style).draw(target)?;
    }
    Ok(())
}
