//! Messages to bytes and back.
use crate::{MAX_MESSAGE, messages::{Event, Reply, Request}};
use heapless::Vec;
use micropb::{MessageDecode, MessageEncode, PbEncoder, size::max_encoded_size};

// Checked while compiling: no message can outgrow the buffers.
const _: () = assert!(max_encoded_size::<Request>() <= MAX_MESSAGE);
const _: () = assert!(max_encoded_size::<Reply>() <= MAX_MESSAGE);
const _: () = assert!(max_encoded_size::<Event>() <= MAX_MESSAGE);

/// What the watch or the phone sends as one message.
pub trait Message: MessageEncode {}
impl Message for Request {}
impl Message for Reply {}
impl Message for Event {}

pub fn encode(message: &impl Message) -> Vec<u8, MAX_MESSAGE> {
    let mut encoder = PbEncoder::new(Vec::new());
    // Cannot fail: the largest possible message fits, see above.
    message.encode(&mut encoder).expect("message larger than MAX_MESSAGE");
    encoder.into_writer()
}

/// A request that could not be read. `id` is its number if that much was readable, or 0.
#[derive(Clone, Copy, Debug, PartialEq, Eq)]
pub struct BadRequest {
    pub id: u32,
}

/// Reads a request. One that this firmware does not know has the body `None`.
pub fn decode_request(bytes: &[u8]) -> Result<Request, BadRequest> {
    let mut request = Request::default();
    match request.decode_from_bytes(bytes) {
        Ok(()) => Ok(request),
        Err(_) => Err(BadRequest { id: request.id }),
    }
}
