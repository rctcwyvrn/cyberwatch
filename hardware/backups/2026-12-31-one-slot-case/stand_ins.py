"""Simple solids for things the board's 3D export lacks: display, spacers, battery, shard, and four parts
KiCad has no 3D model for. Sizes come from the makers' drawings."""
import params as p
from shapes import box, cyl, rbox, fuse

TOP = p.BOARD_T


def make():
    g, h = p.GLASS_W / 2, p.GLASS_H / 2
    display = fuse(rbox(-g, g, -h, h, p.GLASS_Z, p.GLASS_Z + p.GLASS_T, p.GLASS_R),
                   box(-15.54, 15.54, -19.25, 19.25, p.GLASS_Z + p.GLASS_T, p.GLASS_Z + 6.8),
                   *[cyl(x, y, p.GLASS_Z + 6.8, 0, 3.6) for x in (-11.285, 11.285) for y in (-14.965, 14.965)])
    y0 = p.SHARD_TIP_Y
    cx = p.SHARD_X
    z = p.SHARD_Z
    return {
        "display": display,
        "display_screw_heads": fuse(*[cyl(x, y, TOP, TOP + 1.6, 3.8) for x in (-11.285, 11.285) for y in (-14.965, 14.965)]),
        "battery": box(-17.25, 17.25, p.BAT_TOP - 52.0, p.BAT_TOP - 0.1, p.BACK_IN - p.BAT_T, p.BACK_IN),
        "display_cable": box(-8.5, 8.5, 12.25, p.BOARD_TOP + 1.4, TOP + 0.8, TOP + 3.0),
        "J1_usb": box(15.7, 23.0, -11.47, -2.53, TOP, TOP + 3.26),
        "J2_battery_plug": box(12.6, 20.2, -38.15, -30.25, TOP, TOP + 5.5),
        "U6_esp32": box(-22.5, -2.5, -9.7, 5.7, TOP, TOP + 2.4),
        "SW4_reset": box(-18.55, -13.45, -36.75, -30.25, TOP, TOP + 1.5),
        "shard": fuse(box(cx - 5.5, cx + 5.5, y0 - 16, y0, z, z + 0.8),
                      box(cx - 15, cx + 15, y0 - 30, y0 - 16, z, z + 0.8)).cut(cyl(cx, y0 - p.SHARD_HOLE_Y, z - 1, z + 2, 2.2)),
    }
