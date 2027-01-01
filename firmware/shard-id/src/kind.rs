//! What a shard is, which decides the driver the watch uses.

#[derive(Clone, Copy, Debug, PartialEq, Eq)]
pub enum Kind {
    TextBadge,
    OledPair,
    Rfid,
    /// A valid shard that this firmware has no driver for.
    Other(u16),
}

impl From<u16> for Kind {
    fn from(number: u16) -> Self {
        match number {
            1 => Kind::TextBadge,
            2 => Kind::OledPair,
            3 => Kind::Rfid,
            n => Kind::Other(n),
        }
    }
}

impl From<Kind> for u16 {
    fn from(kind: Kind) -> Self {
        match kind {
            Kind::TextBadge => 1,
            Kind::OledPair => 2,
            Kind::Rfid => 3,
            Kind::Other(n) => n,
        }
    }
}

#[cfg(test)]
mod tests {
    use super::Kind;

    #[test]
    fn every_number_survives_the_round_trip() {
        for n in 0..=u16::MAX {
            assert_eq!(u16::from(Kind::from(n)), n);
        }
    }
}
