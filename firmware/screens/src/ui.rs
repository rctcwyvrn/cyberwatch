//! Which screen is open, and what each button does there.
use crate::{Message, clock, facts::Facts, message, one_slot, pairing, settings::{self, ITEMS}, slots, theme::BACKGROUND};
use embedded_graphics::{pixelcolor::Rgb565, prelude::*};
use remote::WatchSettings;
use slot_logic::Slot;

/// From top to bottom as the wearer sees them: SW3, SW2, SW1. `Back` is SW1 held down.
#[derive(Clone, Copy, Debug, PartialEq, Eq)]
pub enum Button { Up, Down, Select, Back }

/// What the watch has to do after a button.
#[derive(Clone, Debug, PartialEq, Eq)]
pub enum Action {
    SlotPower(Slot, bool),
    Store(WatchSettings),
}

#[derive(Clone, Debug, Default, PartialEq, Eq)]
enum Screen {
    #[default]
    Clock,
    Slots(usize),
    OneSlot(Slot),
    Settings { cursor: usize, editing: Option<WatchSettings> },
}

#[derive(Clone, Debug, Default, PartialEq, Eq)]
pub struct Ui {
    screen: Screen,
    message: Option<Message>,
    pairing: Option<u32>,
}

impl Ui {
    /// The code covers everything until `None` is given. Buttons do nothing meanwhile.
    pub fn show_pairing(&mut self, code: Option<u32>) {
        self.pairing = code;
    }

    pub fn show_message(&mut self, message: Message) {
        self.message = Some(message);
    }

    /// Back to the clock, for when the screen goes dark. An unfinished change is dropped; a message stays.
    pub fn go_home(&mut self) {
        self.screen = Screen::Clock;
    }

    pub fn press(&mut self, button: Button, facts: &Facts) -> Option<Action> {
        use Button::*;
        if self.pairing.is_some() || self.message.take().is_some_and(|m| m.still_true(facts)) {
            return None;
        }
        let mut action = None;
        self.screen = match (core::mem::take(&mut self.screen), button) {
            (Screen::Clock, Up) => Screen::Settings { cursor: 0, editing: None },
            (Screen::Clock, Down) => Screen::Slots(0),
            (Screen::Clock, _) => Screen::Clock,

            (Screen::Slots(cursor), Up | Down) => Screen::Slots(moved(cursor, button, Slot::ALL.len())),
            (Screen::Slots(cursor), Select) => Screen::OneSlot(Slot::ALL[cursor]),
            (Screen::OneSlot(slot), Back) => Screen::Slots(slot.index()),
            (Screen::OneSlot(slot), Select) => {
                action = one_slot::choice(facts.slot(slot).state).map(|(_, on)| Action::SlotPower(slot, on));
                Screen::OneSlot(slot)
            }
            (Screen::OneSlot(slot), _) => Screen::OneSlot(slot),

            (Screen::Settings { cursor, editing: None }, Up | Down) => Screen::Settings { cursor: moved(cursor, button, ITEMS.len()), editing: None },
            (Screen::Settings { cursor, editing: None }, Select) => Screen::Settings { cursor, editing: Some(facts.settings.clone()) },
            (Screen::Settings { cursor, editing: Some(mut new) }, Up | Down) => {
                ITEMS[cursor].step(&mut new, button == Up);
                Screen::Settings { cursor, editing: Some(new) }
            }
            (Screen::Settings { cursor, editing: Some(new) }, Select) => {
                action = (new != facts.settings).then_some(Action::Store(new));
                Screen::Settings { cursor, editing: None }
            }
            (Screen::Settings { cursor, editing: Some(_) }, Back) => Screen::Settings { cursor, editing: None },
            (Screen::Slots(_) | Screen::Settings { .. }, Back) => Screen::Clock,
        };
        action
    }

    /// Draws the whole picture, upright for the wearer. Turning it is the display's job.
    pub fn draw<D: DrawTarget<Color = Rgb565>>(&self, facts: &Facts, target: &mut D) -> Result<(), D::Error> {
        target.clear(BACKGROUND)?;
        if let Some(code) = self.pairing {
            return pairing::draw(code, target);
        }
        if let Some(m) = self.message.filter(|m| m.still_true(facts)) {
            return message::draw(m, facts, target);
        }
        match &self.screen {
            Screen::Clock => clock::draw(facts, target),
            Screen::Slots(cursor) => slots::draw(facts, *cursor, target),
            Screen::OneSlot(slot) => one_slot::draw(facts, *slot, target),
            Screen::Settings { cursor, editing } => settings::draw(&facts.settings, *cursor, editing.as_ref(), target),
        }
    }
}

/// The cursor after a step; it stops at both ends.
fn moved(cursor: usize, button: Button, count: usize) -> usize {
    if button == Button::Up { cursor.saturating_sub(1) } else { (cursor + 1).min(count - 1) }
}
