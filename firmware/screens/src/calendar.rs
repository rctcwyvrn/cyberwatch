//! Date and time of day where the wearer is.

#[derive(Clone, Copy, Debug, PartialEq, Eq)]
pub struct LocalTime {
    pub year: u16,
    /// 1 to 12.
    pub month: u8,
    pub day: u8,
    /// 0 is Sunday.
    pub weekday: u8,
    pub hour: u8,
    pub minute: u8,
}

impl LocalTime {
    /// From seconds since 1970 in UTC and the local offset in minutes.
    pub fn new(utc_seconds: u32, offset_minutes: i16) -> Self {
        let minutes = (i64::from(utc_seconds / 60) + i64::from(offset_minutes)).max(0) as u32;
        let (days, minute_of_day) = (minutes / 1440, minutes % 1440);
        // Howard Hinnant's method: count from 1 March 0000, so that the leap day ends a year.
        let d = days + 719_468;
        let (era, day_of_era) = (d / 146_097, d % 146_097);
        let year_of_era = (day_of_era - day_of_era / 1460 + day_of_era / 36_524 - day_of_era / 146_096) / 365;
        let day_of_year = day_of_era - (365 * year_of_era + year_of_era / 4 - year_of_era / 100);
        let m = (5 * day_of_year + 2) / 153;   // 0 is March
        let month = if m < 10 { m + 3 } else { m - 9 };
        Self {
            year: (era * 400 + year_of_era + u32::from(month <= 2)) as u16,
            month: month as u8,
            day: (day_of_year - (153 * m + 2) / 5 + 1) as u8,
            weekday: ((days + 4) % 7) as u8,   // 1970 began on a Thursday
            hour: (minute_of_day / 60) as u8,
            minute: (minute_of_day % 60) as u8,
        }
    }

    /// Hour as on a 12-hour clock, and whether it is after noon.
    pub fn hour12(&self) -> (u8, bool) {
        ((self.hour + 11) % 12 + 1, self.hour >= 12)
    }
}

#[cfg(test)]
mod tests {
    use super::LocalTime;

    fn parts(utc: u32, offset: i16) -> (u16, u8, u8, u8, u8, u8) {
        let t = LocalTime::new(utc, offset);
        (t.year, t.month, t.day, t.weekday, t.hour, t.minute)
    }

    #[test]
    fn known_dates() {   // from `date -u -d @...`
        assert_eq!(parts(1_798_761_600, 0), (2027, 1, 1, 5, 0, 0));
        assert_eq!(parts(1_798_761_600, -60), (2026, 12, 31, 4, 23, 0));
        assert_eq!(parts(1_835_438_340, 0), (2028, 2, 29, 2, 11, 59));
        assert_eq!(parts(1_835_438_340, 330), (2028, 2, 29, 2, 17, 29));
        assert_eq!(parts(4_107_542_400, 0), (2100, 3, 1, 1, 0, 0));
    }

    #[test]
    fn every_day_follows_the_one_before() {
        let mut old = LocalTime::new(0, 0);
        for day in 1..49_000 {
            let new = LocalTime::new(day * 86_400, 0);
            assert_eq!(new.weekday, (old.weekday + 1) % 7);
            let next_day = new.day == old.day + 1 && new.month == old.month;
            assert!(next_day || new.day == 1 && old.day >= 28 && new.month == old.month % 12 + 1, "{old:?} {new:?}");
            old = new;
        }
    }

    #[test]
    fn twelve_hour_clock() {
        let at = |hour| LocalTime { hour, ..LocalTime::new(0, 0) }.hour12();
        assert_eq!([at(0), at(1), at(12), at(13), at(23)], [(12, false), (1, false), (12, true), (1, true), (11, true)]);
    }
}
