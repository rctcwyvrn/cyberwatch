"""Cap for a 30 x 14 mm shard: open at the top, side grooves hold the board, a sprung peg locks it, and two
squeeze arms click into the case."""
import params as p
from shapes import box, cyl, rbox, prism, fuse, cut


def make():
    cx, w = p.SHARD_X, p.CAP_WALL
    half = p.SHARD_W / 2 + 0.25
    top = p.OUT_BOTTOM - p.CAP_GAP
    shard_end = p.SHARD_TIP_Y - p.SHARD_END
    floor = shard_end - 0.3
    outer = rbox(cx - half - w, cx + half + w, floor - w, top, p.CAP_Z0, p.CAP_Z1, 1.0)
    # inside: open space in front of and behind the board, with the board held in side grooves
    rail = 1.0
    z0, z1 = p.SHARD_Z - p.GROOVE_FIT, p.SHARD_Z + p.SHARD_T_MAX + p.GROOVE_FIT
    cap = cut(outer,
              box(cx - half + rail, cx + half - rail, floor, top + 1, p.CAP_Z0 + w, p.CAP_Z1 - w),
              box(cx - half, cx + half, floor, top + 1, z0, z1),
              box(cx - half, cx + half, floor, top + 1, p.CAP_Z0 + w, p.ARM_Z1 + 1.2))
    # squeeze arms: slits free a strip of each side wall, which carries on up into the case
    slits, arms = [], []
    root = floor + 1.5
    ledge = p.IN_BOTTOM + 0.25
    for s in (-1, 1):
        xi, xo = cx + s * half, cx + s * (half + w)
        a, b = sorted((xi, xo))
        for za, zb in ((p.ARM_Z0 - p.ARM_SLIT, p.ARM_Z0), (p.ARM_Z1, p.ARM_Z1 + p.ARM_SLIT)):
            slits.append(box(a - 0.5, b + 0.5, root, top + 1, za, zb))
        arms.append(box(a, b, top - 0.5, ledge + p.BARB_L, p.ARM_Z0, p.ARM_Z1))
        tip = xo + s * p.BARB
        arms.append(prism([(xo - s * 0.1, ledge, p.ARM_Z0), (tip, ledge, p.ARM_Z0), (tip, ledge + 0.4, p.ARM_Z0),
                           (xo - s * 0.1, ledge + p.BARB_L, p.ARM_Z0)], (0, 0, p.ARM_Z1 - p.ARM_Z0)))
    # sprung peg in the wall facing the wearer
    hy = p.SHARD_TIP_Y - p.SHARD_HOLE_Y
    tw, sl = p.PEG_TONGUE_W / 2, 0.6
    end = hy - 1.4
    ztop = p.CAP_Z1
    tongue = [box(cx - tw - sl, cx - tw, end, end + p.PEG_TONGUE_L, ztop - w - 1, ztop + 1),
              box(cx + tw, cx + tw + sl, end, end + p.PEG_TONGUE_L, ztop - w - 1, ztop + 1),
              box(cx - tw - sl, cx + tw + sl, end - sl, end, ztop - w - 1, ztop + 1)]
    r = p.PEG_D / 2
    peg = cyl(cx, hy, p.SHARD_Z + 0.1, ztop - w + 0.2, p.PEG_D)
    # ramp on the peg's upper side so the board pushes it aside on the way in
    ramp = prism([(cx - r - 0.1, hy + r + 0.1, p.SHARD_Z), (cx - r - 0.1, hy - r * 0.2, p.SHARD_Z),
                  (cx - r - 0.1, hy + r + 0.1, p.SHARD_Z + 1.3)], (p.PEG_D + 0.2, 0, 0))
    return fuse(cut(cap, *slits, *tongue), cut(peg, ramp), *arms)
