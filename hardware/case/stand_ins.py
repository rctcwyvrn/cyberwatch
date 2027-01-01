"""Simple solids for things the board's 3D export lacks: display, battery and lead, shards, and
parts KiCad has no 3D model for. Sizes come from the makers' drawings unless a comment says otherwise."""
import params as p
from shapes import box, cyl, rbox, slot_box, fuse

TOP = p.BOARD_T


def _shard(slot):
    w, length = slot[2], slot[3]
    z0, z1 = p.SHARD_Z, p.SHARD_Z + p.SHARD_T
    start = p.SHARD_TONGUE - p.SHARD_IN
    hole = start + length - p.HOLE_FROM_END
    (x, y), (dx, dy) = slot[0], slot[1]
    card = fuse(slot_box(slot, -p.SHARD_IN, start + 0.1, 5.5, z0, z1), slot_box(slot, start, start + length, w / 2, z0, z1))
    return card.cut(cyl(x + dx * hole, y + dy * hole, z0 - 1, z1 + 1, 2.2))


def make():
    g, h = p.GLASS_W / 2, p.GLASS_H / 2
    posts = [(x, y) for x in (-11.285, 11.285) for y in (-14.965, 14.965)]
    b0 = p.FRONT_IN + p.BAT_PAD                              # battery lies against the front
    out = {
        "display": fuse(rbox(-g, g, -h, h, p.GLASS_Z, p.GLASS_Z + p.GLASS_T, p.GLASS_R),
                        box(-15.54, 15.54, -19.25, 19.25, p.GLASS_Z + p.GLASS_T, p.GLASS_Z + 6.8),
                        *[cyl(x, y, p.GLASS_Z + 6.8, 0, 3.6) for x, y in posts]),
        "display_screw_heads": fuse(*[cyl(x, y, TOP, TOP + 1.6, 3.8) for x, y in posts]),
        "battery": box(-p.BAT_W / 2, p.BAT_W / 2, p.BAT_TOP - p.BAT_H, p.BAT_TOP, b0, b0 + p.BAT_T),
        "battery_lead": box(p.BOARD_X + 0.1, p.BOARD_X + 1.7, p.LEAD_Y0 + 0.2, p.LEAD_Y0 + 3.4, -8, 5.0),     # two 1.6 mm wires
        "display_cable": box(-8.5, 8.5, 12.25, p.BOARD_TOP + 1.4, TOP + 0.8, TOP + 3.0),                      # guess
        "J1_usb": box(24.2, 31.5, -11.47, -2.53, TOP, TOP + 3.26),
        "J2_battery_plug": box(22.0, 30.4, -22.15, -14.25, TOP, TOP + 5.5),
        "U6_esp32": box(-31.0, -11.0, -9.7, 5.7, TOP, TOP + 2.4),
        "SW4_reset": box(-22.0, -16.0, 7.9, 13.1, TOP, TOP + 1.5),
        "U13_ir_receiver": box(-21.45, -14.65, 17.5, 20.05, TOP, TOP + 3.0),
        "D1_ir_led": box(14.7, 17.7, 18.0, 20.65, TOP, TOP + 2.4),                                            # height guessed
    }
    for name, slot in p.SLOTS.items():
        out["shard_" + name] = _shard(slot)
    return out
