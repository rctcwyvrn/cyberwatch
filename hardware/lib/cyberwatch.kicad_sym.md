# cyberwatch.kicad_sym and cyberwatch.pretty

## Function
Parts that KiCad 10.0.9's own libraries do not provide.

## Interface
- Symbols: `BQ25185DLHR`, `TPS63802DLAR`, `TPS2553DBVR`, `MAX17048G_T10`,
  `Shard_microSD_Tongue`, `SN74CBTLV3125PWR`, `TSOP75238TR`, `TLV74311PDBVR`,
  `ST25R3916B-AQWT`, `TPS61023DRLR`, `ER-OLED0.42-2_FH34SRJ-16S` (display and its connector in one).
- Footprint: `TI_DLA0010A_VSON-HR-10_2x3mm_P0.5mm`, for the TPS63802.
- Footprint: `LED_Everlight_IR26-61C_SideView`, pads from datasheet DIR-0000579 Rev.5. The lens points up the page.
- Footprint: `IR_Vishay_TSOP75xxxTR_SideView`, from Vishay datasheet 82494 Rev.2.4. The lens points up the page and pad 1
  is on the right. The datasheet does not say where the pads sit under the body; they are centred 0.35 mm in from its back.
- Footprint: `LED_Xinglight_XL-0201`, pad 1 cathode. The maker's pads, lengthened from 0.17 to 0.30 mm for JLCPCB's
  0.25 mm minimum. No silkscreen, so lights can sit 0.8 x 1.0 mm apart.
- Footprint: `Hirose_FH34SRJ-16S-0.5SH_1x16-1MP_P0.5mm`, pads from the Hirose catalogue of Nov 2018, page 4. The cable
  enters from the bottom of the page and pad 1 is on the right.
- Footprints for shards: `Shard_microSD_Tongue_L16mm` (contacts and card-shaped
  outline) and `Shard_Body_26x14mm` (full slot) or `Shard_Body_14x10mm`
  (small slot) or `Shard_Body_14x21.5mm` (long small slot) or
  `Shard_Body_26x25mm` (long full slot) for the rest of the outline, board only. Place
  both at the same origin and rotation.
- Footprint: `RFID_Loop_24x24mm`, the RFID shard's printed antenna, made by `shards/rfid/loop.py`.
- Registered in each project as `cyberwatch` through a `${KIPRJMOD}` path.

## Implementation
- Pin numbers come from the datasheet pin tables for these exact packages.
- The footprint follows TI's example board layout 4223750/D. Pad 8 is longer
  than the others (1.3mm) by design.

- The tongue follows Transcend's microSD dimension table. Its origin is the tip,
  on the centreline of the contacts, not of the 11 mm card.

## Assertions
- [ ] Any shard body outline starts at (-7.15, 16) and ends at (5.85, 16) from the
      tongue's origin, so the board outline closes.
- [ ] A different package suffix needs its own symbol: the TPS2553 SOT-23 and
      WSON pin orders differ.
- [ ] Exposed pads (BQ25185 pin 11, MAX17048 pin 9, ST25R3916B pin 33) connect to GND.
