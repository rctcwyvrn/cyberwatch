//! Checks a request, carries it out, and gives the reply.
use crate::{Screen, ShownText, Watch, convert, settings::percent_value};
use link::messages::{self, ErrorCode, HelloReply, Reply, Reply_, Request, Request_, SetTime, ShowText};
use link::PROTOCOL_VERSION;
use shard_id::Kind;
use slot_logic::{Slot, State};

type Refused = (ErrorCode, &'static str);
type Answer = Result<Reply_::Body, Refused>;

/// Earlier times are mistakes: 2027-01-01 00:00 UTC.
const EARLIEST: u32 = 1_798_761_600;
const MAX_SCROLL: u8 = 200;

pub fn answer(request: &Request, watch: &mut impl Watch) -> Reply {
    use Request_::Body::*;
    let result = match &request.body {
        None => Err((ErrorCode::UnknownRequest, "this firmware does not know the request")),
        Some(Hello(_)) => hello(watch),
        Some(GetStatus(_)) => Ok(Reply_::Body::Status(convert::status(watch))),
        Some(SetTime(t)) => set_time(t, watch),
        Some(GetSettings(_)) => Ok(Reply_::Body::Settings(watch.settings().to_message())),
        Some(SetSettings(change)) => set_settings(change, watch),
        Some(SetSlotPower(p)) => set_slot_power(p.slot, p.on, watch),
        Some(ShowText(t)) => show_text(t, watch),
        Some(ClearText(c)) => text_shard(c.slot, watch).map(|(slot, _)| { watch.clear_text(slot); ok() }),
    };
    Reply { id: request.id, body: Some(result.unwrap_or_else(|(code, text)| error(code, text))) }
}

pub(crate) fn error(code: ErrorCode, text: &str) -> Reply_::Body {
    Reply_::Body::Error(messages::Error { code, text: text.try_into().unwrap_or_default() })
}

fn ok() -> Reply_::Body {
    Reply_::Body::Ok(messages::Ok {})
}

fn hello(watch: &impl Watch) -> Answer {
    Ok(Reply_::Body::Hello(HelloReply {
        protocol_version: PROTOCOL_VERSION,
        firmware_version: watch.firmware_version().try_into().unwrap_or_default(),
        watch_name: watch.settings().watch_name,
    }))
}

fn set_time(t: &SetTime, watch: &mut impl Watch) -> Answer {
    let offset = i16::try_from(t.local_offset_minutes).ok().filter(|m| (-12 * 60..=14 * 60).contains(m));
    match offset {
        Some(offset) if t.utc_seconds >= EARLIEST => { watch.set_time(t.utc_seconds, offset); Ok(ok()) }
        Some(_) => Err((ErrorCode::BadValue, "time is before 2027")),
        None => Err((ErrorCode::BadValue, "no such time zone")),
    }
}

fn set_settings(change: &messages::Settings, watch: &mut impl Watch) -> Answer {
    let new = watch.settings().with(change).map_err(|why| (ErrorCode::BadValue, why))?;
    if !watch.store_settings(&new) {
        return Err((ErrorCode::Internal, "settings could not be stored"));
    }
    Ok(Reply_::Body::Settings(new.to_message()))
}

fn known_slot(id: messages::SlotId) -> Result<Slot, Refused> {
    convert::slot_from(id).ok_or((ErrorCode::BadValue, "no such slot"))
}

/// Asking for what is already so is fine, because the phone may repeat a request whose reply was lost.
fn set_slot_power(id: messages::SlotId, on: bool, watch: &mut impl Watch) -> Answer {
    let slot = known_slot(id)?;
    match (watch.slot(slot).state, on) {
        (State::Empty, _) => return Err((ErrorCode::WrongSlotState, "slot is empty")),
        (State::Identifying | State::Running, true) | (State::SwitchedOff, false) => {}
        _ => watch.set_slot_power(slot, on),
    }
    Ok(ok())
}

/// The slot, and whether its shard has two screens.
fn text_shard(id: messages::SlotId, watch: &impl Watch) -> Result<(Slot, bool), Refused> {
    let slot = known_slot(id)?;
    let view = watch.slot(slot);
    if view.state != State::Running {
        return Err((ErrorCode::WrongSlotState, "no running shard in this slot"));
    }
    match view.shard.map(|id| id.kind) {
        Some(Kind::TextBadge) => Ok((slot, false)),
        Some(Kind::OledPair) => Ok((slot, true)),
        _ => Err((ErrorCode::NotSupported, "this shard shows no text")),
    }
}

fn show_text(t: &ShowText, watch: &mut impl Watch) -> Answer {
    let bad = |why| (ErrorCode::BadValue, why);
    let (slot, two_screens) = text_shard(t.slot, watch)?;
    let screen = match (t.screen, two_screens) {
        (messages::Screen::Unknown, false) => Screen::Only,
        (messages::Screen::Left, true) => Screen::Left,
        (messages::Screen::Right, true) => Screen::Right,
        _ => return Err(bad("this shard has no such screen")),
    };
    if t.text.is_empty() || t.text.chars().any(char::is_control) {
        return Err(bad("text is empty or has control characters"));
    }
    let scroll_speed = u8::try_from(t.scroll_speed).ok().filter(|&s| s <= MAX_SCROLL).ok_or(bad("scroll speed is over 200"))?;
    let brightness_percent = percent_value(t.brightness_percent).ok_or(bad("brightness is over 100"))?;
    watch.show_text(slot, ShownText { screen, text: t.text.clone(), scroll_speed, brightness_percent });
    Ok(ok())
}

#[cfg(test)]
mod tests {
    use super::*;
    use crate::{FakeWatch, shard};
    use link::messages::SlotId;
    use slot_logic::Refusal;

    fn ask(watch: &mut FakeWatch, body: Request_::Body) -> Reply_::Body {
        let reply = answer(&Request { id: 9, body: Some(body) }, watch);
        assert_eq!(reply.id, 9);
        reply.body.expect("every reply has a body")
    }

    fn code(body: Reply_::Body) -> Option<ErrorCode> {
        match body { Reply_::Body::Error(e) => { assert!(!e.text.is_empty()); Some(e.code) } _ => None }
    }

    fn text(slot: SlotId, screen: messages::Screen) -> ShowText {
        ShowText { slot, screen, text: "hi".try_into().unwrap(), scroll_speed: 20, brightness_percent: 50 }
    }

    #[test]
    fn hello_and_status_describe_the_watch() {
        let mut w = FakeWatch::default();
        w.insert(Slot::Small1, shard(Kind::TextBadge, "text-badge", 166));
        let Reply_::Body::Hello(h) = ask(&mut w, Request_::Body::Hello(Default::default())) else { panic!() };
        assert_eq!((h.protocol_version, h.watch_name.as_str()), (PROTOCOL_VERSION, "cyberwatch"));
        assert!(!h.firmware_version.is_empty());
        let Reply_::Body::Status(s) = ask(&mut w, Request_::Body::GetStatus(Default::default())) else { panic!() };
        assert_eq!((s.slots.len(), s.shards_ma, s.time_is_set), (5, 166, false));
        assert_eq!(s.slots[1].slot, SlotId::Small1);
        assert_eq!(s.slots[1].shard().unwrap().name.as_str(), "text-badge");
        assert_eq!(s.slots[0].shard(), None);
    }

    #[test]
    fn time_is_checked_before_it_is_set() {
        let mut w = FakeWatch::default();
        let mut set = |utc_seconds, local_offset_minutes| {
            let c = code(ask(&mut w, Request_::Body::SetTime(SetTime { utc_seconds, local_offset_minutes })));
            (c, core::mem::take(&mut w.time))
        };
        assert_eq!(set(EARLIEST - 1, 0), (Some(ErrorCode::BadValue), None));
        assert_eq!(set(EARLIEST, 841), (Some(ErrorCode::BadValue), None));
        assert_eq!(set(EARLIEST, 65_536), (Some(ErrorCode::BadValue), None));
        assert_eq!(set(EARLIEST, -210), (None, Some((EARLIEST, -210))));
    }

    #[test]
    fn slot_power_goes_off_and_on_and_may_be_repeated() {
        let mut w = FakeWatch::default();
        w.insert(Slot::Full, shard(Kind::OledPair, "oled-pair", 70));
        let mut power = |id, on| {
            let c = code(ask(&mut w, Request_::Body::SetSlotPower(messages::SetSlotPower { slot: id, on })));
            (c, w.slot(Slot::Full).state)
        };
        assert_eq!(power(SlotId::Full, false), (None, State::SwitchedOff));
        assert_eq!(power(SlotId::Full, false), (None, State::SwitchedOff));
        assert_eq!(power(SlotId::Full, true), (None, State::Running));
        assert_eq!(power(SlotId::Full, true), (None, State::Running));
        assert_eq!(power(SlotId::Small1, true).0, Some(ErrorCode::WrongSlotState));
        assert_eq!(power(SlotId::Unknown, true).0, Some(ErrorCode::BadValue));
        assert_eq!(power(SlotId(99), true).0, Some(ErrorCode::BadValue));
    }

    #[test]
    fn a_refused_shard_shows_its_reason() {
        let mut w = FakeWatch::default();
        w.insert(Slot::Small1, shard(Kind::Rfid, "rfid", 225));
        let Reply_::Body::Status(s) = ask(&mut w, Request_::Body::GetStatus(Default::default())) else { panic!() };
        assert_eq!(w.slot(Slot::Small1).state, State::Refused(Refusal::TooMuchForSlot));
        assert_eq!(s.slots[1].refusal(), &messages::Refusal::TooMuchForSlot);
    }

    #[test]
    fn text_needs_a_running_shard_with_that_screen() {
        use messages::Screen as S;
        let mut w = FakeWatch::default();
        w.insert(Slot::Full, shard(Kind::OledPair, "oled-pair", 70));
        w.insert(Slot::Small1, shard(Kind::TextBadge, "text-badge", 166));
        w.insert(Slot::Small2, shard(Kind::Other(77), "gps", 50));
        for (slot, screen, want) in [
            (SlotId::Full, S::Left, None), (SlotId::Full, S::Right, None), (SlotId::Full, S::Unknown, Some(ErrorCode::BadValue)),
            (SlotId::Small1, S::Unknown, None), (SlotId::Small1, S::Left, Some(ErrorCode::BadValue)),
            (SlotId::Small2, S::Unknown, Some(ErrorCode::NotSupported)), (SlotId::Small3, S::Unknown, Some(ErrorCode::WrongSlotState)),
        ] {
            assert_eq!(code(ask(&mut w, Request_::Body::ShowText(text(slot, screen)))), want, "{slot:?} {screen:?}");
        }
        assert_eq!(w.text(Slot::Small1, Screen::Only).unwrap().text, "hi");
        assert_eq!(code(ask(&mut w, Request_::Body::ClearText(messages::ClearText { slot: SlotId::Small1 }))), None);
        assert_eq!(w.text(Slot::Small1, Screen::Only), None);
    }

    #[test]
    fn text_values_out_of_range_are_refused() {
        let mut w = FakeWatch::default();
        w.insert(Slot::Small1, shard(Kind::TextBadge, "text-badge", 166));
        let good = text(SlotId::Small1, messages::Screen::Unknown);
        for bad in [
            ShowText { text: "".try_into().unwrap(), ..good.clone() }, ShowText { text: "a\tb".try_into().unwrap(), ..good.clone() },
            ShowText { scroll_speed: 201, ..good.clone() }, ShowText { scroll_speed: 256, ..good.clone() },
            ShowText { brightness_percent: 101, ..good.clone() },
        ] {
            assert_eq!(code(ask(&mut w, Request_::Body::ShowText(bad))), Some(ErrorCode::BadValue));
        }
        assert_eq!(w.text(Slot::Small1, Screen::Only), None);
    }

    #[test]
    fn settings_are_stored_or_the_phone_is_told() {
        let mut w = FakeWatch::default();
        let change = messages::Settings::default().init_brightness_percent(10);
        let Reply_::Body::Settings(s) = ask(&mut w, Request_::Body::SetSettings(change.clone())) else { panic!() };
        assert_eq!((s.brightness_percent(), s.clock_24h()), (Some(&10), Some(&true)));
        w.storage_works = false;
        assert_eq!(code(ask(&mut w, Request_::Body::SetSettings(change.init_brightness_percent(90)))), Some(ErrorCode::Internal));
        assert_eq!(w.settings().brightness_percent, 10);
    }

    #[test]
    fn an_unknown_request_is_answered() {
        let reply = answer(&Request { id: 3, body: None }, &mut FakeWatch::default());
        assert_eq!((reply.id, code(reply.body.unwrap())), (3, Some(ErrorCode::UnknownRequest)));
    }
}
