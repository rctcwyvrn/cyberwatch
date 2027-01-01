# rfid.kicad_sch

## Function
Top sheet of the RFID shard. Holds the four sheets: `slot`, `processor`, `nfc` and `lf125`. Parts and reasons: `rfid-plan.md`.

## Interface
- Sheets are joined only by global labels: `HOST_*` (watch SPI), `NFC_*` (radio chip) and `LF_*` (125 kHz).
- Rails: `+3V3` from the slot, `+1V1` made on `processor`, `3V3_LF` filtered on `lf125`.
- Each part's `LCSC` field is its JLCPCB number. `Rating` holds the voltage, power or dielectric it needs.

## Implementation
- "DNP" in the value means not fitted. KiCad's own do-not-fit setting is not set, so the order files must filter on the value.

## Assertions
- [ ] KiCad's electrical check has no errors and no warnings.
- [ ] No DNP part reaches the order files.
