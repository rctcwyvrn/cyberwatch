# text.rs

## Function
The fonts in use, and placing, shortening and wrapping text.

## Interface
- `SMALL`, `NORMAL`, `BOLD`, `LARGE`: Helvetica. `TALL_30`, `TALL_38`, `TALL_50`, `DIGITS`: Logisoso. Each has `width`, `draw` and `capitals`.
- `shorten(text, font, width)` ends in two dots if the text does not fit. `wrap(text, font, width, line)` breaks between words.

## Implementation
- The display has about 8.6 pixels per millimetre, so `SMALL` capitals are 1.6 mm high and `NORMAL` ones 2.2 mm.
- Letters with accents are included. Characters a font lacks, such as emoji, are left out. `DIGITS` has digits and a few signs only.
- Licences: Helvetica is the X11 version, free to use with Adobe's and Digital's copyright notice. Logisoso is by Mathieu Gabiot, under the SIL Open
  Font License according to U8g2's font list; **check both texts before giving the firmware to others**.

## Assertions
- [ ] Any new font has its licence noted here.
- [ ] `shorten` never returns more than `width`.
