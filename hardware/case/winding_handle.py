"""Tool for winding the coil: two plates that hold the former's flanges from both sides, on an M3 bolt that serves as the
axle. Modelled around the former, in the same position."""
import params as p
import coil_former as f
from shapes import box, cyl, fuse, cut


def _plate(z0, z1):
    return f.square(p.HANDLE_HALF, z0, z1, p.FORMER_R)


def drive():
    """Plate under the base flange, with a square plug that fills the former's opening and turns it."""
    plug = f.square(p.FORMER_OPEN - p.HANDLE_FIT, f.Z_TOP + p.HANDLE_SHORT, f.Z_BOARD + 0.1, p.HANDLE_PLUG_R)
    body = fuse(_plate(f.Z_BOARD, f.Z_BOARD + p.HANDLE_T), plug)
    return cut(body, cyl(0, f.CY, f.Z_TOP - 1, f.Z_BOARD + p.HANDLE_T + 1, p.HANDLE_BOLT))


def clamp():
    """Plate on the lid, with two slots that leave the lid's slits open."""
    z0, z1, w = f.Z_TOP - p.HANDLE_T, f.Z_TOP, p.HANDLE_SLOT / 2
    slots = [box(x - w, x + w, f.CY + p.FORMER_CORE - 1, f.CY + p.FORMER_HALF + 1, z0 - 1, z1 + 1) for x in p.FORMER_SLIT_X]
    return cut(_plate(z0, z1), cyl(0, f.CY, z0 - 1, z1 + 1, p.HANDLE_BOLT), *slots)
