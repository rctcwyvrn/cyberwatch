"""Small solid helpers shared by the case parts."""
import FreeCAD as App, Part
V = App.Vector


def box(x0, x1, y0, y1, z0, z1):
    return Part.makeBox(x1 - x0, y1 - y0, z1 - z0, V(x0, y0, z0))


def cyl(x, y, z0, z1, d):
    return Part.makeCylinder(d / 2, z1 - z0, V(x, y, z0))


def rbox(x0, x1, y0, y1, z0, z1, r):
    """Box with its four vertical (Z) edges rounded."""
    b = box(x0, x1, y0, y1, z0, z1)
    return b.makeFillet(r, [e for e in b.Edges if abs(e.tangentAt(e.FirstParameter).z) > 0.99])


def prism(points, direction):
    """Extrude a closed polygon of (x, y, z) points along a vector."""
    p = [V(*q) for q in points]
    return Part.Face(Part.makePolygon(p + [p[0]])).extrude(V(*direction))


def fuse(first, *others):
    return first.multiFuse(list(others)).removeSplitter()


def cut(first, *others):
    return first.cut(Part.makeCompound(list(others)) if len(others) > 1 else others[0]).removeSplitter()


def slot_box(slot, out0, out1, half, z0, z1):
    """Box at a shard slot: out0..out1 measured outward from the board edge, half width to each side."""
    (x, y), (dx, dy) = slot[0], slot[1]
    xs = sorted((x + dx * out0 - abs(dy) * half, x + dx * out1 + abs(dy) * half))
    ys = sorted((y + dy * out0 - abs(dx) * half, y + dy * out1 + abs(dx) * half))
    if dx < 0:
        xs = [x - out1, x - out0]
    if dy < 0:
        ys = [y - out1, y - out0]
    return box(xs[0], xs[1], ys[0], ys[1], z0, z1)


def ear(sign, x, y, r, wall_x, z0, z1):
    """Screw ear on a side wall, with 45 degree flanks."""
    a, d = x + r, x + r - wall_x + 0.8
    pts = [(sign * (wall_x - 0.8), y + r * 0.75 + d, z0), (sign * a, y + r * 0.75, z0),
           (sign * a, y - r * 0.75, z0), (sign * (wall_x - 0.8), y - r * 0.75 - d, z0)]
    return prism(pts, (0, 0, z1 - z0))
