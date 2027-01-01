//! Messages between the watch and the phone, and how they are cut into Bluetooth packets. No radio access.
#![no_std]

mod codec;
mod join;
mod split;

/// Generated from `proto/cyberwatch.proto`.
#[allow(clippy::all, non_camel_case_types, non_snake_case, non_upper_case_globals, unused)]
mod generated {
    include!(concat!(env!("OUT_DIR"), "/messages.rs"));
}

pub use codec::{BadRequest, Message, decode_request, encode};
pub use generated::cyberwatch as messages;
pub use join::{JoinError, Joiner};
pub use split::Splitter;

/// Raised only when an old app or watch would do something wrong.
pub const PROTOCOL_VERSION: u32 = 1;
/// Largest message in bytes, before it is cut into packets.
pub const MAX_MESSAGE: usize = 512;
