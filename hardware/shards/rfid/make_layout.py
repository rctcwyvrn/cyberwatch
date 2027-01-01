"""Fill rfid.kicad_pcb from the schematic: outline, loop, parts, saved tracks, planes and JLCPCB limits.
Run: python make_layout.py NETLIST.xml BOARD.kicad_pcb, with KiCad's pcbnew module and KICAD10_FOOTPRINT_DIR set."""
import os, sys
import xml.etree.ElementTree as ET
import pcbnew
from pcbnew import FromMM as mm, VECTOR2I
import loop, outline, routing
from geometry import LENGTH, LOOP_Y, PARTS_END, TIP, pt
from placement import BACK, FRONT

LIB = os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../lib/cyberwatch.pretty")


def load(fpid):
    lib, name = fpid.split(":")
    fp = pcbnew.FootprintLoad(LIB if lib == "cyberwatch" else os.path.join(os.environ["KICAD10_FOOTPRINT_DIR"], lib + ".pretty"), name)
    fp.SetFPID(pcbnew.LIB_ID(lib, name))
    return fp


def set_rules(board):
    """JLCPCB four-layer limits, kept to sizes without extra cost."""
    board.SetCopperLayerCount(4)
    s = board.GetDesignSettings()
    s.SetBoardThickness(mm(0.8))
    s.m_MinClearance = s.m_TrackMinWidth = mm(0.1)
    s.m_ViasMinSize, s.m_MinThroughDrill = mm(0.45), mm(0.2)
    s.m_MinResolvedSpokes = 1                    # ground pads also have their own tracks
    s.m_HoleClearance, s.m_HoleToHoleMin, s.m_CopperEdgeClearance = mm(0.2), mm(0.25), mm(0.25)
    c = s.m_NetSettings.GetDefaultNetclass()
    c.SetClearance(mm(0.1)); c.SetTrackWidth(mm(0.12)); c.SetViaDiameter(mm(0.45)); c.SetViaDrill(mm(0.2))


def area(board, y0, y1, layer=None, net=None):
    """A copper plane, or with no net an area that keeps copper out, notched for the loop's underpass."""
    x, deep = loop.START + loop.GAP, loop.path()[-1][1] + 0.45
    notch = [(x - 0.4, y0), (x - 0.4, deep), (x + 0.4, deep), (x + 0.4, y0)] if net is None else []
    z = pcbnew.ZONE(board)
    z.AddPolygon(pcbnew.VECTOR_VECTOR2I([pt(*p) for p in [(-12.7, y0)] + notch + [(12.7, y0), (12.7, y1), (-12.7, y1)]]))
    if net is None:
        z.SetIsRuleArea(True); z.SetLayerSet(pcbnew.LSET.AllCuMask()); z.SetZoneName("antenna")
        z.SetDoNotAllowTracks(True); z.SetDoNotAllowVias(True); z.SetDoNotAllowZoneFills(True)
        z.SetDoNotAllowPads(False); z.SetDoNotAllowFootprints(False)
    else:
        z.SetLayer(layer); z.SetNet(net); z.SetLocalClearance(mm(0.2)); z.SetMinThickness(mm(0.15))
        z.SetThermalReliefGap(mm(0.2)); z.SetThermalReliefSpokeWidth(mm(0.2))
    board.Add(z)


def keep_vias_off_tongue(board):
    """A via in a slot contact would catch the socket's springs."""
    z = pcbnew.ZONE(board)
    z.AddPolygon(pcbnew.VECTOR_VECTOR2I([pt(x, y) for x, y in ((-6, -16), (7, -16), (7, -1.5), (-6, -1.5))]))
    z.SetIsRuleArea(True); z.SetLayerSet(pcbnew.LSET.AllCuMask()); z.SetZoneName("tongue")
    z.SetDoNotAllowVias(True); z.SetDoNotAllowTracks(False); z.SetDoNotAllowZoneFills(False)
    z.SetDoNotAllowPads(False); z.SetDoNotAllowFootprints(False)
    board.Add(z)


def add_part(board, comp, pins, nets):
    ref = comp.get("ref")
    fp = loop.make(board) if ref == "AE1" else load(comp.findtext("footprint"))
    board.Add(fp)
    fp.SetReference(ref); fp.SetValue(comp.findtext("value"))
    fp.SetField("Datasheet", comp.findtext("datasheet") or ""); fp.SetField("Description", comp.findtext("description") or "")
    for f in comp.iter("field"):
        if f.get("name") in ("LCSC", "Rating"):
            fp.SetField(f.get("name"), f.text or ""); fp.GetField(f.get("name")).SetVisible(False)
    sheet = comp.find("sheetpath").get("tstamps")
    fp.SetPath(pcbnew.KIID_PATH(sheet + comp.findtext("tstamps").split()[0]))
    for pad in fp.Pads():
        number = "2" if ref == "AE1" and pad.GetNumber() == "3" else pad.GetNumber()
        if (ref, number) in pins:
            pad.SetNet(nets[pins[ref, number]])
    if ref == "J1":
        fp.SetPosition(VECTOR2I(mm(TIP[0]), mm(TIP[1])))
    elif ref in BACK:
        fp.SetPosition(pt(*BACK[ref])); fp.Flip(fp.GetPosition(), pcbnew.FLIP_DIRECTION_LEFT_RIGHT)
    elif ref != "AE1":
        x, y, turn = FRONT[ref]
        fp.SetOrientationDegrees(turn); fp.SetPosition(pt(x, y))
    r = fp.Reference()
    r.SetLayer(pcbnew.B_Fab if ref in BACK else pcbnew.F_Fab)
    r.SetTextSize(VECTOR2I(mm(0.5), mm(0.5))); r.SetTextThickness(mm(0.08))
    if ref != "AE1":
        r.SetPosition(fp.GetPosition())
    if ref in BACK:                                 # pad name in silkscreen, on the side away from the edge
        x, y = BACK[ref]
        v = fp.Value()
        v.SetLayer(pcbnew.B_SilkS); v.SetVisible(True); v.SetTextSize(VECTOR2I(mm(0.8), mm(0.8))); v.SetTextThickness(mm(0.12))
        v.SetHorizJustify(pcbnew.GR_TEXT_H_ALIGN_LEFT if x > 0 else pcbnew.GR_TEXT_H_ALIGN_RIGHT)
        v.SetPosition(pt(x - 1.1 if x > 0 else x + 1.1, y))


def main(netlist, path):
    tree, board = ET.parse(netlist), pcbnew.LoadBoard(path)
    for item in list(board.Footprints()) + list(board.Tracks()) + list(board.Zones()) + list(board.Drawings()):
        board.Delete(item)                          # Remove() crashes later, when Python frees the items
    set_rules(board); routing.set_classes(board)
    nets, pins = {}, {}
    for n in tree.iter("net"):
        name = n.get("name")
        if name.startswith("unconnected-"):
            name = name.replace("/", "{slash}")     # as KiCad stores it on the board
        nets[name] = board.FindNet(name)
        if nets[name] is None:
            nets[name] = pcbnew.NETINFO_ITEM(board, name); board.Add(nets[name])
        pins.update({(q.get("ref"), q.get("pin")): name for q in n.iter("node")})
    for comp in tree.iter("comp"):
        add_part(board, comp, pins, nets)
    outline.add(board)
    area(board, LOOP_Y - 0.05, LENGTH - 0.3); keep_vias_off_tongue(board)
    area(board, -15.5, PARTS_END, pcbnew.In1_Cu, nets["GND"])
    area(board, -15.5, PARTS_END, pcbnew.In2_Cu, nets["+3V3"])
    for layer in (pcbnew.F_Cu, pcbnew.B_Cu):
        area(board, 0.3, PARTS_END, layer, nets["GND"])
    routing.add(board)
    pcbnew.ZONE_FILLER(board).Fill(board.Zones())
    pcbnew.SaveBoard(path, board)


if __name__ == "__main__":
    main(*sys.argv[1:])
