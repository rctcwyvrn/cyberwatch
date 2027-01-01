"""Cap for the two-OLED shard: the standard full-slot cap, 25 mm long, with a flared window over each display.
Its lug is on the holder instead, because a lug here would block the displays from sliding in."""
import FreeCAD as App, Part
import params as p
from shapes import cut
from shard_cap import build


def _window(x):
    """Tapered opening through the front wall, wider outside."""
    def frame(z, grow):
        h, (a, c) = p.OLED_WIN + grow, p.OLED_WIN_W
        ys = (-(a - grow - p.SHARD_IN), -(c + grow - p.SHARD_IN))
        pts = [App.Vector(x + sx * h, y, z) for sx, y in ((-1, ys[0]), (1, ys[0]), (1, ys[1]), (-1, ys[1]))]
        return Part.makePolygon(pts + pts[:1])
    inside, outside = p.CAP_Z0 + p.CAP_WALL, p.CAP_Z0
    straight = Part.Face(frame(inside - 0.4, 0)).extrude(App.Vector(0, 0, 0.5))
    return straight.fuse(Part.makeLoft([frame(outside - 0.01, p.OLED_FLARE), frame(inside - 0.4, 0)], True))


def make():
    return cut(build(26.0, p.OLED_LEN, with_lug=False), _window(-p.OLED_X), _window(p.OLED_X))
