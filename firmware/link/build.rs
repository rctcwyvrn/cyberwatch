//! Generates the Rust messages from `proto/cyberwatch.proto`, with a fixed size for everything that can grow.
use micropb_gen::{Config, Generator};

fn main() {
    println!("cargo:rerun-if-changed=proto/cyberwatch.proto");
    let mut generator = Generator::new();
    generator.use_container_heapless().suffixed_package_names(false);
    for (field, bytes) in [
        ("ShowText.text", 200),
        ("Error.text", 64),
        ("HelloReply.firmware_version", 24),
        ("HelloReply.watch_name", 20),
        ("Settings.watch_name", 20),
        ("ShardInfo.name", 16),
    ] {
        generator.configure(&format!(".cyberwatch.{field}"), Config::new().max_bytes(bytes));
    }
    generator.configure(".cyberwatch.Status.slots", Config::new().max_len(5));
    let out = std::path::Path::new(&std::env::var("OUT_DIR").unwrap()).join("messages.rs");
    generator.compile_protos(&["proto/cyberwatch.proto"], out).expect("protoc comes from shell.nix");
}
