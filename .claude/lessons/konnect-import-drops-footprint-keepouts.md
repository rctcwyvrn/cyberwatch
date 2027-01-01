Konnect's `update_pcb_from_schematic` places footprints without their keep-out zones, `smd` attribute or 3D models, and DRC only shows it as "does not match copy in library" warnings.

- Pads, nets and courtyards arrive correctly.
- Lost here: the LCSC part-number fields (run KiCad's Update PCB from Schematic), the ESP32 antenna keep-out, the microSD no-copper areas, and the attributes that position files rely on.
- Konnect's `update_footprints_from_library` refuses footprints with zones, some pad properties, or `unlocked` text.
- Fix: KiCad's own Tools > Update Footprints from Library, then compare each placed footprint with its library copy.
