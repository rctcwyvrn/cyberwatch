//! Notices what changed on the watch, so that the phone hears of it without asking.
use crate::{Battery, SlotView, Watch, convert};
use link::messages::{Event, Event_};
use slot_logic::Slot;

/// What the phone was told last. Make a new one when a phone connects; it then reports everything once.
#[derive(Debug, Default)]
pub struct Changes {
    battery: Option<Battery>,
    slots: [Option<SlotView>; 5],
}

impl Changes {
    /// The next event to send, or `None` if the phone knows everything. Call it until it gives `None`.
    pub fn next(&mut self, watch: &impl Watch) -> Option<Event> {
        for slot in Slot::ALL {
            let now = watch.slot(slot);
            if self.slots[slot.index()].replace(now) != Some(now) {
                return Some(Event { body: Some(Event_::Body::Slot(convert::slot_status(slot, &now))) });
            }
        }
        let now = watch.battery();
        // The voltage changes all the time, so it alone is no reason.
        if self.battery.is_none_or(|old| (old.percent, old.charging) != (now.percent, now.charging)) {
            self.battery = Some(now);
            return Some(Event { body: Some(Event_::Body::Status(convert::status(watch))) });
        }
        None
    }
}

#[cfg(test)]
mod tests {
    use super::*;
    use crate::{Charging, FakeWatch, shard};
    use shard_id::Kind;

    fn count(changes: &mut Changes, watch: &FakeWatch) -> (usize, usize) {
        let (mut slots, mut status) = (0, 0);
        while let Some(event) = changes.next(watch) {
            match event.body { Some(Event_::Body::Slot(_)) => slots += 1, _ => status += 1 }
        }
        (slots, status)
    }

    #[test]
    fn reports_everything_once_and_then_only_changes() {
        let (mut c, mut w) = (Changes::default(), FakeWatch::default());
        assert_eq!(count(&mut c, &w), (5, 1));
        assert_eq!(count(&mut c, &w), (0, 0));
        w.insert(Slot::Small3, shard(Kind::TextBadge, "text-badge", 166));
        assert_eq!(count(&mut c, &w), (1, 0));
        w.battery.mv -= 5;
        assert_eq!(count(&mut c, &w), (0, 0));
        w.battery.percent -= 1;
        assert_eq!(count(&mut c, &w), (0, 1));
        w.battery.charging = Charging::Charging;
        assert_eq!(count(&mut c, &w), (0, 1));
    }
}
