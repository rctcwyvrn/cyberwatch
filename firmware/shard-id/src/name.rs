//! A shard's name: 1 to 16 printable ASCII characters, padded with zeros.

pub const NAME_LEN: usize = 16;

#[derive(Clone, Copy, Debug, PartialEq, Eq)]
pub struct Name([u8; NAME_LEN]);

impl Name {
    pub fn new(text: &str) -> Option<Self> {
        let mut bytes = [0; NAME_LEN];
        bytes.get_mut(..text.len())?.copy_from_slice(text.as_bytes());
        Self::from_bytes(bytes)
    }

    pub fn from_bytes(bytes: [u8; NAME_LEN]) -> Option<Self> {
        let end = bytes.iter().position(|&b| b == 0).unwrap_or(NAME_LEN);
        let (text, padding) = bytes.split_at(end);
        let printable = text.iter().all(|b| (b' '..=b'~').contains(b));
        (end > 0 && printable && padding.iter().all(|&b| b == 0)).then_some(Self(bytes))
    }

    pub fn as_bytes(&self) -> &[u8; NAME_LEN] {
        &self.0
    }

    pub fn as_str(&self) -> &str {
        let end = self.0.iter().position(|&b| b == 0).unwrap_or(NAME_LEN);
        core::str::from_utf8(&self.0[..end]).unwrap_or("")   // always ASCII, checked when it was made
    }
}

#[cfg(test)]
mod tests {
    use super::Name;

    #[test]
    fn accepts_one_to_sixteen_characters() {
        assert_eq!(Name::new("x").unwrap().as_str(), "x");
        assert_eq!(Name::new("sixteen letters!").unwrap().as_str(), "sixteen letters!");
    }

    #[test]
    fn rejects_empty_long_and_unprintable_names() {
        for bad in ["", "seventeen letters", "caf\u{e9}", "a\nb", "a\0b"] {
            assert_eq!(Name::new(bad), None, "{bad:?}");
        }
    }
}
