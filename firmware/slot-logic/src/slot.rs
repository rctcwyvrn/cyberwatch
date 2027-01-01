//! The five slots and what their power switches allow.

#[derive(Clone, Copy, Debug, PartialEq, Eq)]
pub enum Slot {
    Full,
    Small1,
    Small2,
    Small3,
    Small4,
}

impl Slot {
    pub const ALL: [Slot; 5] = [Slot::Full, Slot::Small1, Slot::Small2, Slot::Small3, Slot::Small4];
    pub const SMALL: [Slot; 4] = [Slot::Small1, Slot::Small2, Slot::Small3, Slot::Small4];

    pub const fn index(self) -> usize {
        self as usize
    }

    /// What the switch is sure to deliver before it may cut off. A shard must not need more.
    pub const fn guaranteed_ma(self) -> u16 {
        match self { Slot::Full => 382, _ => 219 }
    }

    /// Where the switch usually cuts off. Counted for anything that does not say what it draws.
    pub const fn nominal_ma(self) -> u16 {
        match self { Slot::Full => 425, _ => 250 }
    }
}
