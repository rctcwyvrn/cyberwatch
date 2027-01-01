"""Make oled-pair.kicad_pcb from the schematic's netlist. The booster is routed by hand here, the rest by an autorouter.
Step 1: python oled_layout.py place NETLIST BOARD  fills the empty BOARD with parts, writes its .dsn for the autorouter
Step 2: python oled_layout.py route BOARD ROUTES   adds the autorouter's .ses file and the ground fill"""
import math, os, sys
import pcbnew
from pcbnew import FromMM as mm, VECTOR2I

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../text-badge"))
import make_layout as kit
kit.CY = 0.0                               # here u is from the centre line and y from the tip of the tongue

DISPLAY_U = 6.6                            # display centres; keeps both cables clear of the cap's screw post
PLACE = {"L1": (0, 26.5, 180), "U3": (0, 28.9, 180), "C1": (2.85, 27.0, 90), "C2": (0, 30.75, 0), "C3": (0, 32.3, 0),
         "R1": (2.85, 29.4, 0), "R2": (2.85, 30.5, 180), "U1": (-6.6, 30, 0), "C4": (-6.6, 27.4, 0), "R3": (-9.05, 32.7, 0),
         "R4": (-6.6, 32.7, 0), "R6": (-4.15, 32.7, 0), "R5": (-4.15, 27.4, 0), "U2": (7.4, 30, 0), "C5": (7.4, 27.6, 0)}
AROUND = ((-.7, 19, 180), (-2.6, 19, 0), (4.5, 18.05, 90), (3, 18.05, 90), (.8, 18.5, 90), (1.75, 18.5, 90))
for ref, u, first in (("J2", -DISPLAY_U, 6), ("J3", DISPLAY_U, 12)):
    PLACE[ref] = (u, 21.7, 0)
    PLACE.update({f"C{first + i}": (u + du, y, rot) for i, (du, y, rot) in enumerate(AROUND)})
HAND = [("/SW", .3, [(-.71, 28.9), (-1.5, 28.9), (-1.5, 27.3)]), ("/VBAT", .3, [(-.71, 29.4), (-.77, 30.5)]),
        ("/VBAT", .5, [(-.77, 30.75), (-.77, 32.3)]), ("GND", .3, [(-.71, 28.4), (0, 28.4), (0, 29.9), (.6, 30.5)]),
        ("GND", .5, [(.78, 30.75), (.78, 32.3)]), ("+3V3", .3, [(.71, 28.4), (1.1, 28.0), (1.1, 27.3)]),
        ("+3V3", .5, [(1.3, 27.3), (1.6, 27.6), (2.7, 27.77)]), ("GND", .3, [(.78, 31.5), (1.65, 31.5)]), ("GND", .3, [(2.85, 26.22), (2.85, 25.3)])]
VIAS = [("GND", 1.65, 31.5), ("GND", 2.85, 25.3)]


def set_rules(board):
    kit.set_rules(board)
    ns = board.GetDesignSettings().m_NetSettings
    power = pcbnew.NETCLASS("Power")
    for c, width in ((ns.GetDefaultNetclass(), .15), (power, .3)):
        c.SetClearance(mm(.13)); c.SetTrackWidth(mm(width)); c.SetViaDiameter(mm(.5)); c.SetViaDrill(mm(.25))
    ns.SetNetclass("Power", power)
    for net in ("+3V3", "/VBAT", "/SW"):
        ns.SetNetclassPatternAssignment(net, "Power")


def place(board, parts, pins, nets):
    for ref, p in parts.items():
        fp = kit.load(p["fp"]); board.Add(fp)
        fp.SetReference(ref); fp.SetValue(p["value"]); fp.SetPath(pcbnew.KIID_PATH("/" + p["path"]))
        fp.SetField("Description", p["descr"]); fp.SetField("Datasheet", p["sheet"])
        if any(p["lcsc"]):
            fp.SetField("LCSC", max(p["lcsc"])); fp.GetField("LCSC").SetVisible(False)
        u, y, rot = PLACE.get(ref, (-kit.CU, 0, 0))
        fp.SetPosition(kit.pt(u, y)); fp.SetOrientationDegrees(rot)
        for pad in fp.Pads():
            if (ref, pad.GetNumber()) in pins: pad.SetNet(nets[pins[ref, pad.GetNumber()]])
        r = fp.Reference(); r.SetLayer(pcbnew.F_Fab); r.SetPosition(fp.GetPosition())
        r.SetTextSize(VECTOR2I(mm(.6), mm(.6))); r.SetTextThickness(mm(.1))
    body = kit.load("cyberwatch:Shard_Body_26x25mm"); board.Add(body)
    body.SetReference("BD1"); body.Reference().SetVisible(False); body.SetPosition(kit.pt(-kit.CU, 0))


def hand_route(board, nets):
    for net, width, path in HAND:
        for a, b in zip(path, path[1:]):
            t = pcbnew.PCB_TRACK(board); t.SetStart(kit.pt(*a)); t.SetEnd(kit.pt(*b)); t.SetWidth(mm(width))
            t.SetLayer(pcbnew.F_Cu); t.SetNet(nets[net]); t.SetLocked(True); board.Add(t)
    for net, u, y in VIAS:
        v = pcbnew.PCB_VIA(board); v.SetPosition(kit.pt(u, y)); v.SetWidth(mm(.5)); v.SetDrill(mm(.25))
        v.SetNet(nets[net]); v.SetLocked(True); board.Add(v)


def stitch(board, gnd):
    """Join front and back ground with a grid of vias wherever one fits."""
    pads = [p for f in board.GetFootprints() for p in f.Pads()]
    tracks = list(board.GetTracks())

    def fits(v):
        for layer in (pcbnew.F_Cu, pcbnew.B_Cu):
            shape = v.GetEffectiveShape(layer)
            if any(p.IsOnLayer(layer) and p.GetEffectiveShape(layer).Collide(shape, mm(.16)) for p in pads): return False
            if any(t.IsOnLayer(layer) and t.GetNetCode() != gnd.GetNetCode() and t.GetEffectiveShape(layer).Collide(shape, mm(.16)) for t in tracks): return False
        return all((t.GetPosition() - v.GetPosition()).EuclideanNorm() > mm(.8) for t in tracks if t.Type() == pcbnew.PCB_VIA_T)

    spots = [(u, y) for u in (.95, -1.3, 0) for y in (4.5, 8, 12)] + [(-12 + 1.6 * i, 17 + 1.6 * j) for i in range(16) for j in range(15)]
    for u, y in spots:
        if math.hypot(u, y - 38.9) < 2.6: continue                     # screw head and post
        v = pcbnew.PCB_VIA(board); v.SetPosition(kit.pt(u, y)); v.SetWidth(mm(.5)); v.SetDrill(mm(.25)); v.SetNet(gnd)
        if fits(v): board.Add(v); tracks.append(v)


def finish(board, gnd):
    stitch(board, gnd)
    for text, u, y in (("OLED v1", -5, 38.4), ("L", -12, 24.8), ("R", 12, 24.8)):
        s = pcbnew.PCB_TEXT(board); s.SetText(text); s.SetLayer(pcbnew.F_SilkS); s.SetPosition(kit.pt(u, y))
        s.SetTextSize(VECTOR2I(mm(1), mm(1))); s.SetTextThickness(mm(.15)); board.Add(s)
    body = [(-12.7, 16.3), (12.7, 16.3), (12.7, 40.7), (-12.7, 40.7)]
    tongue = [(-4.1, 16.3), (-4.1, 2), (4.9, 2), (4.9, 16.3)]          # back only; the front has the slot contacts
    for layer, outline in ((pcbnew.F_Cu, body), (pcbnew.B_Cu, body[:1] + tongue + body[1:])):
        z = pcbnew.ZONE(board); z.SetLayer(layer); z.SetNet(gnd)
        z.AddPolygon(pcbnew.VECTOR_VECTOR2I([kit.pt(u, y) for u, y in outline]))
        z.SetLocalClearance(mm(.15)); z.SetMinThickness(mm(.15)); z.SetThermalReliefGap(mm(.2))
        z.SetThermalReliefSpokeWidth(mm(.2)); z.SetIslandRemovalMode(pcbnew.ISLAND_REMOVAL_MODE_ALWAYS); board.Add(z)
    pcbnew.ZONE_FILLER(board).Fill(board.Zones())


def place_step(netlist, out):
    parts, pins = kit.read_netlist(netlist)
    board = pcbnew.LoadBoard(out)
    if board.GetFootprints(): sys.exit("start from an empty board: KiCad's Python breaks when a filled one is cleared")
    set_rules(board)
    nets = {}
    for name in sorted(set(pins.values())):
        nets[name] = pcbnew.NETINFO_ITEM(board, name); board.Add(nets[name])
    place(board, parts, pins, nets)
    hand_route(board, nets)
    pcbnew.SaveBoard(out, board)
    if not pcbnew.ExportSpecctraDSN(board, out.replace(".kicad_pcb", ".dsn")): sys.exit("no .dsn written")


def route_step(out, routes):
    board = pcbnew.LoadBoard(out)
    if not pcbnew.ImportSpecctraSES(board, routes): sys.exit("could not read " + routes)
    finish(board, board.GetNetsByName()["GND"])
    pcbnew.SaveBoard(out, board)


if __name__ == "__main__":
    {"place": place_step, "route": route_step}[sys.argv[1]](*sys.argv[2:])
