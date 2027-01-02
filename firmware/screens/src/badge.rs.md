# badge.rs

## Function
The watch's name, for others to read while it hangs.

## Interface
`draw_badge(name, target)`.

## Implementation
One word per line, all in the largest font in which each fits. It is not part of `Ui`, because the watch decides whether the badge or nothing is shown.

## Assertions
- [ ] Shows nothing but the name: strangers read it.
