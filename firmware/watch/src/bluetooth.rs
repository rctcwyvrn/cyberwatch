//! The Bluetooth service: one connection, three characteristics, for paired phones only. What the messages mean is not known
//! here; packets go to the `phone` thread and come back from it.
use crate::pairing_code;
use esp_idf_svc::sys;
use esp32_nimble::{
    BLEAdvertisementData, BLECharacteristic, BLEDevice, NimbleProperties as P, enums::{AuthReq, SecurityIOCap},
    utilities::{BleUuid, mutex::Mutex}, uuid128,
};
use link::Splitter;
use std::{sync::{Arc, mpsc::SyncSender}, thread, time::Duration};

const SERVICE: BleUuid = uuid128!("84a79a82-8118-4d99-b0d9-5e6c828f4bf9");
const REQUEST: BleUuid = uuid128!("73729b35-2280-468f-b9e8-a57d124f45f5");
const REPLY: BleUuid = uuid128!("dde34849-28ca-47a9-8dc2-922e2f82d3b3");
const EVENT: BleUuid = uuid128!("c04d1a4e-62a6-4b4d-b03b-5dfb90ce03c7");

/// Largest packet we ask for and send. A notification carries 3 bytes less.
const MTU: u16 = 247;
/// Error a phone gets when its packets arrive faster than they are handled: "insufficient resources".
const TOO_FAST: u8 = 0x11;

pub enum Input {
    Connected(u16),
    /// The phone is paired and the connection is encrypted.
    Trusted(u16),
    Packet(u16, Vec<u8>),
    Gone(u16),
}

pub enum Channel { Reply, Event }

pub struct Bluetooth {
    reply: Arc<Mutex<BLECharacteristic>>,
    event: Arc<Mutex<BLECharacteristic>>,
}

impl Bluetooth {
    /// Starts the radio and makes the watch visible as `name`. The callbacks run on the Bluetooth thread, so they only pass
    /// things on to `inputs` and never wait.
    pub fn start(name: &str, inputs: SyncSender<Input>) -> anyhow::Result<Self> {
        let device = BLEDevice::take();
        BLEDevice::set_device_name(name)?;
        device.set_preferred_mtu(MTU)?;
        device.security().set_auth(AuthReq::all()).set_io_cap(SecurityIOCap::DisplayOnly).resolve_rpa();

        let server = device.get_server();
        let tell = inputs.clone();
        server.on_connect(move |_, phone| pass(&tell, Input::Connected(phone.conn_handle())));
        let tell = inputs.clone();
        server.on_disconnect(move |phone, _| pass(&tell, Input::Gone(phone.conn_handle())));
        server.on_passkey_request(|| {
            let code = pairing_code::new();
            log::info!("pairing code {code:06}");   // until there is a screen to show it on
            code
        });
        let tell = inputs.clone();
        server.on_authentication_complete(move |_, phone, result| {
            // "Authenticated" means the code was entered; encryption alone would let anyone in.
            if result.is_ok() && phone.encrypted() && phone.authenticated() {
                pass(&tell, Input::Trusted(phone.conn_handle()));
            }
        });

        let service = server.create_service(SERVICE);
        let mut service = service.lock();
        let request = service.create_characteristic(REQUEST, P::WRITE | P::WRITE_ENC | P::WRITE_AUTHEN);
        request.lock().on_write(move |write| {
            let packet = Input::Packet(write.desc().conn_handle(), write.recv_data().to_vec());
            if inputs.try_send(packet).is_err() {
                write.reject_with_error_code(TOO_FAST);
            }
        });
        // The read permissions make the phone pair when it subscribes.
        let notify = P::NOTIFY | P::READ | P::READ_ENC | P::READ_AUTHEN;
        let reply = service.create_characteristic(REPLY, notify);
        let event = service.create_characteristic(EVENT, notify);
        drop(service);

        let mut advertising = device.get_advertising().lock();
        advertising.scan_response(true).set_data(BLEAdvertisementData::new().name(name).add_service_uuid(SERVICE))?;
        advertising.start()?;
        Ok(Self { reply, event })
    }

    /// Sends one message in as many packets as the connection needs. Only for a phone that is `Trusted`.
    pub fn send(&self, phone: u16, channel: Channel, message: &[u8]) -> anyhow::Result<()> {
        // SAFETY: only looks the connection up; gives 0 if it is gone.
        let mtu = unsafe { sys::ble_att_mtu(phone) }.min(MTU);
        anyhow::ensure!(mtu >= 23, "the phone is gone");
        let mut buffer = [0; MTU as usize - 3];
        let buffer = &mut buffer[..usize::from(mtu) - 3];
        let characteristic = match channel { Channel::Reply => &self.reply, Channel::Event => &self.event };
        let mut pieces = Splitter::new(message);
        while let Some(packet) = pieces.next(buffer) {
            let mut tries = 0;
            while let Err(e) = characteristic.lock().notify_with(packet, phone) {
                // Out of buffers: the radio is still busy with earlier packets.
                anyhow::ensure!(e.code() == sys::BLE_HS_ENOMEM && tries < 25, "not sent: {e:?}");
                tries += 1;
                thread::sleep(Duration::from_millis(20));
            }
        }
        Ok(())
    }

    pub fn disconnect(&self, phone: u16) {
        if let Err(e) = BLEDevice::take().get_server().disconnect(phone) {
            log::warn!("could not disconnect: {e:?}");
        }
    }
}

fn pass(inputs: &SyncSender<Input>, input: Input) {
    if inputs.try_send(input).is_err() {
        log::error!("phone thread is not keeping up");
    }
}
