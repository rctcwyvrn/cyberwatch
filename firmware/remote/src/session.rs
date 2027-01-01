//! One phone's connection: packets in, a reply out.
use crate::{Watch, answer, answer::error};
use heapless::Vec;
use link::{Joiner, MAX_MESSAGE, decode_request, encode, messages::{ErrorCode, Reply}};

/// Make a new one for every connection.
#[derive(Debug, Default)]
pub struct Session(Joiner);

impl Session {
    /// Takes one packet. Once a request is complete it is carried out, and the encoded reply comes back. Broken packets are
    /// dropped without a reply, because their number is unknown; the phone's own time limit covers that.
    pub fn packet(&mut self, packet: &[u8], watch: &mut impl Watch) -> Option<Vec<u8, MAX_MESSAGE>> {
        let message = self.0.push(packet).ok()??;
        let reply = match decode_request(message) {
            Ok(request) => answer(&request, watch),
            Err(bad) => Reply { id: bad.id, body: Some(error(ErrorCode::BadValue, "request could not be read")) },
        };
        Some(encode(&reply))
    }
}

#[cfg(test)]
mod tests {
    use super::*;
    use crate::FakeWatch;
    use link::{Splitter, messages::{Request, Request_}};

    fn send(session: &mut Session, watch: &mut FakeWatch, message: &[u8], size: usize) -> Option<Vec<u8, MAX_MESSAGE>> {
        let (mut splitter, mut buffer, mut reply) = (Splitter::new(message), [0; 64], None);
        while let Some(packet) = splitter.next(&mut buffer[..size]) {
            assert!(reply.is_none(), "no reply before the last packet");
            reply = session.packet(packet, watch);
        }
        reply
    }

    #[test]
    fn a_request_in_pieces_gets_one_reply() {
        let (mut s, mut w) = (Session::default(), FakeWatch::default());
        let request = Request { id: 77, body: Some(Request_::Body::GetSettings(Default::default())) };
        for size in [5, 20, 64] {
            let want = encode(&answer(&request, &mut FakeWatch::default()));
            assert_eq!(send(&mut s, &mut w, &encode(&request), size), Some(want));
        }
    }

    #[test]
    fn an_unreadable_request_is_answered_and_the_session_goes_on() {
        let (mut s, mut w) = (Session::default(), FakeWatch::default());
        // number 5, then a field whose stated length runs past the end
        let reply = send(&mut s, &mut w, &[0x08, 5, 0x42, 50], 20).unwrap();
        assert_eq!(reply, encode(&Reply { id: 5, body: Some(error(ErrorCode::BadValue, "request could not be read")) }));
        assert_eq!(s.packet(&[], &mut w), None);
        assert!(send(&mut s, &mut w, &encode(&Request { id: 6, body: None }), 20).is_some());
    }
}
