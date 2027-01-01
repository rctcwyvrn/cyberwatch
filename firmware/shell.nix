# Tools for the watch firmware. Run everything inside `nix-shell`, through `fw-env`:
#   nix-shell --run "fw-env -c 'cd watch && cargo build --release'"
# Cargo owns the Rust libraries. esp-idf-sys downloads ESP-IDF and its C compiler into .embuild/ on the first build;
# its version is set in watch/.cargo/config.toml. `fw-env` is a standard Linux file layout, which those programs expect.
{ pkgs ? import (builtins.fetchTarball {
    # nixos-26.11 as of 2027-01-01; bump by taking a new rev + hash.
    url = "https://github.com/NixOS/nixpkgs/archive/32495c760d5d963a175b0048d9447612acc3574f.tar.gz";
    sha256 = "03c502adaal1jwyas3812a7w56gg81b88wxgdc1l4wg6jjg3004x";
  }) {} }:

let
  # Espressif's Rust fork: nixpkgs has no compiler for the ESP32-S3's processor (Xtensa). It also builds for the computer.
  rustVersion = "1.100.0.0";
  release = "https://github.com/esp-rs/rust-build/releases/download/v${rustVersion}";
  rust-esp = pkgs.stdenv.mkDerivation {
    pname = "rust-esp";
    version = rustVersion;
    src = pkgs.fetchurl {
      url = "${release}/rust-${rustVersion}-x86_64-unknown-linux-gnu.tar.xz";
      sha256 = "5a9fad3e2f842dd72719e47e38d58d76dfb8e26074c641083e02d7f66a340a0c";
    };
    librarySource = pkgs.fetchurl {
      url = "${release}/rust-src-${rustVersion}.tar.xz";
      sha256 = "bec4a2e7d914c237391f9dda1f530975d92fda6fb15b3c7ccc3053cb116f9d4e";
    };
    nativeBuildInputs = [ pkgs.autoPatchelfHook ];
    buildInputs = [ pkgs.stdenv.cc.cc.lib pkgs.zlib ];
    dontStrip = true;
    installPhase = ''
      patchShebangs .
      ./install.sh --prefix=$out --disable-ldconfig --without=rust-docs,rust-docs-json-preview
      mkdir library && tar xf $librarySource -C library --strip-components=1
      patchShebangs library
      ./library/install.sh --prefix=$out --disable-ldconfig
    '';
  };

  # Espressif's emulator; the one in nixpkgs does not know the ESP32-S3.
  qemu-esp = pkgs.stdenv.mkDerivation {
    pname = "qemu-esp-xtensa";
    version = "9.2.2-20261109";
    src = pkgs.fetchurl {
      url = "https://github.com/espressif/qemu/releases/download/esp-develop-9.2.2-20261109/qemu-xtensa-softmmu-esp_develop_9.2.2_20261109-x86_64-linux-gnu.tar.xz";
      sha256 = "fbc3bffa9fa71192847969a627a584aabe2e86d85bed4902a096ff06c2b8a815";
    };
    nativeBuildInputs = [ pkgs.autoPatchelfHook ];
    buildInputs = with pkgs; [ stdenv.cc.cc.lib zlib glib pixman libgcrypt libslirp SDL2 ];
    installPhase = "mkdir -p $out && cp -r . $out/";
  };

  fw-env = pkgs.buildFHSEnv {
    name = "fw-env";
    targetPkgs = p: [ rust-esp qemu-esp ] ++ (with p; [
      espflash ldproxy
      protobuf   # makes the code for the messages in link/
      # what ESP-IDF's installer and build expect to find
      git cacert gcc gnumake cmake ninja pkg-config python3 flex bison gperf
      zlib libxml2 openssl libffi libusb1 ncurses stdenv.cc.cc.lib
    ]);
    runScript = "bash";
  };
in
pkgs.mkShell { packages = [ fw-env ]; }
