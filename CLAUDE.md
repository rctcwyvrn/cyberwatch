# cyberwatch

A lanyard-worn ESP32-S3 device with five microSD-style slots for expansion boards ("shards"). This file holds the rules
that span several files. Details live in the sidecar beside each file (`<file>.md`); read it before changing the file.

## State (2027-01-01)

Design files only. Nothing is ordered, printed or measured, and there is no app code. The firmware only starts up so far.

| Piece | State | Next |
|---|---|---|
| Watch board, `hardware/watch/` | routed, approved | order after the checks in `order-notes.md` |
| Case and standard caps, `hardware/case/` | modelled, approved | test print of the front shell and one small cap |
| `fit-test` shard | order files ready | order in 0.6 and 0.8 mm; decides the thickness of every shard |
| `text-badge`, `oled-pair` shards | boards, caps and panel files done | order after the fit test |
| `rfid` shard | board, cap and coil former approved | order files, after the fit test |
| Android app, `app/app-plan.md` | plan only; message format done in `firmware/link/` | app with screens 1 to 3 |
| Firmware, `firmware/firmware-plan.md` | ESP-IDF in Rust; steps 1 to 3 done, step 4 half: requests from the phone are answered with a made-up watch; the Bluetooth part only compiles | try Bluetooth on an ESP32-S3 development board |

Update this table when a piece changes state.

## Layout

- `firmware/`: Cargo workspace for the watch, with its own `shell.nix`. `.embuild/` and `target/` are generated.
- `hardware/watch/`: main board. `watch.kicad_sch` has the sheets `power`, `mcu`, `display`, `shard_slot` (full slot),
  `sensors` and `small_slots`, which uses `small_slot` four times.
- `hardware/lib/`: shared symbols and footprints, registered in every project as `cyberwatch`.
- `hardware/shards/<name>/`: one KiCad project per shard.
- `hardware/case/`: FreeCAD scripts. `params.py` is the only place for case dimensions; `out/` is generated.
- `hardware/watch-panel/`, `hardware/shard-panel/`: snap-off frames for JLCPCB, generated from the boards.
- `hardware/orders/`: exported order files and `order-notes.md`. Never upload from `old-do-not-upload/`.
- `hardware/backups/`, `hardware/drafts/`: old versions and experiments, kept as a record. Do not edit or build on them.
- `.claude/lessons/`: tool quirks and past mistakes. `.claude/chat/`: session logs. Both are public.

**Current plans:** `watch/five-slot-plan.md`, `case/case-plan-five-slots.md`, `shards/rfid/rfid-plan.md`.
**Partly out of date:** `case/case-plan.md` (one-slot case) and the order of work in `shards/signal-and-rfid-plan.md`.

## Changing KiCad files

- Change schematics, boards, libraries and library tables through the Konnect MCP tools, never as text. Load the `konnect`
  skill first. `.mcp.json` registers the server and `konnect.toml` points it at KiCad's socket.
- Live board edits need KiCad running. Open `watch.kicad_pro`, then the board editor from that window. Run one KiCad only.
- Library paths must be relative: `${KIPRJMOD}/../../lib/...` in a shard, `${KIPRJMOD}/../lib/...` one level up. Konnect
  writes an absolute path if given one.
- After Konnect's `update_pcb_from_schematic`, run KiCad's own *Update Footprints from Library* and *Update PCB from
  Schematic*. Konnect drops keep-outs, `smd` attributes, 3D models and LCSC numbers.

### Generated boards

Hand edits to these are lost. Change the source, run it again with KiCad closed, and check the result.

| Board | Source |
|---|---|
| `shards/text-badge` | `make_layout.py`, `routes.py` |
| `shards/oled-pair` | `oled_layout.py`, `oled-pair.ses` |
| `shards/rfid` | `make_layout.py` and its helpers, `tracks.csv` |
| `watch-panel` | `make_panel.py`, from the watch board |
| `shard-panel` | `make_shard_panel.py`, from `oled-pair` and `text-badge` |

The scripts need a Python with KiCad's `pcbnew` module, and most need `KICAD10_FOOTPRINT_DIR`. The sidecars give the
arguments. The watch and `fit-test` boards are edited directly.

### What a change drags along

- **Watch board:** rebuild `watch-panel`, rerun the case check, export new order files.
- **Moved socket, button, USB, infrared part or hole:** also update the matching values in `case/params.py`.
- **`text-badge` or `oled-pair` board:** rebuild `shard-panel`, rerun `build_shard_caps.py`, export new order files.
- **`small_slot.kicad_sch`:** the edit applies to all four small slots.

## Checks

Run from the repo root:

```sh
# Schematic and board; repeat for shards/<name>/<name>
kicad-cli sch erc --severity-all -o /tmp/erc.rpt hardware/watch/watch.kicad_sch
kicad-cli pcb drc --severity-all --schematic-parity -o /tmp/drc.rpt hardware/watch/watch.kicad_pcb

# Case; both must end with "CHECK result: OK"
(cd hardware/case && freecadcmd build.py)
(cd hardware/case && freecadcmd build_shard_caps.py)
```

The case scripts overwrite `hardware/case/out/`.

Firmware, from `firmware/`. The first build downloads ESP-IDF; the emulator run must end with "EMULATOR result: OK":

```sh
nix-shell --run "fw-env -c 'cd watch && cargo build --release'"
nix-shell --run "fw-env -c ./emulator.sh"
nix-shell --run "fw-env -c 'cargo test'"                      # all crates but watch; screens compares pictures
```

Expected with KiCad 10.0.9: 0 errors and 0 unconnected items everywhere, plus these known warnings. Look into anything new.

| Project | ERC | DRC | Parity |
|---|---|---|---|
| `watch` | 1 | 6 (silkscreen) | 6 |
| `fit-test` | 0 | 9 (library mismatch) | 10 |
| `rfid` | 0 | 1 (silkscreen) | 14 |
| `text-badge` | 0 | 0 | 1 |
| `oled-pair` | 0 | 0 | 1 |

KiCad's checks miss vias inside solder pads and a missing paste layer in the export. Check both separately.

## Rules every design must keep

### Worn on a lanyard
- It hangs from the neck and is not a wrist watch. The screen faces out; all watch parts are on `F.Cu`, facing the chest.
- KiCad's view of the watch is the device seen from behind, so left and right swap when worn.
- Infrared parts must look out of the top edge. Check which way any optical part looks.

### Slots
| | Full | Small (x4) |
|---|---|---|
| Widest shard beside the case | 26 mm | 14 mm |
| 3.3 V supply, nominal | 425 mA | 250 mA |
| Data | own SPI and I2C | shared SPI, one slot at a time; switched I2C |

- Contact order, the same in every slot: DAT3 = CS, CMD = MOSI, CLK = SCK, DAT0 = MISO, DAT1 = SDA, DAT2 = SCL.
- A shard draws less than 100 mA until the watch starts it, and at most 382 mA (full) or 219 mA (small):
  `hardware/shards/power-rules.md`.
- Every shard has an ID EEPROM at I2C 0x50. Shards must not use 0x15, 0x20, 0x36, 0x52, 0x68 or 0x70.
- Pull-ups on slot signals go to that slot's switched supply, never to `+3V3`.
- A shard with its own power source must never feed the watch's 3.3 V.
- Shards slide in, so check the whole path, not only the seated position.
- The fit-test shard has not been tried, so shard thickness (0.6 or 0.8 mm) is an assumption. Files use 0.8 mm.

### Watch board
- 4 layers. `In1.Cu` (GND) and `In2.Cu` (+3V3) stay unbroken, with no tracks.
- No parts on `B.Cu`: the battery sits there.
- No copper, parts, battery or screws in the antenna strip (x < 73.5, y 79.3 to 124.7 in KiCad).
- GPIO3, 45 and 46 stay unconnected. There are no spare GPIOs.

### Firmware
- All small slots off and isolated at start. The control chip (TCA9535) keeps its state when only the ESP32 restarts.
- Before cutting a slot's power, disconnect its signals: raise `OE_N` and close the I2C branch on small slots, or set the
  pins to high impedance on the full slot.
- Cap all shards together at about 800 mA.
- Never run the RFID shard's two antennas together.

## Parts and ordering

- Boards are assembled by JLCPCB. Check stock and the part page before choosing a part: one "Standard Only" part, or any 0201
  part, means Standard assembly and a panel of at least 70 x 70 mm.
- Ordering costs money and is the user's step. Prepare files, never place an order.
- After exporting, check that `F_Paste` is present and that the BOM and placement file list the same parts. Record the
  result and the date in `order-notes.md`.

## Working here

- Work in steps, with the user's review between them: plan, schematic, placement, routing, cap, order files.
- Before replacing an approved design, copy it to `hardware/backups/<date>-<reason>/`.
- New code files get a sidecar, and a sidecar changes together with its file. If the two disagree on an assertion, ask which is right.
- Mark estimates and untested ideas as such, and date anything read from a web page or stock list.
- `firmware/shell.nix` covers the firmware only. KiCad, FreeCAD and Konnect come from the user's own system setup.
- The repo is public. Keep private details, credentials and absolute home paths out of files and session logs.
