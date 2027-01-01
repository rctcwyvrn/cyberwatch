//! CRC-16/CCITT-FALSE: polynomial 0x1021, start value 0xFFFF.

pub fn crc16(bytes: &[u8]) -> u16 {
    bytes.iter().fold(0xFFFF, |crc, &byte| {
        (0..8).fold(crc ^ (u16::from(byte) << 8), |c, _| {
            if c & 0x8000 != 0 { (c << 1) ^ 0x1021 } else { c << 1 }
        })
    })
}

#[cfg(test)]
mod tests {
    use super::crc16;

    #[test]
    fn matches_the_published_check_value() {
        assert_eq!(crc16(b"123456789"), 0x29B1);
    }
}
