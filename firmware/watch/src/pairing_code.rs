//! The six-digit code that a phone must enter to pair.
use esp_idf_svc::sys;

const CODES: u32 = 1_000_000;

/// A new random code. The chip's random numbers are only truly random while the radio is on, which it is during pairing.
pub fn new() -> u32 {
    loop {
        // SAFETY: reads a hardware register; no conditions.
        let n = unsafe { sys::esp_random() };
        if n < u32::MAX - u32::MAX % CODES {   // the rest would make low codes more likely
            return n % CODES;
        }
    }
}
