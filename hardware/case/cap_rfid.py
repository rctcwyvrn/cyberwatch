"""Cap for the RFID shard: long, with its front close to the antennas. No post in front of the screw hole, because parts
and the coil pass there while the shard slides in; the M2 x 4 screw goes into a nut glued to the board."""
import params as p
from low_front import low_front
from shard_cap import build


def make():
    width = p.SLOTS["full"][2]
    cap = build(width, p.RFID_LEN, hole_at=p.RFID_HOLE, post=False)
    return low_front(cap, width, p.RFID_LEN, p.RFID_FACE, p.RFID_FLAT)
