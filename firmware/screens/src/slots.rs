//! The list of the five slots and the power the shards may take.
use crate::{facts::Facts, list::{self, LEFT, RIGHT}, text::{Center, Left, NORMAL, Right, SMALL, shorten}, theme::{ACCENT, QUIET, TEXT, WIDTH},
            words::{card_name, state_colour, state_word}};
use core::fmt::Write;
use embedded_graphics::{pixelcolor::Rgb565, prelude::*, primitives::{PrimitiveStyle, Rectangle}};
use heapless::String;
use slot_logic::{Slot, State, TOTAL_MA};

pub fn draw<D: DrawTarget<Color = Rgb565>>(facts: &Facts, cursor: usize, target: &mut D) -> Result<(), D::Error> {
    list::title("Slots", target)?;
    for (i, slot) in Slot::ALL.into_iter().enumerate() {
        let y = list::row(i, i == cursor, target)?;
        let view = facts.slot(slot);
        let empty = view.state == State::Empty;
        let number = ["Full", "1", "2", "3", "4"][i];
        SMALL.draw(number, Point::new(LEFT, y), Left, QUIET, target)?;
        let word = if empty { "" } else { state_word(view.state) };
        SMALL.draw(word, Point::new(RIGHT, y), Right, state_colour(view.state), target)?;
        let name = shorten(card_name(view), &NORMAL, RIGHT - 8 - SMALL.width(word) - 62);
        NORMAL.draw(&name, Point::new(62, y), Left, if empty { QUIET } else { TEXT }, target)?;
    }
    power(facts.shards_ma, target)
}

fn power<D: DrawTarget<Color = Rgb565>>(ma: u16, target: &mut D) -> Result<(), D::Error> {
    const BAR: i32 = 160;
    let mut text: String<24> = String::new();
    let _ = write!(text, "{ma} of {} mA", TOTAL_MA);
    SMALL.draw(&text, Point::new(WIDTH / 2, 260), Center, QUIET, target)?;
    let at = Point::new((WIDTH - BAR) / 2, 266);
    let used = BAR * i32::from(ma.min(TOTAL_MA)) / i32::from(TOTAL_MA);
    Rectangle::new(at, Size::new(BAR as u32, 5)).into_styled(PrimitiveStyle::with_stroke(QUIET, 1)).draw(target)?;
    Rectangle::new(at, Size::new(used as u32, 5)).into_styled(PrimitiveStyle::with_fill(ACCENT)).draw(target)
}
