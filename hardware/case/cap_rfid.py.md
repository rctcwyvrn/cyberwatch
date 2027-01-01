# cap_rfid.py

## Function
Cap for the RFID shard (`../shards/rfid/`). Full slot only.

## Interface
- `make()` returns the cap at the origin, opening toward +Y. Same rails, latch and lug as `shard_cap`.
- Before closing: glue a plain M2 nut (1.6 mm thick) over the hole on the board's contact side, with no glue in the thread.
- Slide the shard in, then fit one **M2 x 4** screw from the wearer's side. Not M2 x 6.
- No openings: program the shard the first time and tune the antennas with the cap off.

## Implementation
- There is no post in front of the screw hole. The hole is 13 mm below the shoulder, so the coil and the parts between them
  would hit a post while the shard slides in.
- The front runs 4.3 mm in front of the board's contact side, so a card comes close to the antennas. By calculation the field of
  the printed loop is about 1.8 times as strong there as 10 mm away (estimate).

## Assertions
- [ ] The shard slides in with the nut and the coil fitted (`build_shard_caps.py` sweeps the whole path).
- [ ] Nothing of steel sits in front of or behind the antenna area. The screw and nut are 16 mm above its edge.
- [ ] `RFID_LEN`, `RFID_HOLE` and `RFID_COIL_AT` match `LENGTH`, `HOLE_Y` and the loop's centre in the shard's `geometry.py`.
