"""Cap for the scrolling-text LED shard: the standard small cap with its front brought down close to the lights,
an open window over them, and thinner front rails because parts sit close to the board's edge."""
import params as p
from shapes import slot_box, cyl, prism, fuse, cut
from shard_cap import build

SLOT = ((0, 0), (0, -1))
WIDTH = 14.0


def make():
    v = lambda w: w - p.SHARD_IN
    half, t, end = WIDTH / 2 + p.CAP_FIT, p.CAP_WALL, p.SHOULDER + p.LED_LEN + 0.3 + p.CAP_WALL
    v0, hole = p.GAP + p.WALL + p.CAP_GAP, p.SHOULDER + p.LED_LEN - p.HOLE_FROM_END
    b = lambda a, c, h, z0, z1: slot_box(SLOT, a, c, h, z0, z1)
    slope, k = p.LED_FACE - p.CAP_Z0, t * 0.414                       # 45 degrees; k keeps the wall equally thick
    outer = [(v0, p.CAP_Z0), (p.LED_FLAT, p.CAP_Z0), (p.LED_FLAT + slope, p.LED_FACE), (end, p.LED_FACE)]
    inner = [(end, p.LED_FACE + t), (p.LED_FLAT + slope - k, p.LED_FACE + t), (p.LED_FLAT - k, p.CAP_Z0 + t), (v0, p.CAP_Z0 + t)]
    side = lambda pts, h: prism([(-h, -a, z) for a, z in pts], (2 * h, 0, 0))
    front = side(outer + inner, half + t)
    away = side([(p.LED_FLAT, p.CAP_Z0 - 1), *outer[1:], (end + 1, p.LED_FACE), (end + 1, p.CAP_Z0 - 1)], half + t + 1)
    cap = fuse(cut(build(WIDTH, p.LED_LEN), away), front)
    a, c = map(v, p.LED_WIN_W)
    g0 = p.SHARD_Z - p.GROOVE_FIT
    pane = b(a - p.LED_PANE, c + p.LED_PANE, p.LED_WIN + p.LED_PANE, p.LED_FACE - 1, p.LED_FACE + p.LED_PANE_T)
    rail = b(v0 - 1, v(p.LED_THIN_RAIL[0]), p.LED_THIN_RAIL[1], p.LED_FACE + t, g0 + 0.01)
    lights = b(a, c, p.LED_WIN, p.LED_FACE - 1, g0 + 0.01)            # also trims the screw post beside the last row
    return cut(cap, pane, rail, lights, cyl(0, -hole, p.LED_FACE + 0.5, p.SHARD_Z, p.BOSS_PILOT))
