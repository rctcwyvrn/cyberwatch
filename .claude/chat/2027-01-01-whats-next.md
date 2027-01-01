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
