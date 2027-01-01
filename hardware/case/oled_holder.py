"""Printed holder for the two displays. The glass lies on its front, the cables wrap round its outer end and run back
under it to the connectors. It slides into cap_oled together with the shard, and carries the lug for the case wall."""
import FreeCAD as App, Part
import params as p
from shapes import box, cyl, fuse, cut
from shard_cap import lug


def make():
    y = lambda w: p.SHARD_IN - w                                      # outward is -Y, as in shard_cap
    h, (top, bottom) = p.HOLDER_HALF, p.OLED_GLASS
    back = p.OLED_GLASS_Z + p.OLED_GLASS_T                            # rear face of the glass
    r = (p.HOLDER_Z1 - back) / 2
    body = box(-h, h, y(bottom), y(top - 1.4), back, p.HOLDER_Z1)
    nose = Part.makeCylinder(r, 2 * h, App.Vector(-h, y(bottom), back + r), App.Vector(1, 0, 0))
    strip = box(-h, h, y(top - 0.1), y(top - 1.4), p.HOLDER_Z0, p.HOLDER_Z1)
    rib = box(-0.45, 0.45, y(bottom), y(top - 0.1), p.HOLDER_Z0, back + 0.1)
    legs = [box(*sorted((s * p.HOLDER_LEG, s * h)), y(top - 1.3), y(p.HOLDER_LEG_W), p.HOLDER_Z0, p.HOLDER_LEG_Z1) for s in (-1, 1)]
    bridge = box(-h, h, y(p.HOLDER_LEG_W + 2.0), y(p.HOLDER_LEG_W), p.HOLDER_Z0, p.LUG_POCKET[3] - p.FIT)
    hole = p.SHARD_TONGUE + p.OLED_LEN - p.HOLE_FROM_END
    post = cyl(0, y(hole), p.HOLDER_Z0 - 1, p.HOLDER_Z1 + 1, p.BOSS_D + 0.6)
    return cut(fuse(body, nose, strip, rib, *legs, bridge, lug()), post)
