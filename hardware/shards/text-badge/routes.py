"""Every track and via of the scrolling-text shard, as (net, layer, width, points). u runs right and y runs down from
the driver's centre, in mm. layer is "F", "B" or "via"; a via has one point."""
FINE, PWR = 0.11, 0.3
SIDE = 0.3            # via to the right of its anode pad
LANE = 0.23           # pitch of the lines leaving the driver
PIN = 1.9375          # driver pin row from its centre


def grid(cols, row1, pitch, pad):
    """The lights. Column k holds line k+1 in rows 1 to k and line k below, so every pair of lines is used.
    All vias sit right of their light. On the back, line k+1 leaves column k below row k, passes between two vias and
    joins column k+1 at row k+2, where a short bridge on the front ties that column to row line k+1."""
    out = []
    for m, us in (("CA", cols[:8]), ("CB", cols[8:])):
        y = lambda i: row1 + (i - 1) * pitch
        for i in range(1, 10):
            out.append((f"{m}{i}", "F", FINE, [(us[0], y(i) + pad), (us[7], y(i) + pad)]))
        for k, u in enumerate(us, 1):
            up, down, v = f"{m}{k + 1}", f"{m}{k}", u + SIDE
            out.append((down, "F", FINE, [(u, y(k) + pad), (u, y(k + 1))]))
            for i in range(1, 10):
                net = up if i <= k else down
                out += [(net, "F", FINE, [(u, y(i)), (v, y(i))]), (net, "via", 0, (v, y(i)))]
            if k < 8:
                lane, end = v + 0.4, (v + 0.8, y(k + 2))
                out.append((down, "B", FINE, [(v, y(k + 1)), (v, y(9))]))
            else:                                            # no column 9: line 9 ends on its own row line instead
                lane, end = v + 0.38, (v + 0.03, y(9) + pad + 0.04)
                out.append((up, "via", 0, end))
            out.append((up, "B", FINE, [(v, y(1)), (v, y(k)), (lane, y(k) + 0.4), (lane, end[1] - 0.4), end]))
    return out


def fan(cols, row1, pad):
    """Driver pins to the top of each column. The pin order matches the column order, so nothing crosses."""
    out, end = [], row1 - 0.3
    for j in range(2, 9):
        for net, side, lane, col, py in ((f"CA{j}", -1, 8 - j, cols[j - 2], -1.2 + 0.4 * (j - 2)),
                                         (f"CB{j}", 1, j - 2, cols[8 + j - 2], 1.2 - 0.4 * (j - 2))):
            v = side * (2.7 + LANE * lane)
            out.append((net, "F", FINE, [(side * PIN, py), (v, py), (v, end - abs(col - v)), (col, end), (col, row1)]))
    lane7, bus1 = 2.7 + LANE * 7, row1 + pad
    out.append(("CB9", "F", FINE, [(1.2, -PIN), (1.2, -2.6), (lane7, -2.6), (lane7, end - (cols[15] - lane7)), (cols[15], end), (cols[15], row1)]))
    edge, c = cols[0] - 0.4, row1 - 7.1
    out.append(("CA1", "F", FINE, [(-1.2, -PIN), (-1.2, -2.6), (-lane7, -2.6), (-lane7, c + lane7), (edge, c - edge), (edge, bus1), (cols[0], bus1)]))
    out.append(("CA9", "F", FINE, [(-1.2, PIN), (-1.2, 2.75), (cols[7], 2.75 + 1.2 + cols[7]), (cols[7], row1)]))
    out += [("CB1", "F", FINE, [(1.2, PIN), (1.2, 2.9), (0.9, 3.2)]), ("CB1", "via", 0, (0.9, 3.2)),
            ("CB1", "B", FINE, [(0.9, 3.2), (0.3, 3.8), (0.3, row1 + 0.6), (0.7, row1 + 1.0)])]
    return out


def supply(cy):
    """Power, I2C and the small parts."""
    vias = [("+3V3", (0.1, 14.5 - cy)), ("GND", (2.3, 14.5 - cy)), ("+3V3", (-0.6, 2.7)), ("R_EXT", (0.6, 2.7)), ("R_EXT", (5.1, 2.7)),
            ("+3V3", (5.35, 0.25)), ("GND", (6.15, 2.6)), ("SDA", (-0.4, -3.6)), ("SDA", (-4.72, -2.95)), ("+3V3", (-6.2, -3.0)),
            ("+3V3", (-6.2, 2.8)), ("GND", (-5.5, -0.65))] + [("GND", (a, b)) for a in (-0.8, 0.8) for b in (-0.8, 0.8)]
    top = 2.55 - cy                                          # middle of the contacts
    f = [("+3V3", PWR, [(0.1, top), (0.1, 14.5 - cy)]), ("GND", PWR, [(2.3, top), (2.3, 14.5 - cy)]),
         ("SDA", 0.15, [(4.5, top), (4.5, -4.4), (4.3, -4.2), (-0.4, -4.2), (-0.4, -PIN)]),
         ("SCL", 0.15, [(-3.2, top), (-3.2, -3.35)]), ("SCL", FINE, [(-0.8, -PIN), (-0.8, -3.35), (-5.25, -3.35), (-5.25, -2.1)]),
         ("SDA", FINE, [(-4.72, -2.95), (-4.75, -2.1)]), ("+3V3", 0.2, [(-6.2, -3.0), (-6.25, -2.1)]),
         ("GND", 0.2, [(-5.75, -2.1), (-5.75, -0.65)]), ("+3V3", 0.2, [(-6.2, 2.8), (-6.38, 2.1)]),
         ("GND", 0.2, [(-5.42, 2.1), (-5.25, 0.8)]),
         ("GND", 0.2, [(0, -PIN), (0, 0)]), ("GND", 0.2, [(0.4, PIN), (0.4, 0)]),
         ("+3V3", 0.2, [(-0.8, PIN), (-0.6, 2.7)]), ("+3V3", 0.2, [(-0.4, PIN), (-0.6, 2.7)]),
         ("R_EXT", FINE, [(0.8, PIN), (0.8, 2.45), (0.6, 2.7)]), ("R_EXT", FINE, [(5.1, 2.7), (5.12, 1.9)]),
         ("C_FILT", FINE, [(0.8, -PIN), (0.8, -2.85), (4.6, -2.85), (4.6, -1.4), (5.12, -1.4)]),
         ("AUDIO_IN", FINE, [(0.4, -PIN), (0.4, -3.1), (5.12, -3.1), (5.12, -2.4)]),
         ("+3V3", 0.2, [(5.12, -0.4), (5.12, 0.9)]), ("+3V3", 0.2, [(5.12, 0.25), (5.35, 0.25)]),
         ("GND", 0.25, [(6.08, -2.4), (6.08, 1.9), (6.15, 2.6)])]
    f += [("GND", 0.2, [(u, 0.8), (u, 0)]) for u in (-6.25, -5.75, -5.25, -4.75)]
    b = [("+3V3", PWR, [(0.1, 14.5 - cy), (0.1, 2.0), (-0.6, 2.7), (-6.1, 2.7), (-6.2, 2.8), (-6.2, -3.0)]),
         ("+3V3", PWR, [(0.1, 0.25), (5.35, 0.25)]), ("R_EXT", FINE, [(0.6, 2.7), (5.1, 2.7)]),
         ("SDA", FINE, [(-0.4, -3.6), (-4.2, -3.6), (-4.72, -2.95)])]
    return [(n, "via", 0, p) for n, p in vias] + [(n, "F", w, p) for n, w, p in f] + [(n, "B", w, p) for n, w, p in b]


def tracks(cols, row1, pitch, pad, cy):
    return grid(cols, row1, pitch, pad) + fan(cols, row1, pad) + supply(cy)
