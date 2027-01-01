"""Back shell: a shallow lid with a locating rim, top hooks, two pegs for the board, reset pinhole."""
import params as p
from shapes import box, cyl, rbox, ear, slot_box, fuse, cut


def _rim():
    f, t = p.FIT, p.TONGUE_T
    z0, z1 = p.SPLIT_Z - p.TONGUE_H, p.BACK_IN + 0.2
    ring = cut(rbox(-p.IN_X + f, p.IN_X - f, p.IN_BOTTOM + f, p.IN_TOP - f, z0, z1, p.CORNER_R - f),
               rbox(-p.IN_X + f + t, p.IN_X - f - t, p.IN_BOTTOM + f + t, p.IN_TOP - f - t, z0 - 1, z1 + 1,
                    p.CORNER_R - f - t))
    gaps = [slot_box(s, -2, 3, p.LATCH_CLEAR, z0 - 1, p.BACK_IN) for s in p.SLOTS.values()]
    gaps.append(box(25, 40, p.LEAD_Y0 - 0.6, p.USB_Y + p.USB_W / 2 + 0.6, z0 - 1, p.BACK_IN))   # USB, plug J2, lead
    return cut(ring, *gaps)


def _hooks():
    f, t, y1, out = p.FIT, p.TONGUE_T, p.IN_TOP - p.FIT, []
    for s in (-1, 1):
        a, b = s * p.HOOK_X - p.HOOK_W / 2, s * p.HOOK_X + p.HOOK_W / 2
        out += [box(a, b, y1 - t, y1, p.HOOK_Z0, p.SPLIT_Z), box(a, b, y1 - t, y1 + f + p.HOOK_OUT, p.HOOK_Z0, p.HOOK_Z1)]
    return out


def make():
    outer = rbox(-p.OUT_X, p.OUT_X, p.OUT_BOTTOM, p.OUT_TOP, p.SPLIT_Z, p.BACK_OUT, p.CORNER_R + p.WALL)
    outer = fuse(outer, *[ear(s, p.EAR_X, p.EAR_Y, p.EAR_R, p.OUT_X, p.SPLIT_Z, p.BACK_OUT) for s in (-1, 1)])
    edge = [e for f in outer.Faces if abs(f.CenterOfMass.z - p.BACK_OUT) < 1e-6 for e in f.Edges]
    outer = outer.makeChamfer(0.6, edge)
    shell = cut(outer, rbox(-p.IN_X, p.IN_X, p.IN_BOTTOM, p.IN_TOP, p.SPLIT_Z - 1, p.BACK_IN, p.CORNER_R))
    top = p.BACK_IN + 0.2
    adds = [_rim(), *_hooks()]
    for x, y in p.PEGS:
        adds += [cyl(x, y, p.BOARD_T + 0.05, top, p.COLUMN_D), cyl(x, y, 0.2, top, p.PEG_D)]
    # two pads hold the top of the board; the right one sits above SW1
    adds += [box(-30.4, -27.0, 17.0, 20.8, p.BOARD_T + 0.1, top), box(27.0, 30.4, 19.7, 20.8, p.BOARD_T + 0.1, top)]
    shell = fuse(shell, *adds)
    cuts = [cyl(p.RESET_X, p.RESET_Y, p.BACK_IN - 1, p.BACK_OUT + 1, p.RESET_D)]
    for s in (-1, 1):
        x = s * p.EAR_X
        cuts += [cyl(x, p.EAR_Y, 0, p.BACK_OUT + 1, p.SCREW_D),
                 cyl(x, p.EAR_Y, p.BACK_OUT - p.HEAD_DEPTH, p.BACK_OUT + 1, p.HEAD_D)]
    return cut(shell, *cuts)
