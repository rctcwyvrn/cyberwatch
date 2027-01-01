# What's next

## 09:42 What's next
**User:** whats next?
**Asked:** Do you approve the routed RFID board, so I can start planning its cap and coil winding former? (answer pending)
**Did:**
- Read the order notes, session logs and RFID plan; no design files changed.
- Recommended: review the RFID board, test print the case, order the fit test. Noted that the fit test needs a loose DM3D-SF socket, which the order notes don't mention.

## 09:45 RFID board approved; cap plan
**User:** yes
**Asked:** Should the coil stay on its printed former (1, recommended) or be slipped off and glued to the board (2)? And do you approve this plan, with the glued-on nut, so I can model the cap, the former and the winding handle? (answer pending)
**Did:**
- Recorded the board approval in `CLAUDE.md`, `rfid-plan.md` and `rfid.kicad_pcb.md`. Nothing modelled yet.
- Found that the standard cap's screw post would hit parts and the coil while the shard slides in; proposed an M2 nut glued to the board.
- New estimate: about 87 turns for 345 uH, not 94. Plan: wind 95, measure, unwind.

## 09:55 RFID cap, coil former and winding handle
**User:** 1
**Asked:** Do you approve the RFID cap, the coil former and the winding handle? (answer pending)
**Did:**
- Added `cap_rfid.py`, `coil_former.py`, `winding_handle.py` and `low_front.py` with sidecars; both case checks end with OK and the approved caps keep their shape.
- The former is two glued parts (base and lid), so it prints without support. The slide check for this cap now sweeps the whole path.
- Picture in `hardware/case/out/rfid-cap.png`. Nothing printed or ordered.

## 10:00 RFID cap approved
**User:** yes
**Asked:** Should I commit today's work to `main` and push it to the public GitHub repo? And for the firmware: ESP-IDF (recommended) or Arduino? (answers pending)
**Did:**
- Recorded the approval of the cap, coil former and winding handle in `CLAUDE.md`, `README.md` and `rfid-plan.md`.
- RFID order files wait for the fit test.

## 10:05 Commit and push
**User:** yes
**Asked:** ESP-IDF or Arduino for the firmware? (still open; the "yes" was taken as the answer to the commit question)
**Did:**
- Scanned the changes for private details, then committed to `main` and pushed.

## 10:25 Firmware plan
**User:** ESP-IDF, use rust if possible
**Asked:** Do you approve this firmware plan, so I can start with step 1, the tools and a first program in the emulator? (answer pending)
**Did:**
- Rust on ESP-IDF is possible; wrote `firmware/firmware-plan.md` and updated `CLAUDE.md` and `app/app-plan.md`. No code yet.
- Found that the full slot and the small slots must share one SPI controller, and that idle Bluetooth costs about 3.3 mA without a 32 kHz crystal.

## 10:32 Why ESP-IDF and not esp-hal
**User:** why the idf and not the hal?
**Asked:** Should I stay with ESP-IDF and start step 1, or rewrite the plan for `esp-hal`? (answer pending)
**Did:**
- Explained: sleep with Bluetooth connected is the deciding point; `esp-hal` wins on official support and a simpler build.
- Proposed keeping the three hardware-free crates `no_std`, so a later switch stays possible.

## 10:36 Stay with ESP-IDF
**User:** stay with idf
**Did:**
- Plan marked approved, with the `no_std` rule for the three hardware-free crates. Step 1 started.

## 10:20 Firmware step 1 done
**User:** (continued from "stay with idf")
**Asked:** Shall I go on with step 2, the shard ID format and the slot logic with their tests? And should I commit and push step 1? (answers pending)
**Did:**
- Added `firmware/` with a pinned `shell.nix`, the `watch` crate, the flash layout and `emulator.sh`. The program starts in the emulator with 365 KB of RAM free.
- The emulator hung in ESP-IDF's analog calibration; fixed by giving it an eFuse image like a real chip's. `esp32-nimble` builds, and is left out until step 4.

## 10:30 Step 1 approved, step 2 started
**User:** looks good, commit and push
**Did:**
- Committed and pushed the firmware plan and step 1 to `main`. Shard ID layout approved; starting step 2.

## 10:45 Firmware step 2 done
**User:** (continued from "looks good, commit and push")
**Asked:** Is the rule that shards draw less than 100 mA until the watch starts them all right? And should I commit and push step 2? (answers pending)
**Did:**
- Added the `shard-id` and `slot-logic` crates with 22 tests and sidecars. Nothing is connected to hardware yet.
- Changed the plan's power rule: a card being identified counts as 100 mA, or five approved shards could not all start.

## 10:55 Power rules and Protocol Buffers approved
**User:** commit, push, protobufs sound good, power sounds good (note this down in documentation somewhere)
**Did:**
- Wrote `hardware/shards/power-rules.md` and linked it from `CLAUDE.md` and the firmware plan. Committed and pushed step 2.
- Protocol Buffers chosen for the message format; drafting the message list next.

## 11:00 Message list
**User:** (continued from "commit, push, protobufs sound good")
**Asked:** Is anything missing from the first set of messages, or should I build it as written? (answer pending)
**Did:**
- Step 2 and the power rules are on GitHub (`06d9af7`). Wrote `firmware/message-plan.md`; not committed.
- Proposed one Bluetooth service instead of four, and `micropb` for the Rust side.

## 11:20 Firmware step 3 done
**User:** sounds good, continue
**Asked:** Do you have an ESP32-S3 development board, or will you order one? And should I commit and push step 3? (answers pending)
**Did:**
- Added the `link` crate: `cyberwatch.proto`, packet splitting and joining, 10 tests, among them a byte comparison with `protoc`.
- Added "switched off by the user" to `slot-logic`; updated the app, message and firmware plans.

## 11:30 Step 4 without a board
**User:** i have one but i need to find it. commit and push, then start working on the parts that dont need it, mocking as necessary
**Did:**
- Committed and pushed step 3. Starting the request handling and the Bluetooth service, with a made-up watch behind them.

## 12:30 Step 4: request handling and Bluetooth service
**Did:**
- New crate `remote` (requests, answers, events, made-up watch; 13 tests) and, in `watch`, the Bluetooth service, which so far only compiles.
- The emulator run now builds without the radio and checks four requests. It uncovered a stack overflow in the new phone thread: stack raised to 24 KB, end-of-stack trap turned on.

## 13:00 Commit step 4, plan step 5
**User:** yes
**Asked:** "Want me to commit step 4 and push it to `main` on the public GitHub repo, then write the step 5 plan for your review?" Answer: yes
**Did:**
- Committed and pushed step 4. Writing the plan for drivers and screens.
