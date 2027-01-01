//! Stands in for the phone where there is no radio: sends requests in packets and checks the replies, on the chip's own code.
use link::{Splitter, encode, messages::{Request, Request_, Screen, ShowText, SlotId}};
use remote::{Changes, Session, Watch, answer};

pub fn run(watch: &mut impl Watch) -> anyhow::Result<()> {
    use Request_::Body;
    let text = ShowText { slot: SlotId::Small1, screen: Screen::Unknown, text: "hello".try_into().unwrap_or_default(), scroll_speed: 20,
                          brightness_percent: 50 };
    let bodies = [Body::Hello(Default::default()), Body::GetStatus(Default::default()), Body::GetSettings(Default::default()), Body::ShowText(text)];
    let mut session = Session::default();
    for (id, body) in (1..).zip(bodies) {
        let request = Request { id, body: Some(body) };
        let message = encode(&request);
        let (mut pieces, mut buffer, mut reply) = (Splitter::new(&message), [0; 20], None);
        while let Some(packet) = pieces.next(&mut buffer) {
            reply = session.packet(packet, watch);
        }
        let reply = reply.ok_or_else(|| anyhow::anyhow!("request {id} got no reply"))?;
        // All four requests may be repeated without changing the answer.
        anyhow::ensure!(reply == encode(&answer(&request, watch)), "request {id} got a wrong reply");
        log::info!("request {id}: reply of {} bytes", reply.len());
    }
    let mut changes = Changes::default();
    let events = std::iter::from_fn(|| changes.next(watch)).count();
    anyhow::ensure!(events == 6, "{events} events instead of 6");
    Ok(())
}
