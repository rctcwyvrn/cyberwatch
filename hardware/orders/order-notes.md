# Order notes

Status: files ready, **nothing ordered**. The five-slot watch, exported 2027-01-02, and the 26 mm fit-test shard and the panel with the
OLED and LED shards, exported 2026-12-31.
`old-do-not-upload/` holds the one-slot watch, the 30 mm shard and the watch panel with the old I2C reset.

## Before ordering
1. Print the front shell and one small cap; check the latch and the buttons.
2. Check every part's rotation in JLCPCB's placement preview against `pin1-reference.png` (red dot = pin 1; J1 = pin A1).
   Take extra care with:
   - U13, infrared receiver: the lens must face the board's top edge. Its pad position under the body is a judgement.
   - D1, infrared transmitter: the lens must face the top edge too.
   - J1, USB: the opening must face the board edge. The export turned it by 180 degrees with Konnect's built-in rule.
   - J5 and J6, the side sockets: the openings must face outward.
3. Check stock again.

## Watch board
- Upload from `2027-01-02-watch-panel/`: `gerbers-watch-panel.zip`, `BOM-watch-panel.csv`, `CPL-watch-panel.csv`.
- 4 layers, 1.6 mm, all parts on the top side, 181 placements, 43 part lines.
- Panel 78 x 94 mm with one 62 x 78 mm watch. Choose "Panel by Customer", 1 design, and keep JLCPCB from adding rails.
- Service: JLCPCB **Standard** assembly, because ESP32-S3-MINI-1-N8 and BMI270 are "Standard Only" (read 2026-12-28).
  Standard needs at least 70 x 70 mm (jlcpcb.com/capabilities/pcb-assembly-capabilities, seen again 2026-12-31).
- TP1-TP4 were removed from the BOM by hand: they are bare pads, not parts. A new export brings them back.
- The frame snaps off at five tabs; sand the stubs. Snap gently at the tab between J2 and the S4 socket.

## Fit-test shard
- Upload `2026-12-31-fit-test/gerbers-fit-test.zip`.
- 2 layers, 26 x 30 mm, no parts. Order once at 0.6 mm and once at 0.8 mm, both ENIG.

## Shard panel (one OLED shard, two LED shards)
- **Order after the fit test**: it shows whether 0.6 or 0.8 mm fits the slot. The files assume 0.8 mm.
- Upload from `2026-12-31-shard-panel/`: `gerbers-shard-panel.zip`, `BOM-shard-panel.csv`, `CPL-shard-panel.csv`.
- 2 layers, 0.8 mm, ENIG, all parts on the top side, 333 placements, 16 part lines. Smallest via 0.2 / 0.45 mm.
- Panel 88 x 70 mm. Choose "Panel by Customer", 2 designs, and keep JLCPCB from adding rails.
- Service: JLCPCB **Standard** assembly, at least 2 panels. The 0201 light C3646923 is "Standard Only".
- Buy separately: 2 displays ER-OLED0.42-2W per OLED shard (buydisplay.com).
- In the placement preview, compare every part with `pin1-reference.png`. Take extra care with:
  - D1-D144: the red dot is the cathode, on the side away from the slot contacts, the same for all lights.
  - J2A and J3A: the cable opening must face away from the slot contacts.
  - U1A, U2A, U3A, U1B, U2B, U1C, U2C: pin 1. Konnect has no built-in rotation rule for any of these.
- Export again: Konnect leaves the paste layer (F_Paste) out of this panel and makes no BOM for it. Paste came from
  `kicad-cli pcb export gerbers`, the BOM from the two shards' schematics. J1 is copper only, not a part.
- Checks: design check 0 errors, 0 unconnected; all pads, tracks and vias match the single shards; BOM and placement file
  list the same 333 parts. Konnect says NOT READY only because a panel has no schematic to compare with.
- Stock, lowest first: TPS61023DRLR 1,100; IS31FL3731 2,592 (2 per panel); AT24C02D 6,626; XL-0201SURC 33,020 (288 per panel).
- Verdict: INCOMPLETE until the fit test is done and the rotations are checked in the preview.

## Checks on 2027-01-02, watch panel only
- Change: the I2C switch's reset (U11, R38) moved from U12 P17 to GPIO39. Two tracks added; the old connection and its two vias are gone.
- Design check: 0 errors, 0 unconnected on the board and the panel. Case check: OK, printed parts unchanged.
- Shapes compared with the 2026-12-31 export: mask, paste, silkscreen, outline and unplated holes are the same. Copper differs only by this
  change and the ground fill round it; two plated holes fewer. `F_Paste` is present.
- No part moved or changed, so the BOM, placement file and `pin1-reference.png` are copies of the 2026-12-31 ones (181 parts in both).
- Exported with `kicad-cli`. Stock was not checked again.

## Checks on 2026-12-31
- KiCad design check: 0 errors, 0 unconnected on the watch, the panel and the shard. Konnect pre-order check on the
  watch: READY. On the panel it says NOT READY, only because that folder has no schematic to compare with.
- Panel against the single board: all copper, mask, paste, silkscreen and drill items are present and unchanged. The
  panel adds 3 fiducials, 3 tooling holes and 30 snap-off holes.
- BOM and placement file list the same 181 parts, and every BOM line has a JLCPCB number.
- Stock, lowest first: TSOP75238TR 771; SN74CBTLV3125PWR 1,198 (4 per watch); RV-3028-C7 2,450; DM3D-SF 5,730 (5 per watch).
- Parts cost about $33 per watch at JLCPCB's listed prices, without boards, assembly, fees or shipping.
- Verdict: INCOMPLETE until the rotations are checked in the preview.
