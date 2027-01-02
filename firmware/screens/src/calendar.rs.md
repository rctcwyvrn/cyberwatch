---
name: LocalTime
---

Date, weekday and time of day where the wearer is.

```rust-sig
pub fn new(utc_seconds: u32, offset_minutes: i16) -> LocalTime
pub fn hour12(&self) -> (u8, bool)
```

```ensures
month 1 to 12, day 1 to 31, weekday 0 (Sunday) to 6
hour12 gives 1 to 12, and true from noon
```

```test
(1798761600, 0) => Friday 1 January 2027, 00:00
(1798761600, -60) => Thursday 31 December 2026, 23:00
```

## Implementation
Times before 1970 after the offset count as 1970. The seconds run out in 2106.
