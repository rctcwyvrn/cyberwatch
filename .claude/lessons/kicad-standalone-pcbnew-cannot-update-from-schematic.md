"Update PCB from Schematic" is greyed out when the board editor was started on its own (`pcbnew file.kicad_pcb`); open it from the KiCad project window instead.

- Konnect needs the board open in an editor, and the project window alone is not enough for its board tools.
- So: launch `kicad watch.kicad_pro`, then open the PCB editor from that window. This serves both.
