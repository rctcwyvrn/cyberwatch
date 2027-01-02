//! Something the wearer should know now. Covers the screen until a button is pressed.
use crate::{facts::Facts, text::{Center, LARGE, NORMAL, SMALL, shorten, wrap}, theme::{BACKGROUND, QUIET, TEXT, WARNING, WIDTH},
            words::{advice, card_name, slot_name, state_colour}};
use embedded_graphics::{pixelcolor::Rgb565, prelude::*, primitives::{Circle, PrimitiveStyle}};
use slot_logic::{Slot, State};

#[derive(Clone, Copy, Debug, PartialEq, Eq)]
pub enum Message {
    /// The shard in this slot was refused or has a fault.
    Shard(Slot),
    BatteryLow,
}

impl Message {
    /// False once its reason is gone, for example because the card was taken out.
    pub fn still_true(self, facts: &Facts) -> bool {
        match self {
            Message::Shard(slot) => matches!(facts.slot(slot).state, State::Refused(_) | State::Fault),
            Message::BatteryLow => true,
        }
    }
}

pub fn draw<D: DrawTarget<Color = Rgb565>>(message: Message, facts: &Facts, target: &mut D) -> Result<(), D::Error> {
    let middle = WIDTH / 2;
    let (colour, title, place, text) = match message {
        Message::Shard(slot) => {
            let view = facts.slot(slot);
            (state_colour(view.state), card_name(view), slot_name(slot), advice(view.state))
        }
        Message::BatteryLow => (WARNING, "Battery low", "", "Charge the watch soon."),
    };
    Circle::with_center(Point::new(middle, 48), 48).into_styled(PrimitiveStyle::with_fill(colour)).draw(target)?;
    LARGE.draw("!", Point::new(middle, 60), Center, BACKGROUND, target)?;
    LARGE.draw(&shorten(title, &LARGE, WIDTH - 24), Point::new(middle, 112), Center, TEXT, target)?;
    NORMAL.draw(place, Point::new(middle, 138), Center, QUIET, target)?;
    let mut y = 172;
    wrap(text, &NORMAL, WIDTH - 32, |line| {
        NORMAL.draw(line, Point::new(middle, y), Center, TEXT, target)?;
        y += 24;
        Ok(())
    })?;
    SMALL.draw("Any button closes this", Point::new(middle, 262), Center, QUIET, target)
}
