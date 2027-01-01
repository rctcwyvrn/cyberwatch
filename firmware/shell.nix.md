# shell.nix

## Function
Pins every tool for the firmware: compiler, emulator, flashing tool, and what ESP-IDF's build needs.

## Interface
`nix-shell --run "fw-env -c '<command>'"`, or `nix-shell` and then `fw-env` for a shell. x86-64 Linux only.

## Implementation
- Two programs are missing from nixpkgs and are wrapped from Espressif's releases: the Rust fork and the emulator. Both are checked by hash.
- `fw-env` shows programs a standard Linux file layout. ESP-IDF downloads ready-made tools that would not start on NixOS otherwise.
- ESP-IDF, its C compiler and its Python packages are not pinned by Nix. `esp-idf-sys` puts them in `.embuild/`; only the ESP-IDF version is fixed.

## Assertions
- [ ] The Rust version is at least what `esp32-nimble` asks for (1.95 for 0.14).
- [ ] No tool comes from `~/.rustup` or `~/.cargo/bin`.
