//! Cuts a message into Bluetooth packets. Each starts with one byte: bit 7 "last piece", bits 0 to 6 a counter from 0.

pub(crate) const LAST: u8 = 0x80;
pub(crate) const COUNTER: u8 = 0x7F;

pub struct Splitter<'a> {
    rest: Option<&'a [u8]>,
    counter: u8,
}

impl<'a> Splitter<'a> {
    pub fn new(message: &'a [u8]) -> Self {
        Self { rest: Some(message), counter: 0 }
    }

    /// Writes the next packet into `packet`, whose length is the most the connection takes. Returns the part to send, or
    /// `None` when the message is complete. `packet` must hold at least 5 bytes, so that 512 bytes fit in 128 pieces.
    pub fn next<'p>(&mut self, packet: &'p mut [u8]) -> Option<&'p [u8]> {
        assert!(packet.len() >= 5, "packet too small");
        let rest = self.rest?;
        let (piece, after) = rest.split_at(rest.len().min(packet.len() - 1));
        let last = after.is_empty();
        packet[0] = self.counter | if last { LAST } else { 0 };
        packet[1..=piece.len()].copy_from_slice(piece);
        self.rest = (!last).then_some(after);
        self.counter = (self.counter + 1) & COUNTER;
        Some(&packet[..=piece.len()])
    }
}
