//! Who may use SPI3. The full slot and the small slots share it, so only one slot is connected at a time.
use crate::Slot;

#[derive(Debug, Default)]
pub struct SpiTurn(Option<Slot>);

impl SpiTurn {
    /// Takes the turn. False while another slot has it.
    #[must_use]
    pub fn take(&mut self, slot: Slot) -> bool {
        let free = self.0.is_none_or(|holder| holder == slot);
        if free {
            self.0 = Some(slot);
        }
        free
    }

    /// Gives the turn back. Does nothing if `slot` does not have it.
    pub fn release(&mut self, slot: Slot) {
        if self.0 == Some(slot) {
            self.0 = None;
        }
    }

    pub fn holder(&self) -> Option<Slot> {
        self.0
    }
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn one_slot_at_a_time() {
        let mut turn = SpiTurn::default();
        assert!(turn.take(Slot::Full) && turn.take(Slot::Full));
        assert!(!turn.take(Slot::Small1));
        turn.release(Slot::Small1);
        assert_eq!(turn.holder(), Some(Slot::Full));
        turn.release(Slot::Full);
        assert!(turn.take(Slot::Small1));
    }
}
