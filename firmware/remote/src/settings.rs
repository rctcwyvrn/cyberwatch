//! The settings a user can change, and which values are allowed.
use heapless::String;
use link::messages;

#[derive(Clone, Debug, PartialEq, Eq)]
pub struct WatchSettings {
    pub brightness_percent: u8,
    /// 0: the screen stays on.
    pub screen_off_seconds: u16,
    pub clock_24h: bool,
    pub watch_name: String<20>,
}

impl Default for WatchSettings {
    fn default() -> Self {
        Self { brightness_percent: 60, screen_off_seconds: 15, clock_24h: true, watch_name: String::try_from("cyberwatch").unwrap() }
    }
}

impl WatchSettings {
    /// These settings with the phone's changes. One bad value refuses them all and says which it was.
    pub fn with(&self, change: &messages::Settings) -> Result<Self, &'static str> {
        let mut new = self.clone();
        if let Some(&percent) = change.brightness_percent() {
            new.brightness_percent = percent_value(percent).ok_or("brightness is over 100")?;
        }
        if let Some(&seconds) = change.screen_off_seconds() {
            new.screen_off_seconds = u16::try_from(seconds).ok().filter(|&s| s <= 3600).ok_or("screen time is over 3600")?;
        }
        if let Some(&on) = change.clock_24h() {
            new.clock_24h = on;
        }
        if let Some(name) = change.watch_name() {
            if name.trim().is_empty() || name.chars().any(char::is_control) {
                return Err("name is empty or has control characters");
            }
            new.watch_name = name.clone();
        }
        Ok(new)
    }

    pub fn to_message(&self) -> messages::Settings {
        messages::Settings::default()
            .init_brightness_percent(self.brightness_percent.into())
            .init_screen_off_seconds(self.screen_off_seconds.into())
            .init_clock_24h(self.clock_24h)
            .init_watch_name(self.watch_name.clone())
    }
}

pub(crate) fn percent_value(n: u32) -> Option<u8> {
    u8::try_from(n).ok().filter(|&p| p <= 100)
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn changes_only_what_was_given() {
        let old = WatchSettings::default();
        let new = old.with(&messages::Settings::default().init_brightness_percent(0)).unwrap();
        assert_eq!(new, WatchSettings { brightness_percent: 0, ..old.clone() });
        assert_eq!(old.with(&old.to_message()), Ok(old));
    }

    #[test]
    fn one_bad_value_refuses_everything() {
        let old = WatchSettings::default();
        let change = || messages::Settings::default().init_clock_24h(false);
        assert!(old.with(&change().init_brightness_percent(101)).is_err());
        assert!(old.with(&change().init_screen_off_seconds(3601)).is_err());
        assert!(old.with(&change().init_screen_off_seconds(65_536)).is_err());
        for bad in ["", "  ", "a\nb"] {
            assert!(old.with(&change().init_watch_name(bad.try_into().unwrap())).is_err(), "{bad:?}");
        }
    }
}
