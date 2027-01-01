"""The printed 13.56 MHz loop as a KiCad footprint. Its own copper joins pad 1 to pad 3, the inner end.
The track from pad 3 back out to pad 2 runs on the back and is in tracks.csv."""
import pcbnew
from pcbnew import FromMM as mm, VECTOR2I
from geometry import LOOP_SIZE, LOOP_Y, pt

TURNS, WIDTH, PITCH = 4, 0.4, 0.75
START, GAP, PAD_Y = -6.55, 1.6, LOOP_Y - 0.45   # first pad, distance to the second, height of both


def path():
    """Corner points from pad 1 to the inner end."""
    cy, pts = LOOP_Y + LOOP_SIZE / 2, [(START, PAD_Y)]
    for k in range(TURNS):
        a = (LOOP_SIZE - WIDTH) / 2 - k * PITCH
        pts += [(START, cy - a), (-a, cy - a), (-a, cy + a), (a, cy + a), (a, cy - a)]
        pts.append((START + (PITCH if k < TURNS - 1 else GAP), cy - a))
    return pts


def make(board=None):
    fp = pcbnew.FOOTPRINT(board)
    fp.SetFPID(pcbnew.LIB_ID("cyberwatch", "RFID_Loop_24x24mm"))

    def pad(number, at):
        p = pcbnew.PAD(fp)
        p.SetNumber(number); p.SetAttribute(pcbnew.PAD_ATTRIB_PTH); p.SetShape(pcbnew.PAD_SHAPE_CIRCLE)
        p.SetSize(VECTOR2I(mm(0.6), mm(0.6))); p.SetDrillSize(VECTOR2I(mm(0.3), mm(0.3)))
        p.SetLayerSet(pcbnew.LSET.AllCuMask()); p.SetPosition(pt(*at)); fp.Add(p)

    def line(a, b, layer):
        s = pcbnew.PCB_SHAPE(fp, pcbnew.SHAPE_T_SEGMENT)
        s.SetStart(pt(*a)); s.SetEnd(pt(*b)); s.SetWidth(mm(WIDTH)); s.SetLayer(layer); fp.Add(s)

    pts, out = path(), (START + GAP, PAD_Y)
    for a, b in zip(pts, pts[1:]):
        line(a, b, pcbnew.F_Cu)
    pad("1", pts[0]); pad("2", out); pad("3", pts[-1])
    fp.AddNetTiePadGroup("1,2,3")
    fp.SetAttributes(pcbnew.FP_EXCLUDE_FROM_BOM | pcbnew.FP_EXCLUDE_FROM_POS_FILES)
    return fp
