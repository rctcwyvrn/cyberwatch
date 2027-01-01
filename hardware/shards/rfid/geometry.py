"""Sizes of the RFID shard's board, and the point where its body starts on the sheet."""
from pcbnew import FromMM as mm, VECTOR2I

TIP = (100.0, 50.0)            # tip of the tongue on the sheet
SHOULDER, CENTRE = 16.0, -0.65 # body start and centre line, from the tip
HALF, LENGTH, CORNER = 13.0, 54.0, 2.0
HOLE_Y = 13.0                  # screw hole, below the shoulder
PARTS_END = 28.2               # last line for parts and copper planes
LOOP_Y, LOOP_SIZE = 29.0, 24.0 # outer edge of the printed loop


def pt(x, y):
    """Sheet point of (x, y): x from the body's centre line, y below the shoulder."""
    return VECTOR2I(mm(TIP[0] + CENTRE + x), mm(TIP[1] + SHOULDER + y))
