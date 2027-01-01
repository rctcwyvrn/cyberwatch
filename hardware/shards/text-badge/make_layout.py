"""Make text-badge.kicad_pcb from the schematic's netlist: outline, parts, tracks and ground fill.
Run: python make_layout.py NETLIST OUT.kicad_pcb, with a Python that has KiCad's pcbnew and KICAD10_FOOTPRINT_DIR set."""
import os, re, sys
import pcbnew
from pcbnew import FromMM as mm, VECTOR2I
from routes import tracks

HERE = os.path.dirname(os.path.abspath(__file__))
LIBS = {"cyberwatch": os.path.join(HERE, "../../lib/cyberwatch.pretty")}
OX, OY = 100.0, 50.0                       # tip of the tongue on the sheet
CU, CY = -0.65, 19.5                       # driver centre from the tongue's origin; all (u, y) below start here
COL = [-6.0 + 0.8 * c for c in range(16)]  # columns of lights
ROW1, PITCH, PAD = 4.8, 1.0, 0.54          # first anode row, row pitch, anode to cathode
PLACE = {"U1": (0, 0, 90), "U2": (-5.5, -0.65, 90), "C4": (5.6, -2.4, 0), "C3": (5.6, -1.4, 0), "C2": (5.6, -0.4, 0),
         "C1": (5.6, 0.9, 0), "R1": (5.6, 1.9, 0), "C5": (-5.9, 2.1, 0)}
FAB_REFS = ("U1", "U2", "C1", "C2", "C3", "C4", "C5", "R1")


def pt(u, y):
    return VECTOR2I(mm(OX + CU + u), mm(OY + CY + y))


def read_netlist(path):
    text = open(path).read()
    parts, nets = {}, {}
    comps, netpart = text.split("(nets", 1)
    for b in re.split(r"\(comp\s", comps)[1:]:
        g = lambda p: re.search(p, b)[1]
        parts[g(r'\(ref "([^"]+)"')] = dict(descr=g(r'\(description "([^"]*)"'), sheet=(re.findall(r'\(datasheet "([^"]*)"', b) or [""])[0],
                                            value=g(r'\(value "([^"]*)"'), fp=g(r'\(footprint "([^"]+)"'),
                                            path=re.findall(r'\(tstamps "([^"]+)"', b)[-1], lcsc=(re.findall(r'\(name "LCSC"\)\s*\(value "([^"]*)"|\(field\s*\(name "LCSC"\)\s*"([^"]*)"', b) or [("", "")])[0])
    for b in re.split(r"\(net\s*\(code", netpart)[1:]:
        name = re.search(r'\(name "([^"]*)"', b)[1]
        for ref, pin in re.findall(r'\(ref "([^"]+)"\)\s*\(pin "([^"]+)"', b):
            nets[ref, pin] = name
    return parts, nets


def load(fpid):
    lib, name = fpid.split(":")
    folder = LIBS.get(lib) or os.path.join(os.environ["KICAD10_FOOTPRINT_DIR"], lib + ".pretty")
    fp = pcbnew.FootprintLoad(folder, name)
    fp.SetFPID(pcbnew.LIB_ID(lib, name))
    return fp


def zone(board, net, layer, y0, y1):
    z = pcbnew.ZONE(board)
    z.SetLayer(layer); z.SetNet(net)
    z.AddPolygon(pcbnew.VECTOR_VECTOR2I([pt(u, y) for u, y in ((-7.0, y0), (7.0, y0), (7.0, y1), (-7.0, y1))]))
    z.SetLocalClearance(mm(0.15)); z.SetMinThickness(mm(0.15))
    z.SetThermalReliefGap(mm(0.15)); z.SetThermalReliefSpokeWidth(mm(0.2))
    z.SetIslandRemovalMode(pcbnew.ISLAND_REMOVAL_MODE_ALWAYS)
    board.Add(z)


def set_rules(board):
    """JLCPCB two-layer limits (jlcpcb.com/capabilities/pcb-capabilities, read 2026-12-31), kept to sizes without extra cost."""
    s = board.GetDesignSettings()
    s.SetBoardThickness(mm(0.8))
    s.m_MinClearance = s.m_TrackMinWidth = mm(0.1)
    s.m_ViasMinSize, s.m_MinThroughDrill = mm(0.45), mm(0.2)
    s.m_HoleClearance = s.m_HoleToHoleMin = mm(0.2)
    s.m_CopperEdgeClearance = mm(0.25)
    c = s.m_NetSettings.GetDefaultNetclass()
    c.SetClearance(mm(0.1)); c.SetTrackWidth(mm(0.11)); c.SetViaDiameter(mm(0.45)); c.SetViaDrill(mm(0.2))


def main(netlist, out):
    parts, pins = read_netlist(netlist)
    board = pcbnew.LoadBoard(os.path.join(HERE, "text-badge.kicad_pro").replace(".kicad_pro", ".kicad_pcb"))
    for item in list(board.Footprints()) + list(board.Tracks()) + list(board.Zones()) + list(board.Drawings()):
        board.Remove(item)
    set_rules(board)
    nets = {}
    for name in sorted(set(pins.values())):
        nets[name] = pcbnew.NETINFO_ITEM(board, name); board.Add(nets[name])
    for ref, p in parts.items():
        fp = load(p["fp"]); board.Add(fp)
        fp.SetField("Description", p["descr"]); fp.SetField("Datasheet", p["sheet"])
        fp.SetReference(ref); fp.SetValue(p["value"]); fp.SetPath(pcbnew.KIID_PATH("/" + p["path"]))
        if ref[0] == "D":
            i, c = divmod(int(ref[1:]) - 1, 16)
            u, y, rot = COL[c], ROW1 + i * PITCH + PAD / 2, 90
        else:
            u, y, rot = PLACE.get(ref, (-CU, -CY, 0))
        if any(p["lcsc"]):
            fp.SetField("LCSC", max(p["lcsc"])); fp.GetField("LCSC").SetVisible(False)
        fp.SetPosition(pt(u, y)); fp.SetOrientationDegrees(rot)
        for pad in fp.Pads():
            if (ref, pad.GetNumber()) in pins: pad.SetNet(nets[pins[ref, pad.GetNumber()]])
        if ref in FAB_REFS or ref == "J1":
            r = fp.Reference(); r.SetLayer(pcbnew.F_Fab); r.SetTextSize(VECTOR2I(mm(0.6), mm(0.6))); r.SetTextThickness(mm(0.1)); r.SetPosition(fp.GetPosition())
    body = load("cyberwatch:Shard_Body_14x21.5mm"); board.Add(body)
    body.SetReference("BD1"); body.Reference().SetVisible(False); body.SetPosition(pt(-CU, -CY))
    for net, layer, width, path in tracks(COL, ROW1, PITCH, PAD, CY):
        n = nets.get(net) or nets["/" + net]
        if layer == "via":
            v = pcbnew.PCB_VIA(board); v.SetPosition(pt(*path)); v.SetWidth(mm(0.45)); v.SetDrill(mm(0.2)); v.SetNet(n); board.Add(v)
            continue
        for a, b in zip(path, path[1:]):
            if a == b: continue
            t = pcbnew.PCB_TRACK(board); t.SetStart(pt(*a)); t.SetEnd(pt(*b)); t.SetWidth(mm(width))
            t.SetLayer(pcbnew.F_Cu if layer == "F" else pcbnew.B_Cu); t.SetNet(n); board.Add(t)
    for text, u in (("TEXT", -4.7), ("v1", 4.7)):
        s = pcbnew.PCB_TEXT(board); s.SetText(text); s.SetLayer(pcbnew.F_SilkS); s.SetPosition(pt(u, 16.3))
        s.SetTextSize(VECTOR2I(mm(1), mm(1))); s.SetTextThickness(mm(0.15)); board.Add(s)
    zone(board, nets["GND"], pcbnew.B_Cu, 0.8 - CY, 37.2 - CY)
    zone(board, nets["GND"], pcbnew.F_Cu, 16.3 - CY, 37.2 - CY)
    pcbnew.ZONE_FILLER(board).Fill(board.Zones())
    pcbnew.SaveBoard(out, board)


if __name__ == "__main__":
    main(*sys.argv[1:])
