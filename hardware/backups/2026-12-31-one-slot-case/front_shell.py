"""Front shell: display window, side walls, lanyard loop, buttons, USB, shard opening, insert posts."""
import params as p
from shapes import box, cyl, rbox, fuse, cut


def _loop():
    y = p.OUT_TOP + p.LOOP_RISE
    z0, z1 = p.FRONT_OUT, p.FRONT_OUT + p.LOOP_T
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


def make():
    shell = rbox(-p.OUT_X, p.OUT_X, p.OUT_BOTTOM, p.OUT_TOP, p.FRONT_OUT, p.SPLIT_Z, p.CORNER_R + p.WALL)
    loop, loop_hole = _loop()
    shell = fuse(shell, loop)
    shell = cut(shell, rbox(-p.IN_X, p.IN_X, p.IN_BOTTOM, p.IN_TOP, p.FRONT_IN, p.SPLIT_Z + 1, p.CORNER_R))
    posts = []
    for x, y in p.CASE_SCREWS:
        posts.append(cyl(x, y, p.FRONT_IN - 0.2, 0, p.POST_D))
        edge = p.IN_X + 0.2 if x > 0 else -p.IN_X - 0.2
        posts.append(box(min(x, edge), max(x, edge), y - p.POST_D / 2, y + p.POST_D / 2, p.FRONT_IN - 0.2, 0))
    shell = fuse(shell, *posts)
    w, h = p.GLASS_W / 2 - p.LIP, p.GLASS_H / 2 - p.LIP
    cx = p.SHARD_X
    cuts = [loop_hole,
            rbox(-w, w, -h, h, p.FRONT_OUT - 1, p.FRONT_IN + 1, p.GLASS_R - p.LIP),
            box(p.IN_X - 1, p.OUT_X + 1, p.USB_Y - p.USB_W / 2, p.USB_Y + p.USB_W / 2,
                p.USB_Z - p.USB_H / 2, p.USB_Z + p.USB_H / 2),
            box(cx - p.SLOT_W / 2, cx + p.SLOT_W / 2, p.OUT_BOTTOM - 1, p.IN_BOTTOM + 1, p.SLOT_Z0, p.SLOT_Z1)]
    cuts += _button_cuts()
    cuts += [cyl(x, y, -p.INSERT_DEPTH, 1, p.INSERT_D) for x, y in p.CASE_SCREWS]
    for s in (-1, 1):                                            # recesses for the back shell's hooks
        x = s * p.HOOK_X
        cuts.append(box(x - p.HOOK_W / 2 - 0.4, x + p.HOOK_W / 2 + 0.4, p.IN_TOP - 0.1, p.IN_TOP + p.HOOK_OUT + 0.2,
                        p.HOOK_Z0 - 0.4, p.HOOK_Z1 + 0.15))
        outer = p.SHARD_W / 2 + 0.25 + p.CAP_WALL                # slots for the shard cap's arms
        a, b = sorted((cx + s * (outer - p.CAP_WALL - p.BARB - 0.4), cx + s * (outer + 0.1)))
        cuts.append(box(a, b, p.OUT_BOTTOM - 1, p.IN_BOTTOM + 1, p.ARM_Z0 - 0.3, p.ARM_Z1 + 0.3))
    return cut(shell, *cuts)
