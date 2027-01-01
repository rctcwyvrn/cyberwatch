Check that a Konnect manufacturing package contains `F_Paste`; for some boards it leaves the solder-paste layer out without a warning.

- Seen on the two shards and their panel (2026-12-31). The watch panel's package did contain it. Cause not found.
- `kicad-cli pcb export gerbers -l F.Paste` gives the missing file with the same coordinates.
