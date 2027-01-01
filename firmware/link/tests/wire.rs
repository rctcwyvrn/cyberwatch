//! Compares our bytes with those of `protoc`, which stands in for the phone, and feeds the decoder damaged input.
use link::messages::*;
use link::{BadRequest, MAX_MESSAGE, decode_request, encode};
use std::{io::Write, process::{Command, Stdio}};

/// Encodes protoc's text form of a message with protoc itself.
fn protoc(kind: &str, text: &str) -> Vec<u8> {
    let mut child = Command::new("protoc")
        .args([&format!("--encode=cyberwatch.{kind}"), "proto/cyberwatch.proto"])
        .stdin(Stdio::piped()).stdout(Stdio::piped()).spawn().expect("protoc comes from shell.nix");
    child.stdin.take().unwrap().write_all(text.as_bytes()).unwrap();
    let out = child.wait_with_output().unwrap();
    assert!(out.status.success(), "protoc refused: {text}");
    out.stdout
}

fn requests() -> Vec<(Request, &'static str)> {
    use Request_::Body::*;
    let text = "Gr\u{fc}\u{df}e!";
    let settings = Settings::default().init_brightness_percent(0).init_clock_24h(false);
    [
        (Hello(link::messages::Hello { protocol_version: 1 }), "hello { protocol_version: 1 }"),
        (GetStatus(link::messages::GetStatus {}), "get_status {}"),
        (SetTime(link::messages::SetTime { utc_seconds: 4_000_000_000, local_offset_minutes: -210 }),
         "set_time { utc_seconds: 4000000000 local_offset_minutes: -210 }"),
        (GetSettings(link::messages::GetSettings {}), "get_settings {}"),
        (SetSettings(settings), "set_settings { brightness_percent: 0 clock_24h: false }"),
        (SetSlotPower(link::messages::SetSlotPower { slot: SlotId::Small4, on: true }), "set_slot_power { slot: SLOT_ID_SMALL4 on: true }"),
        (ShowText(link::messages::ShowText { slot: SlotId::Full, screen: Screen::Right, text: text.try_into().unwrap(),
                                             scroll_speed: 30, brightness_percent: 100 }),
         "show_text { slot: SLOT_ID_FULL screen: SCREEN_RIGHT text: 'Gr\u{fc}\u{df}e!' scroll_speed: 30 brightness_percent: 100 }"),
        (ClearText(link::messages::ClearText { slot: SlotId::Small1 }), "clear_text { slot: SLOT_ID_SMALL1 }"),
    ].into_iter().map(|(body, text)| (Request { id: 300, body: Some(body) }, text)).collect()
}

fn status() -> (Status, String) {
    let shard = ShardInfo { kind: 1, revision: 2, serial: u32::MAX, max_ma: 166, name: "text-badge".try_into().unwrap() };
    let slot = SlotStatus::default().init_slot(SlotId::Small2).init_state(SlotState::Running).init_shard(shard);
    let refused = SlotStatus::default().init_slot(SlotId::Full).init_state(SlotState::Refused).init_refusal(Refusal::Budget);
    let mut slots = heapless::Vec::new();
    slots.extend([slot, refused]);
    (Status { battery_percent: 87, battery_mv: 4012, charging: Charging::Charging, time_is_set: true, shards_ma: 166, slots },
     "battery_percent: 87 battery_mv: 4012 charging: CHARGING_CHARGING time_is_set: true shards_ma: 166 \
      slots { slot: SLOT_ID_SMALL2 state: SLOT_STATE_RUNNING shard { kind: 1 revision: 2 serial: 4294967295 max_ma: 166 name: 'text-badge' } } \
      slots { slot: SLOT_ID_FULL state: SLOT_STATE_REFUSED refusal: REFUSAL_BUDGET }".into())
}

#[test]
fn requests_from_protoc_are_read_and_ours_are_the_same_bytes() {
    for (request, text) in requests() {
        let bytes = protoc("Request", &format!("id: 300 {text}"));
        assert_eq!(decode_request(&bytes), Ok(request.clone()), "{text}");
        assert_eq!(encode(&request)[..], bytes, "{text}");
    }
}

#[test]
fn replies_and_events_are_the_same_bytes_as_from_protoc() {
    let (status, text) = status();
    let hello = HelloReply { protocol_version: 1, firmware_version: "0.1.0".try_into().unwrap(), watch_name: "cyberwatch".try_into().unwrap() };
    let error = Error { code: ErrorCode::WrongSlotState, text: "slot is empty".try_into().unwrap() };
    for (body, text) in [
        (Reply_::Body::Ok(Ok {}), "ok {}".to_string()),
        (Reply_::Body::Error(error), "error { code: ERROR_CODE_WRONG_SLOT_STATE text: 'slot is empty' }".into()),
        (Reply_::Body::Hello(hello), "hello { protocol_version: 1 firmware_version: '0.1.0' watch_name: 'cyberwatch' }".into()),
        (Reply_::Body::Status(status.clone()), format!("status {{ {text} }}")),
    ] {
        assert_eq!(encode(&Reply { id: 7, body: Some(body) })[..], protoc("Reply", &format!("id: 7 {text}")), "{text}");
    }
    assert_eq!(encode(&Event { body: Some(Event_::Body::Status(status)) })[..], protoc("Event", &format!("status {{ {text} }}")));
}

#[test]
fn settings_tell_zero_from_not_given() {
    let Ok(Request { body: Some(Request_::Body::SetSettings(s)), .. }) = decode_request(&protoc("Request", "set_settings { brightness_percent: 0 }"))
    else { panic!("not read") };
    assert_eq!((s.brightness_percent(), s.screen_off_seconds(), s.watch_name()), (Some(&0), None, None));
}

#[test]
fn unknown_requests_and_values_from_a_newer_app_are_recognised() {
    // id 5, then field 15 holding an empty message
    assert_eq!(decode_request(&[0x08, 5, 0x7A, 0]), Ok(Request { id: 5, body: None }));
    let Ok(Request { body: Some(Request_::Body::ClearText(c)), .. }) = decode_request(&protoc("Request", "clear_text { slot: 99 }"))
    else { panic!("not read") };
    assert_eq!(c.slot, SlotId(99));
}

#[test]
fn a_text_that_is_too_long_is_refused_with_its_number() {
    let text = |n: usize| protoc("Request", &format!("id: 41 show_text {{ text: '{}' }}", "x".repeat(n)));
    assert!(decode_request(&text(200)).is_ok());
    assert_eq!(decode_request(&text(201)), Err(BadRequest { id: 41 }));
}

/// Random bytes, and real requests with random damage. What is read must also be writable again.
#[test]
fn damaged_input_never_crashes() {
    let mut seed = 1u32;
    let mut random = |n: usize| { seed = seed.wrapping_mul(1_664_525).wrapping_add(1_013_904_223); (seed >> 8) as usize % n };
    let good: Vec<Vec<u8>> = requests().iter().map(|(r, _)| encode(r).to_vec()).collect();
    let (mut read, mut refused) = (0, 0);
    for round in 0..300_000 {
        let bytes: Vec<u8> = if round % 2 == 0 {
            (0..random(64)).map(|_| random(256) as u8).collect()
        } else {
            let mut b = good[random(good.len())].clone();
            for _ in 0..=random(3) { let at = random(b.len()); b[at] = random(256) as u8; }
            b.truncate(1 + random(b.len() + 8));
            b
        };
        match decode_request(&bytes) {
            Result::Ok(r) => { read += 1; assert!(encode(&r).len() <= MAX_MESSAGE); }
            Err(_) => refused += 1,
        }
    }
    assert!(read > 1000 && refused > 1000, "the test must reach both outcomes: {read} read, {refused} refused");
}
