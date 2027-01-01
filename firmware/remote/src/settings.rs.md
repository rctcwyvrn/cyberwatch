---
name: WatchSettings
---

The settings a user can change, and which values are allowed.

```rust-sig
pub fn with(&self, change: &messages::Settings) -> Result<WatchSettings, &'static str>
pub fn to_message(&self) -> messages::Settings
```

```ensures
fields missing from `change` keep their value
one bad value refuses the whole change
brightness 0 to 100 %, screen off after 0 (never) to 3600 s, name not blank and without control characters
to_message fills in every field
```

```test
(default, brightness 0) => only the brightness changes
(default, brightness 101 and 24-hour clock off) => Err, nothing changes
```

## Implementation
The defaults (60 %, 15 s, 24-hour clock, "cyberwatch") are first guesses, to be settled with the screen design.
