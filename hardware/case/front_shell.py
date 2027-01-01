"""Front shell: display window, battery pocket, side walls, lanyard loop, buttons and all openings."""
import params as p
from shapes import box, cyl, rbox, ear, slot_box, fuse, cut


def _loop():
    y, z0, z1 = p.OUT_TOP + p.LOOP_RISE, p.FRONT_OUT, p.FRONT_OUT + p.LOOP_T
    body = fuse(cyl(0, y, z0, z1, 2 * p.LOOP_R), box(-p.LOOP_R, p.LOOP_R, p.IN_TOP + 0.5, y, z0, z1))
    return body, cyl(0, y, z0 - 1, z1 + 1, 2 * p.LOOP_HOLE_R)


def _button_cuts():
    x0, x1, s, out = p.IN_X - 1, p.OUT_X + 1, p.BTN_SLOT, []
    for y in p.BTN_Y:
        a, b = y - p.BTN_W / 2, y + p.BTN_W / 2
        out += [box(x0, x1, a - s, a, p.BTN_Z0, p.BTN_Z1 + s), box(x0, x1, b, b + s, p.BTN_Z0, p.BTN_Z1 + s),
                box(x0, x1, a, b, p.BTN_Z1, p.BTN_Z1 + s),
                box(x0, p.OUT_X - p.BTN_HINGE_T, a, b, p.BTN_Z0, p.BTN_HINGE_Z1)]
    return out


def _pocket():
    """Thicker floor and ribs round the battery. The right rib leaves room for the lead."""
    z0, z1 = p.FRONT_IN - 0.2, -p.RIB_GAP
    w, t, top = p.BAT_W / 2 + 0.5, p.RIB_T, p.BAT_TOP + 0.3
    bottom = p.IN_BOTTOM - 0.2
    return [box(-p.IN_X - 0.2, p.IN_X + 0.2, bottom, top, z0, p.FRONT_IN + p.BAT_PAD),
            box(-w - t, w + t, top, top + t, z0, z1),
            box(-w - t, -w, bottom, top + t, z0, z1),
            box(w, w + t, bottom, p.LEAD_Y0 - 3.0, z0, z1)]


def _slot_cuts():
    out = []
    for s in p.SLOTS.values():
        out += [slot_box(s, 0.1, 4, p.SLOT_W / 2, p.SLOT_Z0, p.SLOT_Z1),
                slot_box(s, 0.1, 4, p.LATCH_W / 2, p.SLOT_Z0, p.LATCH_Z1),
                slot_box(s, p.GAP + p.WALL - p.LUG_POCKET[1], 4, p.LUG_POCKET[0], *p.LUG_POCKET[2:])]
    return out


def _ir_cuts():
    out, f = [], p.IR_FLARE
    for x, w, z0, z1 in p.IR:
        out += [box(x - w / 2, x + w / 2, p.IN_TOP - 1, p.OUT_TOP + 1, z0, z1),
                box(x - w / 2 - f, x + w / 2 + f, p.OUT_TOP - p.WALL / 2, p.OUT_TOP + 1, z0 - f, z1 + f)]
    return out


def make():
    shell = rbox(-p.OUT_X, p.OUT_X, p.OUT_BOTTOM, p.OUT_TOP, p.FRONT_OUT, p.SPLIT_Z, p.CORNER_R + p.WALL)
    loop, loop_hole = _loop()
    ears = [ear(s, p.EAR_X, p.EAR_Y, p.EAR_R, p.OUT_X, p.FRONT_OUT, p.SPLIT_Z) for s in (-1, 1)]
    shell = fuse(shell, loop, *ears)
    shell = cut(shell, rbox(-p.IN_X, p.IN_X, p.IN_BOTTOM, p.IN_TOP, p.FRONT_IN, p.SPLIT_Z + 1, p.CORNER_R))
    nubs = [box(p.IN_X - p.BTN_NUB, p.IN_X + 0.3, y - 1, y + 1, p.BTN_Z - 0.6, p.BTN_Z + 0.6) for y in p.BTN_Y]
    shell = fuse(shell, *_pocket(), *nubs)
    w, h = p.GLASS_W / 2 - p.LIP, p.GLASS_H / 2 - p.LIP
    cuts = [loop_hole,
            rbox(-w, w, -h, h, p.FRONT_OUT - 1, p.FRONT_IN + 1, p.GLASS_R - p.LIP),
            box(p.IN_X - 1, p.OUT_X + 1, p.USB_Y - p.USB_W / 2, p.USB_Y + p.USB_W / 2,
                p.USB_Z - p.USB_H / 2, p.SPLIT_Z + 1),               # open to the split; the back shell closes it
            box(p.IN_X - 0.1, p.IN_X + p.LEAD_CUT, p.LEAD_Y0, p.LEAD_Y1, p.FRONT_IN + 2, p.SPLIT_Z + 1)]
    cuts += _button_cuts() + _slot_cuts() + _ir_cuts()
    for s in (-1, 1):
        cuts.append(cyl(s * p.EAR_X, p.EAR_Y, p.SPLIT_Z - p.INSERT_DEPTH, p.SPLIT_Z + 1, p.INSERT_D))
        x = s * p.HOOK_X                                      # recesses for the back shell's hooks
        cuts.append(box(x - p.HOOK_W / 2 - 0.4, x + p.HOOK_W / 2 + 0.4, p.IN_TOP - 0.1, p.IN_TOP + p.HOOK_OUT + 0.2,
                        p.HOOK_Z0 - 0.4, p.HOOK_Z1 + 0.15))
    return cut(shell, *cuts)
