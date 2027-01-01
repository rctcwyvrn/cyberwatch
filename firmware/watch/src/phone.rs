//! The thread that serves the phone: carries requests out on the watch and reports changes.
use crate::{bluetooth::{Bluetooth, Channel, Input}, memory};
use link::encode;
use remote::{Changes, Session, Watch};
use std::{sync::mpsc::{RecvTimeoutError, sync_channel}, time::{Duration, Instant}};

/// How often changes are looked for while a phone is connected.
const LOOK: Duration = Duration::from_secs(1);
/// A phone that has not paired by then is disconnected, because it blocks the only connection.
const TIME_TO_PAIR: Duration = Duration::from_secs(60);

struct Phone {
    handle: u16,
    since: Instant,
    trusted: bool,
    session: Session,
    changes: Changes,
}

/// Runs for ever.
pub fn serve(mut watch: impl Watch) -> anyhow::Result<()> {
    let (inputs, received) = sync_channel(32);
    let bluetooth = Bluetooth::start(&watch.settings().watch_name, inputs)?;
    log::info!("Bluetooth is on, RAM free {} KB", memory::internal().free / 1024);
    let mut phone: Option<Phone> = None;
    loop {
        // Without a phone there is nothing to look for, so the thread sleeps until something happens.
        let input = match &phone {
            None => Some(received.recv()?),
            Some(_) => match received.recv_timeout(LOOK) {
                Ok(input) => Some(input),
                Err(RecvTimeoutError::Timeout) => None,
                Err(e) => return Err(e.into()),
            },
        };
        match input {
            Some(Input::Connected(handle)) => {
                log::info!("phone connected");
                phone = Some(Phone { handle, since: Instant::now(), trusted: false, session: Session::default(), changes: Changes::default() });
            }
            Some(Input::Gone(handle)) => {
                log::info!("phone gone; {} bytes of stack never used", memory::stack_never_used());
                phone = phone.filter(|p| p.handle != handle);
            }
            Some(Input::Trusted(handle)) => {
                if let Some(p) = phone.as_mut().filter(|p| p.handle == handle) {
                    log::info!("phone is paired");
                    p.trusted = true;
                }
            }
            Some(Input::Packet(handle, packet)) => {
                if let Some(p) = phone.as_mut().filter(|p| p.handle == handle && p.trusted)
                    && let Some(reply) = p.session.packet(&packet, &mut watch)
                    && let Err(e) = bluetooth.send(handle, Channel::Reply, &reply)
                {
                    log::warn!("reply: {e}");
                }
            }
            None => {}
        }
        let Some(p) = &mut phone else { continue };
        if p.trusted {
            while let Some(event) = p.changes.next(&watch) {
                if let Err(e) = bluetooth.send(p.handle, Channel::Event, &encode(&event)) {
                    // Normal until the phone subscribes. Tell it everything again later, or this change would be lost.
                    log::debug!("event: {e}");
                    p.changes = Changes::default();
                    break;
                }
            }
        } else if p.since.elapsed() > TIME_TO_PAIR {
            bluetooth.disconnect(p.handle);
        }
    }
}
