"""Bring the front of a shard cap down close to the board: full depth at the case, a 45 degree slope, then a low front."""
import params as p
from shapes import prism, fuse, cut


def low_front(cap, width, length, face, flat):
    """Return `cap` (from shard_cap.build with this width and length) with its front at Z `face` beyond the slope, which
    starts at distance `flat` outward from the board edge."""
    half, t, end = width / 2 + p.CAP_FIT, p.CAP_WALL, p.SHOULDER + length + 0.3 + p.CAP_WALL
    v0 = p.GAP + p.WALL + p.CAP_GAP
    slope, k = face - p.CAP_Z0, t * 0.414                             # 45 degrees; k keeps the wall equally thick
    outer = [(v0, p.CAP_Z0), (flat, p.CAP_Z0), (flat + slope, face), (end, face)]
    inner = [(end, face + t), (flat + slope - k, face + t), (flat - k, p.CAP_Z0 + t), (v0, p.CAP_Z0 + t)]
    side = lambda pts, h: prism([(-h, -a, z) for a, z in pts], (2 * h, 0, 0))
    front = side(outer + inner, half + t)
    away = side([(flat, p.CAP_Z0 - 1), *outer[1:], (end + 1, face), (end + 1, p.CAP_Z0 - 1)], half + t + 1)
    return fuse(cut(cap, away), front)
