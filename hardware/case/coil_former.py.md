# coil_former.py

## Function
Former for the RFID shard's hand-wound 125 kHz coil. It stays in the shard and sits on the printed loop.

## Interface
- `base()` and `lid()` are the two printed parts, in their position in the cap. `winding()` is the coil as a plain ring, for checks.
- `square(half, z0, z1, r)`, `CY` and the `Z_*` levels are used by `winding_handle`.

Making the coil:
1. Print both parts flat, the base with its wide flange down. Glue the lid over the base's collar.
2. Clamp the former in the winding handle. Lead the wire's start out through one slit, close to the core.
3. Wind about 95 turns of 0.1 mm enamelled wire, evenly. Lead the end out through the other slit.
4. Lay it on the board and measure. Unwind turn by turn to 345 uH, then fix the winding with a little varnish or glue.
5. Glue the base to the board over the printed loop, slits toward the electronics. Solder the ends to COIL A and COIL B.

## Implementation
- Calculated: about 87 turns, 16 ohm and 7.3 m of wire for 345 uH (estimate; a looser winding needs up to 91).
- Two parts, because one part with both flanges would need support in the winding channel.
- The slits stop 0.45 mm short of the lid's opening, so the lid stays one ring.

## Assertions
- [ ] The flanges stay within 24 mm, clear of the cap's front rails.
- [ ] The winding channel is deeper than `COIL_DEPTH`, so wire never stands out past the flanges.
- [ ] `FORMER_SLIT_X` lines up with TP10 and TP11. KiCad's x is mirrored here.
