"""Printed cap for a shard. The shard slides in from the open end between side rails and one M2 screw holds it. A press
latch on the wearer's side clicks into the case; a lug on the front side stops the cap from rocking."""
import FreeCAD as App
import params as p
from shapes import slot_box, cyl, prism, fuse, cut


def lug():
    """Tab that sits in the pocket of the case wall and stops the cap from rocking."""
    (lw, ld, lz0, lz1), v0 = p.LUG_POCKET, p.GAP + p.WALL + p.CAP_GAP
    return slot_box(((0, 0), (0, -1)), v0 - p.CAP_GAP - ld + 0.2, v0 + 0.1, lw - p.FIT, lz0 + p.FIT, lz1 - p.FIT)


def build(width, length, with_lug=True, hole_at=None, post=True):
    """Cap for a slot at the origin that opens toward -Y, so distance V outward is -Y. `hole_at` is the screw hole's
    distance below the shard's shoulder; without `post` nothing stands in front of the hole."""
    slot = ((0, 0), (0, -1))
    half, w = width / 2 + p.CAP_FIT, p.CAP_WALL
    v0, end = p.GAP + p.WALL + p.CAP_GAP, p.SHOULDER + length + 0.3
    b = lambda a, c, h, z0, z1: slot_box(slot, a, c, h, z0, z1)
    g0, g1 = p.SHARD_Z - p.GROOVE_FIT, p.SHARD_Z + p.SHARD_T_MAX + p.GROOVE_FIT
    cap = cut(b(v0, end + w, half + w, p.CAP_Z0, p.CAP_Z1),
              b(v0 - 1, end, half - p.CAP_RAIL, p.CAP_Z0 + w, p.CAP_Z1 - p.ARM_T),
              b(v0 - 1, end, half, g0, g1),
              b(v0 - 1, end, half, p.CAP_Z0 + w, g0 - p.CAP_RAIL_T))
    # screw: boss in front of the shard, short column behind it
    hole = p.SHOULDER + (length - p.HOLE_FROM_END if hole_at is None else hole_at)
    columns = [cyl(0, -hole, g1, p.CAP_Z1, p.BOSS_D + 0.8)]
    if post:
        columns.insert(0, cyl(0, -hole, p.CAP_Z0 + 0.2, g0 + 0.15, p.BOSS_D))
    cap = fuse(cap, *[c.common(b(0, end + 0.5, 9, -20, 20)) for c in columns])
    # latch arm: part of the wall facing the wearer, freed by two slits, carried on into the case
    a, z1 = p.ARM_W / 2, p.CAP_Z1
    root = hole - p.BOSS_D / 2 - 0.9
    slits = cut(b(v0 - 1, root, a + p.ARM_SLIT, z1 - p.ARM_T - 0.1, z1 + 1), b(v0 - 2, root + 1, a, 0, 9))
    cap = cut(cap, slits, cyl(0, -hole, p.CAP_Z0 + 2.0, z1 + 1, p.BOSS_PILOT), cyl(0, -hole, p.SHARD_Z, z1 + 1, p.SCREW_D),
              cyl(0, -hole, z1 - p.CAP_HEAD_DEPTH, z1 + 1, p.HEAD_D))
    catch = p.GAP - 0.1                                       # barb face, just inside the case wall
    side = lambda pts: prism([(-a, -v, z) for v, z in pts], (2 * a, 0, 0))
    arm = b(catch - p.BARB_L, v0 + 1, a, z1 - p.ARM_T, z1)
    barb = side([(catch, z1 - 0.1), (catch, z1 + p.BARB), (catch - 0.3, z1 + p.BARB), (catch - p.BARB_L, z1 - 0.1)])
    thumb = side([(v0 + 1.0, z1 - 0.1), (v0 + 1.8, z1 + p.THUMB_H), (v0 + 2.8, z1 + p.THUMB_H), (v0 + 3.6, z1 - 0.1)])
    if not with_lug:
        return fuse(cap, arm, barb, thumb)
    lug_foot = b(v0, v0 + 1.5, p.LUG_POCKET[0] - p.FIT, p.CAP_Z0 + 0.1, p.LUG_POCKET[3] - p.FIT)
    return fuse(cap, arm, barb, thumb, lug(), lug_foot)


def make(slot):
    """Cap in its assembled position at one of params.SLOTS."""
    return seat(build(slot[2], slot[3]), slot)


def seat(shape, slot):
    """Move something built at the origin (outward is -Y) to one of params.SLOTS."""
    (x, y), (dx, dy) = slot[0], slot[1]
    s = shape.copy()
    s.rotate(App.Vector(0, 0, 0), App.Vector(0, 0, 1), {(0, -1): 0, (1, 0): 90, (-1, 0): -90}[(dx, dy)])
    s.translate(App.Vector(x, y, 0))
    return s
