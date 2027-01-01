//! The ID record itself. The layout is in `firmware-plan.md`, "Shard ID format, version 1".
use crate::{Kind, Name, crc::crc16};

/// Bytes the record takes, from address 0 of the chip.
pub const LEN: usize = 32;
const MAGIC: [u8; 2] = *b"CW";
const VERSION: u8 = 1;
const USES_SPI: u8 = 1 << 0;
const FULL_SLOT_ONLY: u8 = 1 << 1;

#[derive(Clone, Copy, Debug, PartialEq, Eq)]
pub struct ShardId {
    pub kind: Kind,
    pub revision: u16,
    /// The most the shard ever draws. Never 0.
    pub max_ma: u16,
    pub serial: u32,
    pub uses_spi: bool,
    pub full_slot_only: bool,
    pub name: Name,
}

#[derive(Clone, Copy, Debug, PartialEq, Eq)]
pub enum Error {
    /// A new chip: every byte is 0xFF.
    Blank,
    /// A chip with something else in it.
    NotAShard,
    /// Written by a newer tool than this firmware knows.
    Version(u8),
    Checksum,
    /// The maximum current is 0, which would slip past the power budget.
    NoCurrent,
    Name,
}

impl ShardId {
    pub fn encode(&self) -> Result<[u8; LEN], Error> {
        if self.max_ma == 0 {
            return Err(Error::NoCurrent);
        }
        let mut b = [0; LEN];
        b[0..2].copy_from_slice(&MAGIC);
        b[2] = VERSION;
        b[3] = if self.uses_spi { USES_SPI } else { 0 } | if self.full_slot_only { FULL_SLOT_ONLY } else { 0 };
        b[4..6].copy_from_slice(&u16::from(self.kind).to_le_bytes());
        b[6..8].copy_from_slice(&self.revision.to_le_bytes());
        b[8..10].copy_from_slice(&self.max_ma.to_le_bytes());
        b[10..14].copy_from_slice(&self.serial.to_le_bytes());
        b[14..30].copy_from_slice(self.name.as_bytes());
        let crc = crc16(&b[..30]);
        b[30..].copy_from_slice(&crc.to_le_bytes());
        Ok(b)
    }

    pub fn decode(b: &[u8; LEN]) -> Result<Self, Error> {
        let half = |at: usize| u16::from_le_bytes([b[at], b[at + 1]]);
        if b.iter().all(|&x| x == 0xFF) {
            return Err(Error::Blank);
        }
        if b[0..2] != MAGIC {
            return Err(Error::NotAShard);
        }
        if b[2] != VERSION {
            return Err(Error::Version(b[2]));   // before the checksum, whose place may differ in a later version
        }
        if half(30) != crc16(&b[..30]) {
            return Err(Error::Checksum);
        }
        if half(8) == 0 {
            return Err(Error::NoCurrent);
        }
        let mut name = [0; 16];
        name.copy_from_slice(&b[14..30]);
        Ok(Self {
            kind: half(4).into(),
            revision: half(6),
            max_ma: half(8),
            serial: u32::from_le_bytes([b[10], b[11], b[12], b[13]]),
            uses_spi: b[3] & USES_SPI != 0,
            full_slot_only: b[3] & FULL_SLOT_ONLY != 0,
            name: Name::from_bytes(name).ok_or(Error::Name)?,
        })
    }
}

#[cfg(test)]
mod tests {
    use super::*;

    fn rfid() -> ShardId {
        ShardId { kind: Kind::Rfid, revision: 1, max_ma: 225, serial: 0x0403_0201, uses_spi: true, full_slot_only: true,
                  name: Name::new("RFID").unwrap() }
    }

    /// Puts a correct checksum back after a test changed the bytes.
    fn sealed(mut b: [u8; LEN]) -> [u8; LEN] {
        let crc = crc16(&b[..30]);
        b[30..].copy_from_slice(&crc.to_le_bytes());
        b
    }

    #[test]
    fn layout_is_the_one_in_the_plan() {
        let b = rfid().encode().unwrap();
        assert_eq!(b[..14], [b'C', b'W', 1, 0b11, 3, 0, 1, 0, 225, 0, 1, 2, 3, 4]);
        assert_eq!(b[14..30], *b"RFID\0\0\0\0\0\0\0\0\0\0\0\0");
        assert_eq!(b[30..], crc16(&b[..30]).to_le_bytes());
    }

    #[test]
    fn what_is_written_is_read_back() {
        let plain = ShardId { uses_spi: false, full_slot_only: false, kind: Kind::Other(900), ..rfid() };
        for id in [rfid(), plain] {
            assert_eq!(ShardId::decode(&id.encode().unwrap()), Ok(id));
        }
    }

    #[test]
    fn every_single_flipped_bit_is_noticed() {
        let good = rfid().encode().unwrap();
        for bit in 0..LEN * 8 {
            let mut b = good;
            b[bit / 8] ^= 1 << (bit % 8);
            assert!(ShardId::decode(&b).is_err(), "bit {bit}");
        }
    }

    #[test]
    fn says_why_a_chip_is_not_accepted() {
        let good = rfid().encode().unwrap();
        let with = |at: usize, v: u8| { let mut b = good; b[at] = v; b };
        assert_eq!(ShardId::decode(&[0xFF; LEN]), Err(Error::Blank));
        assert_eq!(ShardId::decode(&[0; LEN]), Err(Error::NotAShard));
        assert_eq!(ShardId::decode(&with(2, 2)), Err(Error::Version(2)));
        assert_eq!(ShardId::decode(&with(20, 1)), Err(Error::Checksum));
        assert_eq!(ShardId::decode(&sealed(with(8, 0))), Err(Error::NoCurrent));
        assert_eq!(ShardId::decode(&sealed(with(14, 7))), Err(Error::Name));
        assert_eq!(ShardId { max_ma: 0, ..rfid() }.encode(), Err(Error::NoCurrent));
    }

    #[test]
    fn unknown_flags_are_ignored() {
        let mut b = rfid().encode().unwrap();
        b[3] |= 0b1000_0000;
        assert_eq!(ShardId::decode(&sealed(b)), Ok(rfid()));
    }
}
