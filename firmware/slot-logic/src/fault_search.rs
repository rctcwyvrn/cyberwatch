//! Finds which small slot pulls the shared fault line, by switching them off one at a time.
use crate::Slot;

#[derive(Clone, Copy, Debug, PartialEq, Eq)]
pub enum Next {
    /// Switch this slot off, wait, read the line again, and call `next` with it.
    SwitchOff(Slot),
    /// This slot is faulty. It stays off; the slots in `restore` were switched off only for the search.
    Found { faulty: Slot, restore: [Option<Slot>; 4] },
    /// The line is still low with every small slot off, so the fault is on the watch itself.
    Stuck,
    /// The line cleared before anything was switched off.
    Gone,
}

#[derive(Debug)]
pub struct FaultSearch {
    /// Small slots that had power when the search began.
    powered: [Option<Slot>; 4],
    /// How many of `powered` were looked at so far.
    at: usize,
    last_off: Option<Slot>,
}

impl FaultSearch {
    pub fn new(has_power: impl Fn(Slot) -> bool) -> Self {
        Self { powered: Slot::SMALL.map(|s| has_power(s).then_some(s)), at: 0, last_off: None }
    }

    /// `line_low` is the fault line as read after the last step.
    pub fn next(&mut self, line_low: bool) -> Next {
        if !line_low {
            let Some(faulty) = self.last_off else { return Next::Gone };
            let mut restore = self.powered;
            for (i, slot) in restore.iter_mut().enumerate() {
                if i >= self.at || *slot == Some(faulty) {
                    *slot = None;
                }
            }
            return Next::Found { faulty, restore };
        }
        while self.at < self.powered.len() {
            let slot = self.powered[self.at];
            self.at += 1;
            if let Some(slot) = slot {
                self.last_off = Some(slot);
                return Next::SwitchOff(slot);
            }
        }
        Next::Stuck
    }
}

#[cfg(test)]
mod tests {
    use super::*;

    /// Plays the hardware: the line is low while any slot in `faulty` has power.
    fn run(powered: [bool; 4], faulty: [bool; 4]) -> (Next, [bool; 4]) {
        let mut on = powered;
        let mut search = FaultSearch::new(|s| powered[s.index() - 1]);
        loop {
            let low = (0..4).any(|i| on[i] && faulty[i]);
            match search.next(low) {
                Next::SwitchOff(s) => on[s.index() - 1] = false,
                end => {
                    if let Next::Found { restore, .. } = end {
                        restore.iter().flatten().for_each(|s| on[s.index() - 1] = true);
                    }
                    return (end, on);
                }
            }
        }
    }

    #[test]
    fn every_single_fault_is_found_and_the_others_come_back() {
        for mask in 1..16u8 {
            let powered = [0, 1, 2, 3].map(|i| mask & (1 << i) != 0);
            for bad in (0..4).filter(|&i| powered[i]) {
                let faulty = [0, 1, 2, 3].map(|i| i == bad);
                let (end, on) = run(powered, faulty);
                assert!(matches!(end, Next::Found { faulty, .. } if faulty == Slot::SMALL[bad]), "{powered:?} {bad}");
                assert_eq!(on, [0, 1, 2, 3].map(|i| powered[i] && i != bad));
            }
        }
    }

    #[test]
    fn two_faults_are_found_by_two_searches() {
        let faulty = [true, false, true, false];
        let (first, on) = run([true; 4], faulty);
        assert!(matches!(first, Next::Found { faulty: Slot::Small3, .. }));
        let (second, on) = run(on, faulty);
        assert!(matches!(second, Next::Found { faulty: Slot::Small1, .. }));
        assert_eq!(on, [false, true, false, true]);
    }

    #[test]
    fn a_line_that_never_clears_is_not_blamed_on_a_shard() {
        let mut search = FaultSearch::new(|s| s == Slot::Small2);
        assert_eq!(search.next(true), Next::SwitchOff(Slot::Small2));
        assert_eq!(search.next(true), Next::Stuck);
    }

    #[test]
    fn a_fault_that_is_already_gone_blames_nobody() {
        assert_eq!(FaultSearch::new(|_| true).next(false), Next::Gone);
    }
}
