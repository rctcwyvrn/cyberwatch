"""Square former for the RFID shard's 125 kHz coil, in two flat-printing parts: a base with the core, and a lid glued on
before winding. It stays in the shard. Both are modelled on the printed loop, at the cap's origin."""
import params as p
from shapes import box, rbox, fuse, cut

CY = -(p.SHOULDER + p.RFID_COIL_AT)                                  # centre of the printed loop
Z_BOARD = p.SHARD_Z
Z_BASE = Z_BOARD - p.FORMER_FLANGE                                   # top of the base flange
Z_LID = Z_BASE - p.FORMER_WIND                                       # underside of the lid
Z_TOP = Z_LID - p.FORMER_FLANGE


def square(half, z0, z1, r):
    return rbox(-half, half, CY - half, CY + half, z0, z1, r)


def base():
    """Flange on the board, core, and a thinner collar that centres the lid."""
    h, r = p.FORMER_CORE, p.FORMER_R
    body = fuse(square(p.FORMER_HALF, Z_BASE, Z_BOARD, r), square(h, Z_LID, Z_BOARD, r),
                square(h - p.FORMER_STEP, Z_TOP, Z_BOARD, r - p.FORMER_STEP))
    return cut(body, square(p.FORMER_OPEN, Z_TOP - 1, Z_BOARD + 1, r - p.FORMER_STEP - 0.5))


def lid():
    """Loose flange with two slits toward the electronics, where the wire's ends leave."""
    hole = p.FORMER_CORE - p.FORMER_STEP + p.FORMER_FIT
    ring = cut(square(p.FORMER_HALF, Z_TOP, Z_LID, p.FORMER_R),
               square(hole, Z_TOP - 1, Z_LID + 1, p.FORMER_R - p.FORMER_STEP))
    w = p.FORMER_SLIT / 2
    return cut(ring, *[box(x - w, x + w, CY + p.FORMER_CORE, CY + p.FORMER_HALF + 1, Z_TOP - 1, Z_LID + 1)
                       for x in p.FORMER_SLIT_X])


def winding():
    """The wound coil as a plain ring, for fit checks."""
    z0, z1, r = Z_LID, Z_BASE, p.FORMER_R
    return cut(square(p.FORMER_CORE + p.COIL_DEPTH, z0, z1, r), square(p.FORMER_CORE, z0 - 1, z1 + 1, r))
