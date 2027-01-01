"""Collision and sanity checks for the assembled case. Prints one CHECK line per finding and a summary."""
import params as p

MIN_OVERLAP = 0.02      # mm3, ignores faces that only touch


def run(shells, fitted, caps):
    bad, printed = 0, {**shells, **caps}
    for name, s in printed.items():
        ok = s.isValid() and len(s.Solids) == 1
        bad += not ok
        print("CHECK", name, "valid" if s.isValid() else "INVALID", "solids", len(s.Solids), "volume cm3", round(s.Volume / 1000, 2))
    names = list(printed)
    pairs = [(a, b, printed[a], printed[b]) for i, a in enumerate(names) for b in names[i + 1:]]
    pairs += [(a, b, printed[a], fitted[b]) for a in names for b in fitted]
    loose = [n for n in fitted if n.startswith(("battery", "shard_"))]
    pairs += [(a, b, fitted[a], fitted[b]) for i, a in enumerate(loose) for b in fitted
              if b not in loose[:i + 1] and not (a.startswith("shard_") and b == "board")]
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
        for b in ("battery", "display", "board", "J1_usb", "J2_battery_plug", "U6_esp32"):
            moved = fitted[b].copy()
            moved.translate((0, 0, step))
            v = sum(front.common(s).Volume for s in moved.Solids if s.BoundBox.intersect(front.BoundBox))
            if v > MIN_OVERLAP:
                bad += 1
                print("CHECK BLOCKED: putting in", b, "at", step, "mm, overlap mm3", round(v, 2))
    # caps go in and out with their shard; the latch may be flexed, so only the shell-side lug and body are tested
    for name, (_, (dx, dy), _, _) in p.SLOTS.items():
        for step in (1, 3, 8):
            for part in (caps["cap_" + name], fitted["shard_" + name]):
                moved = part.copy()
                moved.translate((dx * step, dy * step, 0))
                hit = front.common(moved)
                if hit.Volume > MIN_OVERLAP and not (part is caps["cap_" + name] and hit.BoundBox.ZMin > p.LATCH_Z1 - 0.01):
                    bad += 1
                    print("CHECK BLOCKED: pulling", name, "at", step, "mm3", round(hit.Volume, 2), hit.BoundBox)
    bat, front_z = fitted["battery"].BoundBox, 0
    print("CHECK battery spare depth mm", round(front_z - bat.ZMax, 2), "to antenna strip mm", round(bat.XMin + 26.5, 2))
    for b in ("display", "board"):
        print("CHECK battery to", b, "mm", round(fitted["battery"].distToShape(fitted[b])[0], 2))
    print("CHECK result:", "OK" if not bad else f"{bad} problem(s)")
