atopile 0.15.9 cannot read a `.kicad_pcb` once KiCad 10 has saved it, so it cannot share a live board with Konnect, which requires KiCad 10.

Tested 2026-12-28 with nixpkgs atopile 0.15.9 and KiCad 10.0.9 on three of
atopile's own sample boards. The v9 files (20241229) parsed; after
`kicad-cli pcb upgrade --force` (20260206) all three failed on the layer
`tenting` field. atopile has also soft-deprecated the local 0.15 line in favour
of its hosted 0.16 app. Recheck if a newer local release appears.
