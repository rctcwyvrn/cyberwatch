# The RP2350's own core regulator needs one specific, polarity-marked inductor

- Raspberry Pi specifies the 3.3 uH AOTA-B201610S3R3-101-T and its orientation. JLCPCB did not list it on 2026-12-31.
- An ordinary 3.3 uH inductor is not a safe swap. Use an external 1.1 V regulator (RP2350 datasheet Figure 24): VREG_FB to GND,
  VREG_LX open, VREG_VIN and VREG_AVDD still powered.
- Same for RP2354.
