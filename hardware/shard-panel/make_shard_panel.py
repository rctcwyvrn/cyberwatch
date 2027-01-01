"""Make shard-panel.kicad_pcb: one OLED shard (A) and two LED shards (B, C) in a snap-off frame for JLCPCB Standard assembly.
Run with a Python that has KiCad's pcbnew module. Reads ../shards, writes only into this folder."""
import os, sys
import pcbnew
from pcbnew import FromMM as mm, VECTOR2I

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "../shards/text-badge"))
import make_layout as kit
OUT = os.path.join(HERE, "shard-panel.kicad_pcb")

W, H, GAP, X0, Y0 = 88.0, 70.0, 2.0, 30.0, 30.0          # frame size, routed gap, frame corner on the sheet
SRC_X, SRC_Y = 99.35, 50.0                               # centre line and tongue tip in the shard files
OLED_TABS = [("left", 28, 5), ("right", 28, 5), ("down", -8, 5), ("down", 8, 5)]       # side, position, width
LED_TABS = [("left", 13.2, 3), ("right", 13.2, 3), ("down", -4, 2.4), ("down", 4, 2.4)]
SHARDS = [("A", "oled-pair", 21.0, 14.5, OLED_TABS), ("B", "text-badge", 50.0, 16.0, LED_TABS), ("C", "text-badge", 73.0, 16.0, LED_TABS)]
BITE_D, BITE_PITCH, BITE_OUT = 0.5, 0.8, 0.15
FIDUCIALS = [(3.85, 3.85), (W - 3.85, 3.85), (3.85, H - 3.85)]
TOOLING = [(W - 3.85, 10), (3.85, H - 10), (W - 3.85, H - 10)]
DIR = {"left": (-1, 0), "right": (1, 0), "down": (0, 1)}


def pt(x, y):
    return VECTOR2I(mm(X0 + x), mm(Y0 + y))


def rect(x0, y0, x1, y1):
    s = pcbnew.SHAPE_POLY_SET(); s.NewOutline()
    for x, y in ((x0, y0), (x1, y0), (x1, y1), (x0, y1)): s.Append(pt(x, y))
    return s


def copy_shard(board, letter, name, x, y):
    """Copy every item of a shard, with the letter added to its part and net names. Returns the shard's outline."""
    src = pcbnew.LoadBoard(os.path.join(HERE, f"../shards/{name}/{name}.kicad_pcb"))
    outline = pcbnew.SHAPE_POLY_SET(); src.GetBoardPolygonOutlines(outline, False)
    move = pt(x, y) - VECTOR2I(mm(SRC_X), mm(SRC_Y)); outline.Move(move)
    nets = {}
    for net in src.GetNetsByName():
        if str(net): nets[str(net)] = pcbnew.NETINFO_ITEM(board, f"{letter}:{net}"); board.Add(nets[str(net)])
    for f in src.Footprints():
        g = pcbnew.Cast_to_FOOTPRINT(f.Duplicate(False)); wanted = [p.GetNetname() for p in f.Pads()]
        for d in [d for d in g.GraphicalItems() if d.GetLayer() == pcbnew.Edge_Cuts]: g.Remove(d)
        g.SetReference(f.GetReference() + letter); board.Add(g); g.Move(move)
        for p, n in zip(g.Pads(), wanted):
            if n: p.SetNet(nets[n])
    for it in list(src.Tracks()) + list(src.Zones()) + [d for d in src.Drawings() if d.GetLayer() != pcbnew.Edge_Cuts]:
        g = (it.Duplicate(False) if isinstance(it, pcbnew.ZONE) else it.Duplicate()).Cast(); board.Add(g); g.Move(move)
        if hasattr(it, "GetNetname") and it.GetNetname(): g.SetNet(nets[it.GetNetname()])
    return outline, src


def edge(board, poly):
    for i in range(poly.OutlineCount()):
        for c in [poly.Outline(i)] + [poly.Hole(i, k) for k in range(poly.HoleCount(i))]:
            pts = [(c.CPoint(k).x, c.CPoint(k).y) for k in range(c.PointCount())]
            pts = [p for k, p in enumerate(pts) if abs(p[0] - pts[k - 1][0]) + abs(p[1] - pts[k - 1][1]) > 1000]    # drop steps under 1 um
            for a, b in zip(pts, pts[1:] + pts[:1]):
                s = pcbnew.PCB_SHAPE(board, pcbnew.SHAPE_T_SEGMENT); s.SetStart(VECTOR2I(*a)); s.SetEnd(VECTOR2I(*b))
                s.SetLayer(pcbnew.Edge_Cuts); s.SetWidth(mm(0.05)); board.Add(s)


def feature(board, ref, x, y, drill=0.0, copper=0.0, mask=0.0):
    """A bare hole or a fiducial, kept out of the parts and placement lists."""
    f = pcbnew.FOOTPRINT(board); f.SetReference(ref); f.Reference().SetVisible(False); f.Value().SetVisible(False)
    f.SetAttributes(pcbnew.FP_EXCLUDE_FROM_BOM | pcbnew.FP_EXCLUDE_FROM_POS_FILES | pcbnew.FP_BOARD_ONLY)
    p = pcbnew.PAD(f); d = mm(drill or copper); p.SetShape(pcbnew.PAD_SHAPE_CIRCLE); p.SetSize(VECTOR2I(d, d))
    if drill:
        p.SetAttribute(pcbnew.PAD_ATTRIB_NPTH); p.SetDrillSize(VECTOR2I(d, d)); p.SetLayerSet(pcbnew.PAD.UnplatedHoleMask())
    else:
        layers = pcbnew.LSET(); layers.AddLayer(pcbnew.F_Cu); layers.AddLayer(pcbnew.F_Mask)
        p.SetAttribute(pcbnew.PAD_ATTRIB_SMD); p.SetLayerSet(layers); p.SetLocalSolderMaskMargin(mm(mask))
    f.Add(p); f.SetPosition(pt(x, y)); board.Add(f)


def tab(outline, x, y, side, at, width):
    """Tab rectangle across the gap, and the positions of its snap-off holes just outside the shard's edge."""
    dx, dy = DIR[side]
    px, py = (x, y + at) if dx else (x + at, y + 30)
    d = 0.0
    while outline.Collide(pt(px + dx * d, py + dy * d)): d += 0.01
    ex, ey, half = px + dx * d, py + dy * d, width / 2
    box = rect(*(min(ex - dx * .5, ex + dx * 3), ey - half, max(ex - dx * .5, ex + dx * 3), ey + half) if dx else (ex - half, ey - .5, ex + half, ey + 3))
    n = int((width - BITE_D) / BITE_PITCH + 1e-6) + 1
    steps = [(i - (n - 1) / 2) * BITE_PITCH for i in range(n)]
    return box, [(ex + dx * BITE_OUT + (0 if dx else s), ey + dy * BITE_OUT + (s if dx else 0)) for s in steps]


def main():
    if os.path.exists(OUT): os.remove(OUT)
    board = pcbnew.NewBoard(OUT); kit.set_rules(board)
    board.GetDesignSettings().m_CopperEdgeClearance = mm(0.2)   # JLCPCB's limit; the shards keep 0.25 on their own
    sources, bites = [], []
    edge(board, rect(0, 0, W, H))
    for letter, name, x, y, tabs in SHARDS:
        outline, src = copy_shard(board, letter, name, x, y); sources.append(src)
        cut = pcbnew.SHAPE_POLY_SET(outline); cut.Inflate(mm(GAP), pcbnew.CORNER_STRATEGY_ROUND_ALL_CORNERS, mm(0.005)); cut.BooleanSubtract(outline)
        for t in tabs:
            box, holes = tab(outline, x, y, *t); cut.BooleanSubtract(box); bites += holes
        print(letter, name, "cut-outs", cut.OutlineCount(), "tabs", len(tabs)); edge(board, cut)
    for i, (x, y) in enumerate(bites, 1): feature(board, f"MB{i}", x, y, drill=BITE_D)
    for i, (x, y) in enumerate(FIDUCIALS, 1): feature(board, f"FID{i}", x, y, copper=1.0, mask=0.5)
    for i, (x, y) in enumerate(TOOLING, 1): feature(board, f"TH{i}", x, y, drill=2.0)
    pcbnew.SaveBoard(OUT, board)
    print("PANEL", W, "x", H, "mm")


main()
