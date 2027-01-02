//! One slot: what is in it, how it is, and the one thing the select button does there.
use crate::{facts::Facts, list, text::{BOLD, Center, LARGE, NORMAL, shorten, wrap}, theme::{ACCENT, BACKGROUND, QUIET, TEXT, WIDTH},
            words::{advice, card_name, slot_name, state_colour, state_word}};
use core::fmt::Write;
use embedded_graphics::{pixelcolor::Rgb565, prelude::*, primitives::{PrimitiveStyle, Rectangle}};
use heapless::String;
use slot_logic::{Slot, State};

/// The button's label, and whether it switches the slot on. `None`: nothing to switch.
pub fn choice(state: State) -> Option<(&'static str, bool)> {
    match state {
        State::Empty => None,
        State::Identifying | State::Running => Some(("Switch off", false)),
        State::SwitchedOff => Some(("Switch on", true)),
        State::Refused(_) | State::Fault => Some(("Try again", true)),
    }
}

pub fn draw<D: DrawTarget<Color = Rgb565>>(facts: &Facts, slot: Slot, target: &mut D) -> Result<(), D::Error> {
    const TEXT_WIDTH: i32 = WIDTH - 32;
    let view = facts.slot(slot);
    let middle = WIDTH / 2;
    list::title(slot_name(slot), target)?;
    if view.state == State::Empty {
        return NORMAL.draw("Empty", Point::new(middle, 146), Center, QUIET, target);
    }
    LARGE.draw(&shorten(card_name(view), &LARGE, TEXT_WIDTH), Point::new(middle, 84), Center, TEXT, target)?;
    BOLD.draw(state_word(view.state), Point::new(middle, 114), Center, state_colour(view.state), target)?;
    if let Some(shard) = &view.shard {
        let mut text: String<24> = String::new();
        let _ = write!(text, "Up to {} mA", shard.max_ma);
        NORMAL.draw(&text, Point::new(middle, 142), Center, QUIET, target)?;
    }
    let mut y = 170;
    wrap(advice(view.state), &NORMAL, TEXT_WIDTH, |line| {
        NORMAL.draw(line, Point::new(middle, y), Center, TEXT, target)?;
        y += 23;
        Ok(())
    })?;
    let Some((label, _)) = choice(view.state) else { return Ok(()) };
    Rectangle::with_center(Point::new(middle, 252), Size::new(150, 32)).into_styled(PrimitiveStyle::with_fill(ACCENT)).draw(target)?;
    BOLD.draw(label, Point::new(middle, 261), Center, BACKGROUND, target)
}
