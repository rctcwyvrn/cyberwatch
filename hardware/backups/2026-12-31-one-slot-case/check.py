"""Collision and sanity checks for the assembled case. Prints one CHECK line per finding and a summary."""
MIN_OVERLAP = 0.02      # mm3, ignores faces that only touch


def run(printed, fitted):
    bad = 0
    for name, s in printed.items():
        ok = s.isValid() and len(s.Solids) == 1
        bad += not ok
        print("CHECK", name, "valid" if s.isValid() else "INVALID", "solids", len(s.Solids), "volume cm3", round(s.Volume / 1000, 2))
    names = list(printed)
    pairs = [(a, b, printed[a], printed[b]) for i, a in enumerate(names) for b in names[i + 1:]]
    pairs += [(a, b, printed[a], fitted[b]) for a in names for b in fitted]
    pairs += [("battery", b, fitted["battery"], fitted[b]) for b in fitted if b != "battery"]
    for a, b, sa, sb in pairs:
        for i, solid in enumerate(sb.Solids):
            if not sa.BoundBox.intersect(solid.BoundBox):
                continue
            c = sa.common(solid)
            if c.Volume > MIN_OVERLAP:
                bad += 1
                q = c.BoundBox
                print("CHECK COLLISION", a, b, i, "mm3", round(c.Volume, 2), "x", round(q.XMin, 1), round(q.XMax, 1),
                      "y", round(q.YMin, 1), round(q.YMax, 1), "z", round(q.ZMin, 1), round(q.ZMax, 1))
    # the display and board must drop straight into the front shell from behind
    front = printed["front_shell"]
    for step in (1, 2, 4, 6, 9, 14, 20):
        for b in ("display", "board", "J1_usb", "J2_battery_plug", "U6_esp32"):
            moved = fitted[b].copy()
            moved.translate((0, 0, step))
            v = sum(front.common(s).Volume for s in moved.Solids if s.BoundBox.intersect(front.BoundBox))
            if v > MIN_OVERLAP:
                bad += 1
                print("CHECK BLOCKED: putting in", b, "at", step, "mm, overlap mm3", round(v, 2))
    print("CHECK result:", "OK" if not bad else f"{bad} problem(s)")
