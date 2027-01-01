//! How much internal RAM is left, and which ESP-IDF this is.
use esp_idf_svc::sys;
use std::ffi::CStr;

pub struct Ram {
    pub free: usize,
    pub largest: usize,
}

pub fn internal() -> Ram {
    // SAFETY: both calls only read the heap's own records.
    unsafe {
        Ram {
            free: sys::heap_caps_get_free_size(sys::MALLOC_CAP_INTERNAL),
            largest: sys::heap_caps_get_largest_free_block(sys::MALLOC_CAP_INTERNAL),
        }
    }
}

pub fn idf_version() -> &'static str {
    // SAFETY: ESP-IDF returns a fixed, zero-terminated string.
    unsafe { CStr::from_ptr(sys::esp_get_idf_version()) }.to_str().unwrap_or("unknown")
}
