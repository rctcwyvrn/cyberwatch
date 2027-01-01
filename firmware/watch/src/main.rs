//! Start-up of the watch. For now it reports the system's state, to prove the tools and the emulator.
mod memory;

use esp_idf_svc::{log::EspLogger, nvs::EspDefaultNvsPartition, sys};
use std::{thread, time::Duration};

fn main() -> anyhow::Result<()> {
    sys::link_patches();
    EspLogger::initialize_default();

    log::info!("cyberwatch {} on ESP-IDF {}", env!("CARGO_PKG_VERSION"), memory::idf_version());
    let _settings = EspDefaultNvsPartition::take()?;
    let ram = memory::internal();
    log::info!("RAM free {} KB, largest block {} KB", ram.free / 1024, ram.largest / 1024);

    // A second thread, because every later part runs in its own.
    thread::Builder::new().stack_size(4096).spawn(|| log::info!("second thread runs"))?
        .join().map_err(|_| anyhow::anyhow!("second thread failed"))?;

    log::info!("cyberwatch ready");
    loop {
        thread::sleep(Duration::from_secs(1));
    }
}
