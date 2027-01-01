"""Make watch-panel.kicad_pcb: the watch board inside a snap-off frame for JLCPCB Standard assembly.
Run with a Python that has KiCad's pcbnew module. Reads ../watch, writes only into this folder."""
import math, os, shutil
import pcbnew
from pcbnew import FromMM as mm, VECTOR2I

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "..", "watch", "watch")
OUT = os.path.join(HERE, "watch-panel")

X0, X1, Y0, Y1, R = 77.5, 122.5, 79.0, 139.0, 2.0      # watch outline
GAP = 2.0                                              # routed slot
RAIL_X, RAIL_Y = 11.5, 6.0                             # frame width at the sides, and at top and bottom
TAB = 5.0
BITE_D, BITE_PITCH, BITE_N, BITE_OUT = 0.5, 0.8, 6, 0.1
TABS = [("top", 90.0), ("top", 110.0), ("right", 119.0), ("bottom", 109.5), ("bottom", 83.2)]  # clockwise; none beside the antenna
FX0, FX1, FY0, FY1 = X0 - GAP - RAIL_X, X1 + GAP + RAIL_X, Y0 - GAP - RAIL_Y, Y1 + GAP + RAIL_Y
FIDUCIALS = [(FX0 + 3.85, FY0 + 3.85), (FX1 - 3.85, FY0 + 3.85), (FX0 + 3.85, FY1 - 3.85)]
TOOLING = [(FX1 - 3.85, FY0 + 10), (FX0 + 3.85, FY1 - 10), (FX1 - 3.85, FY1 - 10)]

board = None


def pt(x, y):
    return VECTOR2I(mm(x), mm(y))


def line(a, b):
    s = pcbnew.PCB_SHAPE(board, pcbnew.SHAPE_T_SEGMENT)
    s.SetStart(pt(*a)); s.SetEnd(pt(*b)); _edge(s)


def arc(a, mid, b):
    s = pcbnew.PCB_SHAPE(board, pcbnew.SHAPE_T_ARC)
    s.SetArcGeometry(pt(*a), pt(*mid), pt(*b)); _edge(s)


def _edge(s):
    s.SetLayer(pcbnew.Edge_Cuts); s.SetWidth(mm(0.05)); board.Add(s)


SIDE = {"top": 0, "right": 1, "bottom": 2, "left": 3}


def on(side, t, d):
    """Point at position t along a side, d outside the watch outline."""
    return {"top": (t, Y0 - d), "bottom": (t, Y1 + d), "right": (X1 + d, t), "left": (X0 - d, t)}[side]


def corner(i, d):
    """Clockwise start, middle and end of the rounded corner that follows side i."""
    cx, cy, a = [(X1 - R, Y0 + R, -90), (X1 - R, Y1 - R, 0), (X0 + R, Y1 - R, 90), (X0 + R, Y0 + R, 180)][i]
    r = R + d
    return [(cx + r * math.cos(math.radians(a + k)), cy + r * math.sin(math.radians(a + k))) for k in (0, 45, 90)]


def slot(a, b):
    """Closed cut-out running clockwise from tab a to tab b."""
    fwd = lambda side: 1 if side in ("top", "right") else -1
    (sa, ta), (sb, tb) = a, b
    end = TAB / 2 + GAP / 2
    ta, tb = ta + fwd(sa) * end, tb - fwd(sb) * end
    for d in (0, GAP):
        p, i = on(sa, ta, d), SIDE[sa]
        while i != SIDE[sb]:
            c = corner(i, d)
            line(p, c[0]); arc(*c)
            p, i = c[2], (i + 1) % 4
        line(p, on(sb, tb, d))
    arc(on(sa, ta, 0), on(sa, ta - fwd(sa) * GAP / 2, GAP / 2), on(sa, ta, GAP))
    arc(on(sb, tb, 0), on(sb, tb + fwd(sb) * GAP / 2, GAP / 2), on(sb, tb, GAP))


def feature(ref, x, y, drill=0.0, copper=0.0, mask=0.0):
    """A bare hole or a fiducial, kept out of the parts and placement lists."""
    f = pcbnew.FOOTPRINT(board)
    f.SetReference(ref); f.Reference().SetVisible(False); f.Value().SetVisible(False)
    f.SetAttributes(pcbnew.FP_EXCLUDE_FROM_BOM | pcbnew.FP_EXCLUDE_FROM_POS_FILES | pcbnew.FP_BOARD_ONLY)
    p = pcbnew.PAD(f)
    p.SetShape(pcbnew.PAD_SHAPE_CIRCLE)
    d = drill or copper
    p.SetSize(VECTOR2I(mm(d), mm(d)))
    if drill:
        p.SetAttribute(pcbnew.PAD_ATTRIB_NPTH); p.SetDrillSize(VECTOR2I(mm(d), mm(d)))
        p.SetLayerSet(pcbnew.PAD.UnplatedHoleMask())
    else:
        layers = pcbnew.LSET(); layers.AddLayer(pcbnew.F_Cu); layers.AddLayer(pcbnew.F_Mask)
        p.SetAttribute(pcbnew.PAD_ATTRIB_SMD); p.SetLayerSet(layers)
    if mask:
        p.SetLocalSolderMaskMargin(mm(mask))
    f.Add(p); f.SetPosition(pt(x, y)); board.Add(f)


def main():
    global board
    shutil.copyfile(SRC + ".kicad_pro", OUT + ".kicad_pro")
    shutil.copyfile(SRC + ".kicad_pcb", OUT + ".kicad_pcb")
    board = pcbnew.LoadBoard(OUT + ".kicad_pcb")
    for d in [d for d in board.GetDrawings() if d.GetLayer() == pcbnew.Edge_Cuts]:
        board.Delete(d)
    c = 1.0
    line((FX0 + c, FY0), (FX1 - c, FY0)); line((FX1, FY0 + c), (FX1, FY1 - c))
    line((FX1 - c, FY1), (FX0 + c, FY1)); line((FX0, FY1 - c), (FX0, FY0 + c))
    k = c * (1 - math.sqrt(0.5))
    arc((FX0, FY0 + c), (FX0 + k, FY0 + k), (FX0 + c, FY0)); arc((FX1 - c, FY0), (FX1 - k, FY0 + k), (FX1, FY0 + c))
    arc((FX1, FY1 - c), (FX1 - k, FY1 - k), (FX1 - c, FY1)); arc((FX0 + c, FY1), (FX0 + k, FY1 - k), (FX0, FY1 - c))
    for a, b in zip(TABS, TABS[1:] + TABS[:1]):
        slot(a, b)
    n = 0
    for side, t in TABS:
        for i in range(BITE_N):
            n += 1
            feature(f"MB{n}", *on(side, t + (i - (BITE_N - 1) / 2) * BITE_PITCH, BITE_OUT), drill=BITE_D)
    for i, (x, y) in enumerate(FIDUCIALS, 1):
        feature(f"FID{i}", x, y, copper=1.0, mask=0.5)
    for i, (x, y) in enumerate(TOOLING, 1):
        feature(f"TH{i}", x, y, drill=2.0)
    pcbnew.SaveBoard(OUT + ".kicad_pcb", board)
    print("PANEL", FX1 - FX0, "x", FY1 - FY0, "mm")


main()
