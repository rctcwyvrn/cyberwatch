# pictures.rs

## Function
Draws every screen and compares it with the picture in `pictures/`.

## Interface
`cargo test -p screens` fails if a picture changed. After looking at the new ones, `UPDATE_PICTURES=1 cargo test -p screens` writes them.

## Implementation
Some scenes hold the longest possible texts. A second test checks that nothing is drawn outside the rounded corners or within 4 pixels of the sides.

## Assertions
- [ ] Pictures are only updated together with a change that was meant.
- [ ] Every screen and every message has a scene.
