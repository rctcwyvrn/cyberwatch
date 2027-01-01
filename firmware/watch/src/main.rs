//! Start-up of the watch. The watch behind the Bluetooth service is still made up; no pins are touched.
#[cfg(feature = "radio")]
mod bluetooth;
mod memory;
#[cfg(feature = "radio")]
mod pairing_code;
#[cfg(feature = "radio")]
mod phone;
#[cfg(not(feature = "radio"))]
mod self_check;

use esp_idf_svc::{log::EspLogger, nvs::EspDefaultNvsPartition, sys};
use remote::{FakeWatch, shard};
use shard_id::Kind;
use slot_logic::Slot;
use std::thread;

/// Messages are held on the stack while they are handled. The self-check uses about 14 KB.
const PHONE_STACK: usize = 24 * 1024;

fn main() -> anyhow::Result<()> {
    sys::link_patches();
    EspLogger::initialize_default();

    log::info!("cyberwatch {} on ESP-IDF {}", env!("CARGO_PKG_VERSION"), memory::idf_version());
    let _settings = EspDefaultNvsPartition::take()?;   // also starts the storage that Bluetooth keeps its pairings in
    let ram = memory::internal();
    log::info!("RAM free {} KB, largest block {} KB", ram.free / 1024, ram.largest / 1024);

    let mut watch = FakeWatch::default();
    watch.insert(Slot::Small1, shard(Kind::TextBadge, "text-badge", 166));
    watch.insert(Slot::Full, shard(Kind::OledPair, "oled-pair", 70));
    let phone = thread::Builder::new().stack_size(PHONE_STACK).spawn(move || serve(watch))?;
    phone.join().map_err(|_| anyhow::anyhow!("the phone thread failed"))?
}

#[cfg(feature = "radio")]
fn serve(watch: FakeWatch) -> anyhow::Result<()> {
    phone::serve(watch)
}

#[cfg(not(feature = "radio"))]
fn serve(mut watch: FakeWatch) -> anyhow::Result<()> {
    self_check::run(&mut watch)?;
    let spare = memory::stack_never_used();
    log::info!("phone thread: {spare} of {PHONE_STACK} bytes of stack never used");
    anyhow::ensure!(spare >= PHONE_STACK / 4, "the phone thread's stack is too small");
    log::info!("cyberwatch ready");
    loop {
        thread::park();
    }
}
