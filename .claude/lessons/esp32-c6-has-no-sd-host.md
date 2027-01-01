The ESP32-C6 can only talk to SD cards in SPI mode; it has no SDMMC host.

The original Cyberwatch mainboard schematic (sheet 1) notes this for its
ESP32-C6-WROOM-1U. Its uSD slot is wired DAT3=CS, CMD=MOSI, CLK=SCK, DAT0=MISO,
DAT1=SDA, DAT2=SCL, with DAT2 going through solder jumper JP4 because the
board is short on GPIOs. Matching that pin order keeps electrical compatibility.
