//! The watch's own types to message types and back.
use crate::{Charging, SlotView, Watch};
use link::messages::{self, ShardInfo, SlotId, SlotState, SlotStatus, Status};
use slot_logic::{Refusal, Slot, State};

pub fn slot_from(id: SlotId) -> Option<Slot> {
    Slot::ALL.into_iter().find(|&slot| slot_id(slot) == id)
}

pub fn slot_id(slot: Slot) -> SlotId {
    match slot {
        Slot::Full => SlotId::Full,
        Slot::Small1 => SlotId::Small1,
        Slot::Small2 => SlotId::Small2,
        Slot::Small3 => SlotId::Small3,
        Slot::Small4 => SlotId::Small4,
    }
}

pub fn slot_status(slot: Slot, view: &SlotView) -> SlotStatus {
    let (state, refusal) = match view.state {
        State::Empty => (SlotState::Empty, None),
        State::Identifying => (SlotState::Identifying, None),
        State::Running => (SlotState::Running, None),
        State::SwitchedOff => (SlotState::SwitchedOff, None),
        State::Fault => (SlotState::Fault, None),
        State::Refused(why) => (SlotState::Refused, Some(match why {
            Refusal::Budget => messages::Refusal::Budget,
            Refusal::TooMuchForSlot => messages::Refusal::TooMuchForSlot,
            Refusal::NeedsFullSlot => messages::Refusal::NeedsFullSlot,
        })),
    };
    let mut status = SlotStatus::default().init_slot(slot_id(slot)).init_state(state);
    if let Some(why) = refusal {
        status.set_refusal(why);
    }
    if let Some(id) = &view.shard {
        status.set_shard(ShardInfo {
            kind: u16::from(id.kind).into(),
            revision: id.revision.into(),
            serial: id.serial,
            max_ma: id.max_ma.into(),
            name: id.name.as_str().try_into().unwrap_or_default(),   // both hold 16 bytes
        });
    }
    status
}

pub fn status(watch: &impl Watch) -> Status {
    let battery = watch.battery();
    Status {
        battery_percent: battery.percent.into(),
        battery_mv: battery.mv.into(),
        charging: match battery.charging {
            Charging::Unknown => messages::Charging::Unknown,
            Charging::OnBattery => messages::Charging::OnBattery,
            Charging::Charging => messages::Charging::Charging,
            Charging::Full => messages::Charging::Full,
            Charging::Fault => messages::Charging::Fault,
        },
        time_is_set: watch.time_is_set(),
        shards_ma: watch.shards_ma().into(),
        slots: Slot::ALL.iter().map(|&slot| slot_status(slot, &watch.slot(slot))).collect(),
    }
}
