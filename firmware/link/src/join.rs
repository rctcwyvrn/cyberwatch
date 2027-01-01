//! Puts a message back together from Bluetooth packets.
use crate::{MAX_MESSAGE, split::{COUNTER, LAST}};
use heapless::Vec;

#[derive(Clone, Copy, Debug, PartialEq, Eq)]
pub enum JoinError {
    /// A packet without its first byte.
    Empty,
    /// A piece is missing, doubled or out of order. The message is dropped.
    Order,
    TooLong,
}

#[derive(Debug, Default)]
pub struct Joiner {
    message: Vec<u8, MAX_MESSAGE>,
    /// The counter the next piece must have. 0: waiting for a new message.
    expected: u8,
}

impl Joiner {
    /// Adds a packet. Returns the message once it is complete. After an error it waits for the start of a new message.
    pub fn push(&mut self, packet: &[u8]) -> Result<Option<&[u8]>, JoinError> {
        let Some((&head, piece)) = packet.split_first() else {
            self.reset();
            return Err(JoinError::Empty);
        };
        let counter = head & COUNTER;
        if counter == 0 {
            self.reset();   // a new message; an unfinished one is given up
        }
        if counter != self.expected {
            self.reset();
            return Err(JoinError::Order);
        }
        if self.message.extend_from_slice(piece).is_err() {
            self.reset();
            return Err(JoinError::TooLong);
        }
        if head & LAST != 0 {
            self.expected = 0;
            return Ok(Some(&self.message));
        }
        if counter == COUNTER {
            self.reset();
            return Err(JoinError::TooLong);
        }
        self.expected = counter + 1;
        Ok(None)
    }

    /// Forgets a half-received message, for example when the phone disconnects.
    pub fn reset(&mut self) {
        self.message.clear();
        self.expected = 0;
    }
}

#[cfg(test)]
mod tests {
    extern crate std;
    use super::*;
    use crate::Splitter;
    use std::vec::Vec as List;

    fn packets(message: &[u8], size: usize) -> List<List<u8>> {
        let (mut splitter, mut buffer, mut out) = (Splitter::new(message), [0; 600], List::new());
        while let Some(p) = splitter.next(&mut buffer[..size]) {
            out.push(p.to_vec());
        }
        out
    }

    fn message(len: usize) -> List<u8> {
        (0..len).map(|i| (i * 7) as u8).collect()
    }

    #[test]
    fn every_length_survives_every_packet_size() {
        for size in [5, 6, 20, 244, 600] {
            let mut joiner = Joiner::default();
            for len in 0..=MAX_MESSAGE {
                let (sent, all) = (message(len), packets(&message(len), size));
                for p in &all[..all.len() - 1] {
                    assert_eq!(joiner.push(p), Ok(None));
                }
                assert_eq!(joiner.push(all.last().unwrap()), Ok(Some(&sent[..])));
            }
        }
    }

    #[test]
    fn a_lost_doubled_or_swapped_piece_never_gives_a_wrong_message() {
        let (sent, good) = (message(100), packets(&message(100), 20));
        for i in 0..good.len() {
            let (mut lost, mut doubled, mut swapped) = (good.clone(), good.clone(), good.clone());
            lost.remove(i);
            doubled.insert(i, good[i].clone());
            swapped.swap(i, (i + 1) % good.len());
            for broken in [lost, doubled, swapped] {
                let mut joiner = Joiner::default();
                for p in &broken {
                    if let Ok(Some(got)) = joiner.push(p) {
                        assert_eq!(got, sent);
                    }
                }
                let next: List<_> = good.iter().map(|p| joiner.push(p).map(|m| m.map(<[u8]>::to_vec))).collect();
                assert_eq!(next.last(), Some(&Ok(Some(sent.clone()))), "the next message must arrive");
            }
        }
    }

    #[test]
    fn too_much_data_is_refused() {
        let mut joiner = Joiner::default();
        assert_eq!(joiner.push(&[0; 400]), Ok(None));
        let mut second = [0; 200];
        second[0] = 1;
        assert_eq!(joiner.push(&second), Err(JoinError::TooLong));
        assert_eq!(joiner.push(&[]), Err(JoinError::Empty));
    }

    #[test]
    fn a_counter_never_wraps_round_to_a_new_message() {
        let mut joiner = Joiner::default();
        for i in 0..COUNTER {
            assert_eq!(joiner.push(&[i]), Ok(None));
        }
        assert_eq!(joiner.push(&[COUNTER]), Err(JoinError::TooLong));
    }
}
