//! Shares the watch's power between the slots.
use crate::Slot;

/// The most all shards may draw together.
pub const TOTAL_MA: u16 = 800;

#[derive(Debug, Default)]
pub struct Budget([u16; 5]);

impl Budget {
    pub fn used(&self) -> u16 {
        self.0.iter().sum()
    }

    /// Sets what `slot` may draw, in place of what it had. Changes nothing and returns false if that is too much.
    #[must_use]
    pub fn set(&mut self, slot: Slot, ma: u16) -> bool {
        let others = self.used() - self.0[slot.index()];
        let fits = ma <= TOTAL_MA - others;
        if fits {
            self.0[slot.index()] = ma;
        }
        fits
    }

    pub fn clear(&mut self, slot: Slot) {
        self.0[slot.index()] = 0;
    }
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn fills_to_the_limit_and_no_further() {
        let mut b = Budget::default();
        assert!(b.set(Slot::Full, 425) && b.set(Slot::Small1, 250) && b.set(Slot::Small2, 125));
        assert_eq!(b.used(), TOTAL_MA);
        assert!(!b.set(Slot::Small3, 1));
        assert!(!b.set(Slot::Small4, u16::MAX));
        assert_eq!(b.used(), TOTAL_MA);
    }

    #[test]
    fn a_new_amount_replaces_the_old_one() {
        let mut b = Budget::default();
        assert!(b.set(Slot::Full, 800) && b.set(Slot::Full, 300));
        assert_eq!(b.used(), 300);
        assert!(!b.set(Slot::Full, 801));
        assert_eq!(b.used(), 300);
        b.clear(Slot::Full);
        assert_eq!(b.used(), 0);
    }
}
