//! The 32-byte ID that every shard carries in its memory chip. No hardware access: bytes in, bytes out.
#![no_std]

mod crc;
mod kind;
mod name;
mod record;

pub use kind::Kind;
pub use name::Name;
pub use record::{Error, LEN, ShardId};
