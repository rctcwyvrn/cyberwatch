//! Size of the screen, and its colours.
use embedded_graphics::pixelcolor::Rgb565;

pub const WIDTH: i32 = 240;
pub const HEIGHT: i32 = 280;
/// Radius of the display's rounded corners. A guess until the display is here; nothing is drawn outside it.
pub const CORNER: i32 = 40;

const fn rgb(r: u8, g: u8, b: u8) -> Rgb565 {
    Rgb565::new(r >> 3, g >> 2, b >> 3)
}

pub const BACKGROUND: Rgb565 = rgb(0, 0, 0);
pub const TEXT: Rgb565 = rgb(255, 255, 255);
/// Labels and empty slots.
pub const QUIET: Rgb565 = rgb(150, 160, 170);
/// What the buttons act on.
pub const ACCENT: Rgb565 = rgb(70, 215, 255);
pub const SELECTED: Rgb565 = rgb(22, 50, 64);
pub const GOOD: Rgb565 = rgb(80, 220, 120);
pub const WARNING: Rgb565 = rgb(255, 175, 40);
pub const BAD: Rgb565 = rgb(255, 85, 75);

