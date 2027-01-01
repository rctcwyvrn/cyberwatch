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
