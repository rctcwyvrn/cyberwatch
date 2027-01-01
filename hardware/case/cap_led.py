"""Cap for the scrolling-text LED shard: the standard small cap with its front brought down close to the lights,
an open window over them, and thinner front rails because parts sit close to the board's edge."""
import params as p
from low_front import low_front
from shapes import slot_box, cyl, cut
from shard_cap import build

SLOT = ((0, 0), (0, -1))
WIDTH = 14.0


def make():
    v = lambda w: w - p.SHARD_IN
    t, v0 = p.CAP_WALL, p.GAP + p.WALL + p.CAP_GAP
    hole = p.SHOULDER + p.LED_LEN - p.HOLE_FROM_END
    b = lambda a, c, h, z0, z1: slot_box(SLOT, a, c, h, z0, z1)
    cap = low_front(build(WIDTH, p.LED_LEN), WIDTH, p.LED_LEN, p.LED_FACE, p.LED_FLAT)
    a, c = map(v, p.LED_WIN_W)
    g0 = p.SHARD_Z - p.GROOVE_FIT
    pane = b(a - p.LED_PANE, c + p.LED_PANE, p.LED_WIN + p.LED_PANE, p.LED_FACE - 1, p.LED_FACE + p.LED_PANE_T)
    rail = b(v0 - 1, v(p.LED_THIN_RAIL[0]), p.LED_THIN_RAIL[1], p.LED_FACE + t, g0 + 0.01)
    lights = b(a, c, p.LED_WIN, p.LED_FACE - 1, g0 + 0.01)            # also trims the screw post beside the last row
    return cut(cap, pane, rail, lights, cyl(0, -hole, p.LED_FACE + 0.5, p.SHARD_Z, p.BOSS_PILOT))
