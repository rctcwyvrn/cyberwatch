//! The words and colours for slots and their states.
use crate::theme::{BAD, GOOD, QUIET, WARNING};
use embedded_graphics::pixelcolor::Rgb565;
use remote::SlotView;
use slot_logic::{Refusal, Slot, State};

pub fn slot_name(slot: Slot) -> &'static str {
    match slot {
        Slot::Full => "Full slot",
        Slot::Small1 => "Small slot 1",
        Slot::Small2 => "Small slot 2",
        Slot::Small3 => "Small slot 3",
        Slot::Small4 => "Small slot 4",
    }
}

pub fn card_name(view: &SlotView) -> &str {
    match (&view.shard, view.state) {
        (_, State::Empty) => "Empty",
        (Some(shard), _) => shard.name.as_str(),
        (None, _) => "Card",
    }
}

pub fn state_colour(state: State) -> Rgb565 {
    match state {
        State::Running => GOOD,
        State::Refused(_) => WARNING,
        State::Fault => BAD,
        State::Empty | State::Identifying | State::SwitchedOff => QUIET,
    }
}

pub fn state_word(state: State) -> &'static str {
    match state {
        State::Empty => "empty",
        State::Identifying => "reading",
        State::Running => "on",
        State::Refused(_) => "refused",
        State::SwitchedOff => "off",
        State::Fault => "fault",
    }
}

/// What is wrong and what to do about it. Empty if nothing is.
pub fn advice(state: State) -> &'static str {
    match state {
        State::Refused(Refusal::Budget) => "Not enough power left. Switch another shard off.",
        State::Refused(Refusal::TooMuchForSlot) => "Needs more power than this slot gives.",
        State::Refused(Refusal::NeedsFullSlot) => "Only works in the full slot.",
        State::Fault => "Took too much current. Take it out and check it.",
        _ => "",
    }
}
