//! The state of every slot, and what to do when something happens to one.
use crate::{Budget, Slot};
use shard_id::ShardId;

/// Counted while a card is being identified. Shards must stay below it until the watch starts them.
pub const PROBE_MA: u16 = 100;
/// Counted for an SD card: the most one draws in high-speed mode.
pub const SD_CARD_MA: u16 = 200;

#[derive(Clone, Copy, Debug, PartialEq, Eq)]
pub enum State {
    Empty,
    /// Has power; the watch is finding out what it is.
    Identifying,
    Running,
    /// Has a card but no power.
    Refused(Refusal),
    /// Has a card but no power, because the user said so.
    SwitchedOff,
    Fault,
}

#[derive(Clone, Copy, Debug, PartialEq, Eq)]
pub enum Refusal {
    /// The other shards leave too little power.
    Budget,
    /// Needs more than this slot is sure to deliver.
    TooMuchForSlot,
    NeedsFullSlot,
}

/// What a card turned out to be.
#[derive(Clone, Copy, Debug)]
pub enum Found<'a> {
    Shard(&'a ShardId),
    SdCard,
    Unknown,
}

/// What the caller must do now, with the steps in `ON` and `OFF`.
#[derive(Clone, Copy, Debug, PartialEq, Eq)]
#[must_use]
pub enum Action {
    Nothing,
    SwitchOn,
    SwitchOff,
}

#[derive(Debug)]
pub struct Slots {
    state: [State; 5],
    budget: Budget,
}

impl Default for Slots {
    fn default() -> Self {
        Self { state: [State::Empty; 5], budget: Budget::default() }
    }
}

impl Slots {
    pub fn state(&self, slot: Slot) -> State {
        self.state[slot.index()]
    }

    pub fn has_power(&self, slot: Slot) -> bool {
        matches!(self.state(slot), State::Identifying | State::Running)
    }

    pub fn used_ma(&self) -> u16 {
        self.budget.used()
    }

    /// A card is in the slot. Repeating it changes nothing.
    pub fn card_in(&mut self, slot: Slot) -> Action {
        if self.state(slot) != State::Empty {
            return Action::Nothing;
        }
        let fits = self.budget.set(slot, PROBE_MA);
        self.state[slot.index()] = if fits { State::Identifying } else { State::Refused(Refusal::Budget) };
        if fits { Action::SwitchOn } else { Action::Nothing }
    }

    pub fn card_out(&mut self, slot: Slot) -> Action {
        self.stop(slot, State::Empty)
    }

    /// The result of looking at the card. Ignored if the card has left or failed meanwhile.
    pub fn identified(&mut self, slot: Slot, found: Found) -> Action {
        if self.state(slot) != State::Identifying {
            return Action::Nothing;
        }
        match self.admit(slot, found) {
            Ok(()) => {
                self.state[slot.index()] = State::Running;
                Action::Nothing
            }
            Err(why) => self.stop(slot, State::Refused(why)),
        }
    }

    /// The slot's power switch reported too much current.
    pub fn fault(&mut self, slot: Slot) -> Action {
        if self.has_power(slot) { self.stop(slot, State::Fault) } else { Action::Nothing }
    }

    /// The user switches a card off. It stays off until `retry` or until it is taken out.
    pub fn switch_off(&mut self, slot: Slot) -> Action {
        if self.state(slot) == State::Empty { Action::Nothing } else { self.stop(slot, State::SwitchedOff) }
    }

    /// The user switches a card on again after `switch_off`, a refusal or a fault.
    pub fn retry(&mut self, slot: Slot) -> Action {
        if matches!(self.state(slot), State::Refused(_) | State::SwitchedOff | State::Fault) {
            self.state[slot.index()] = State::Empty;
        }
        self.card_in(slot)
    }

    fn admit(&mut self, slot: Slot, found: Found) -> Result<(), Refusal> {
        let ma = match found {
            Found::Shard(id) if id.full_slot_only && slot != Slot::Full => return Err(Refusal::NeedsFullSlot),
            Found::Shard(id) if id.max_ma > slot.guaranteed_ma() => return Err(Refusal::TooMuchForSlot),
            Found::Shard(id) => id.max_ma,
            Found::SdCard => SD_CARD_MA,
            Found::Unknown => slot.nominal_ma(),
        };
        if self.budget.set(slot, ma) { Ok(()) } else { Err(Refusal::Budget) }
    }

    fn stop(&mut self, slot: Slot, next: State) -> Action {
        let action = if self.has_power(slot) { Action::SwitchOff } else { Action::Nothing };
        self.budget.clear(slot);
        self.state[slot.index()] = next;
        action
    }
}

#[cfg(test)]
mod tests {
    use super::*;
    use crate::TOTAL_MA;
    use shard_id::{Kind, Name};

    fn shard(max_ma: u16, full_slot_only: bool) -> ShardId {
        ShardId { kind: Kind::Other(99), revision: 1, max_ma, serial: 1, uses_spi: false, full_slot_only,
                  name: Name::new("test").unwrap() }
    }

    fn insert(slots: &mut Slots, slot: Slot, id: &ShardId) -> State {
        if slots.card_in(slot) == Action::SwitchOn {
            let _ = slots.identified(slot, Found::Shard(id));
        }
        slots.state(slot)
    }

    #[test]
    fn four_led_shards_and_the_oled_shard_run_together() {
        let mut s = Slots::default();
        assert_eq!(insert(&mut s, Slot::Full, &shard(70, true)), State::Running);
        for slot in Slot::SMALL {
            assert_eq!(insert(&mut s, slot, &shard(166, false)), State::Running);
        }
        assert_eq!(s.used_ma(), 734);
    }

    #[test]
    fn a_shard_that_does_not_fit_is_switched_off_with_the_reason() {
        let cases = [(Slot::Small1, shard(100, true), Refusal::NeedsFullSlot), (Slot::Small1, shard(220, false), Refusal::TooMuchForSlot),
                     (Slot::Full, shard(383, false), Refusal::TooMuchForSlot)];
        for (slot, id, why) in cases {
            let mut s = Slots::default();
            assert_eq!(s.card_in(slot), Action::SwitchOn);
            assert_eq!(s.identified(slot, Found::Shard(&id)), Action::SwitchOff);
            assert_eq!((s.state(slot), s.used_ma()), (State::Refused(why), 0));
        }
    }

    #[test]
    fn the_budget_refuses_and_a_retry_works_once_there_is_room() {
        let mut s = Slots::default();
        for slot in Slot::SMALL {
            insert(&mut s, slot, &shard(200, false));
        }
        assert_eq!(insert(&mut s, Slot::Full, &shard(70, false)), State::Refused(Refusal::Budget));
        assert_eq!(s.card_out(Slot::Small1), Action::SwitchOff);
        assert_eq!(s.retry(Slot::Full), Action::SwitchOn);
        assert_eq!(s.identified(Slot::Full, Found::Shard(&shard(70, false))), Action::Nothing);
        assert_eq!(s.state(Slot::Full), State::Running);
    }

    #[test]
    fn a_faulty_slot_stays_off_until_retry_or_removal() {
        let mut s = Slots::default();
        insert(&mut s, Slot::Small2, &shard(100, false));
        assert_eq!(s.fault(Slot::Small2), Action::SwitchOff);
        assert_eq!(s.card_in(Slot::Small2), Action::Nothing);
        assert_eq!(s.state(Slot::Small2), State::Fault);
        assert_eq!(s.card_out(Slot::Small2), Action::Nothing);
        assert_eq!(s.card_in(Slot::Small2), Action::SwitchOn);
    }

    #[test]
    fn a_card_switched_off_by_the_user_stays_off() {
        let mut s = Slots::default();
        assert_eq!(s.switch_off(Slot::Full), Action::Nothing);
        assert_eq!(s.state(Slot::Full), State::Empty);
        insert(&mut s, Slot::Full, &shard(300, false));
        assert_eq!(s.switch_off(Slot::Full), Action::SwitchOff);
        assert_eq!(s.card_in(Slot::Full), Action::Nothing);
        assert_eq!((s.state(Slot::Full), s.used_ma()), (State::SwitchedOff, 0));
        assert_eq!(s.retry(Slot::Full), Action::SwitchOn);
    }

    #[test]
    fn a_late_answer_for_a_removed_card_is_ignored() {
        let mut s = Slots::default();
        assert_eq!(s.card_in(Slot::Small1), Action::SwitchOn);
        assert_eq!(s.card_out(Slot::Small1), Action::SwitchOff);
        assert_eq!(s.identified(Slot::Small1, Found::Unknown), Action::Nothing);
        assert_eq!((s.state(Slot::Small1), s.used_ma()), (State::Empty, 0));
    }

    /// Long random play against a model of the switches: actions always match the state, and the budget always holds.
    #[test]
    fn rules_hold_for_any_order_of_events() {
        let (mut s, mut on, mut seed) = (Slots::default(), [false; 5], 1u32);
        let mut random = |n: u32| { seed = seed.wrapping_mul(1_664_525).wrapping_add(1_013_904_223); (seed >> 16) % n };
        for _ in 0..200_000 {
            let slot = Slot::ALL[random(5) as usize];
            let id = shard(1 + random(450) as u16, random(4) == 0);
            let action = match random(8) {
                0 | 1 => s.card_in(slot),
                2 => s.card_out(slot),
                3 => s.identified(slot, Found::Shard(&id)),
                4 => s.identified(slot, if random(2) == 0 { Found::SdCard } else { Found::Unknown }),
                5 => s.fault(slot),
                6 => s.switch_off(slot),
                _ => s.retry(slot),
            };
            match action {
                Action::SwitchOn => assert!(!core::mem::replace(&mut on[slot.index()], true), "switched on twice"),
                Action::SwitchOff => assert!(core::mem::replace(&mut on[slot.index()], false), "switched off twice"),
                Action::Nothing => {}
            }
            assert_eq!(on, Slot::ALL.map(|x| s.has_power(x)));
            assert!(s.used_ma() <= TOTAL_MA);
            if on == [false; 5] { assert_eq!(s.used_ma(), 0); }
        }
    }
}
