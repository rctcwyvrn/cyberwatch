# Purchase plan

What to order, print and buy, in the order it makes sense. Written 2027-01-01; nothing is ordered or printed yet. Prices and stock are from
2026-12-31, so check them again. Upload details and the checks already done are in `order-notes.md`.

**For the next JLCPCB order, only the fit-test boards (part 1) are ready to go.** The watch board waits for the test
prints and the fit test.

Printed files are in `../case/out/`, all in PETG. Order files are in this folder; never upload from `old-do-not-upload/`.

## 1. Now: test prints and fit test
**Print**
- [ ] `front_shell.stl`, front face down. Check that the buttons flex and the latch clicks.
- [ ] `cap_small.stl`, standing on its closed end. Check that it clicks into the shell.
- [ ] `cap_full.stl`, standing on its closed end. Holds the fit-test board.

**Order from JLCPCB, bare boards:** `2026-12-31-fit-test/gerbers-fit-test.zip`, 2 layers, ENIG, no assembly
- [ ] at 0.6 mm
- [ ] at 0.8 mm

**Buy**
- [ ] 1 or 2 loose Hirose DM3D-SF sockets, to try the boards in
- [ ] M2 x 6 screws: 1 per cap, and 2 for the case later

**Go on when:** the latch and buttons work, and one board thickness holds well in the socket.

## 2. The watch
**Order from JLCPCB, assembled:** `2027-01-02-watch-panel/` (Gerbers, BOM and CPL)
- [ ] 4 layers, 1.6 mm, Standard assembly, top side, "Panel by Customer", 1 design, no added rails
- [ ] Stock checked. Lowest: TSOP75238TR, 771.
- [ ] Every rotation compared with `pin1-reference.png`, above all U13, D1, J1, J5 and J6

Parts cost about $33 per watch, without boards, assembly, fees and shipping.

**Print**
- [ ] `back_shell.stl`, back face down

**Buy, per watch**
- [ ] Waveshare 1.69" **Touch** LCD Module, 240 x 280
- [ ] 12-pin GH 1.25 mm cable, **plugs on both ends, pin 1 to pin 1**. The cable supplied with the display does not fit.
- [ ] Battery "103450", about 2000 mAh, at most 52 mm long, with protection board and **JST PH 2.0 mm** plug, allowed to charge at 770 mA
- [ ] 2 M2 heat-set inserts for a 3.2 mm hole, at most 5 mm long
- [ ] 4 M2 spacers, 3 mm long, and 4 M2 screws, about 7 mm long, for the display
- [ ] Insulating sheet, 0.2 mm, between battery and board
- [ ] Breakaway lanyard

**Before plugging in the battery, check its polarity with a meter.** Sellers wire the plug differently, and the board has no protection against
reversed polarity.

## 3. Text and OLED shards, after the fit test
**Order from JLCPCB, assembled:** `2026-12-31-shard-panel/` (Gerbers, BOM and CPL). One panel gives 1 OLED shard and 2 text badges.
- [ ] Thickness settled by the fit test. The files assume 0.8 mm; if 0.6 mm fits better, review them first.
- [ ] 2 layers, ENIG, Standard assembly, top side, at least 2 panels, "Panel by Customer", 2 designs, no added rails
- [ ] Stock checked. Lowest: TPS61023DRLR, 1,100.
- [ ] Every rotation compared with `pin1-reference.png`

**Print**
- [ ] `cap_led.stl`, 1 per text badge
- [ ] `cap_oled.stl` and `oled_holder.stl`, 1 each per OLED shard

**Buy**
- [ ] 2 displays ER-OLED0.42-2W per OLED shard (buydisplay.com)
- [ ] 1 M2 x 6 screw per shard
- [ ] Thin double-sided tape for the OLEDs
- [ ] Optional: clear sheet, 0.5 mm, about 14.2 x 10.9 mm per text badge window

## 4. Later: RFID shard
The board has no order files yet; they are made after the fit test.

**Optional now, to practise winding the coil**
- [ ] Print `coil_former_base.stl`, `coil_former_lid.stl`, `winding_handle.stl` and `winding_clamp.stl`
- [ ] Enamelled wire, 0.1 mm: about 8 m per coil, plus spare
- [ ] M3 bolt of 25 mm or longer, and a nut
- [ ] A meter that can measure 345 uH

**For the finished shard**
- [ ] Print `cap_rfid.stl`
- [ ] 1 **M2 x 4** screw (not x 6) and 1 plain M2 nut, 1.6 mm thick

## Already owned
- ESP32-S3 development board, to be found. It is for testing Bluetooth, and maybe the display before the watch arrives.
