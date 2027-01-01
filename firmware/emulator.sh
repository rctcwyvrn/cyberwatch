#!/usr/bin/env bash
# Start the built firmware in Espressif's emulator. Succeeds when the watch reports that it is ready.
# Builds without the radio, which the emulator does not have. Run inside fw-env: ./emulator.sh [seconds]
set -euo pipefail
cd "$(dirname "$0")"
out=target/xtensa-esp32s3-espidf/release
image=emulator-flash.bin
efuse=emulator-efuse.bin
log=$(mktemp)
trap 'rm -f "$log"' EXIT

(cd watch && cargo build --release --no-default-features)
espflash save-image --chip esp32s3 --flash-size 8mb --merge --bootloader "$out/bootloader.bin" \
  --partition-table watch/partitions.csv "$out/watch" "$image" >/dev/null
# One-time memory as on a real chip: revision 0.3, and factory calibration present (BLK_VERSION_MAJOR = 1). Without the
# second, ESP-IDF calibrates the analog converter at start, which the emulator never answers.
head -c 1024 /dev/zero >"$efuse"
printf '\x0c' | dd of="$efuse" bs=1 seek=38 conv=notrunc status=none
printf '\x01' | dd of="$efuse" bs=1 seek=64 conv=notrunc status=none

qemu-system-xtensa -M esp32s3 -nographic -monitor none -serial "file:$log" \
  -drive "file=$image,if=mtd,format=raw" \
  -drive "file=$efuse,if=none,format=raw,id=efuse" \
  -global driver=nvram.esp32s3.efuse,property=drive,value=efuse &
emulator=$!

result=1
for _ in $(seq $((${1:-20} * 5))); do
  if grep -qE "panicked|Guru Meditation|abort\(\)" "$log"; then break; fi
  if grep -q "cyberwatch ready" "$log"; then result=0; break; fi
  kill -0 "$emulator" 2>/dev/null || break
  sleep 0.2
done
kill "$emulator" 2>/dev/null || true
wait "$emulator" 2>/dev/null || true
cat "$log"
[ "$result" = 0 ] && echo "EMULATOR result: OK" || echo "EMULATOR result: FAILED"
exit "$result"
