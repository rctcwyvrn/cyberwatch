"""Tracks and vias of the RFID shard, kept in tracks.csv, plus the width and spacing rules they were routed with.
Run: python routing.py BOARD.kicad_pcb, to save a routed board's tracks into tracks.csv."""
import csv, os, sys
import pcbnew
from pcbnew import FromMM as mm, VECTOR2I

FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "tracks.csv")
# class: (track width, clearance, nets)
CLASSES = {
    "Antenna": (0.25, 0.1, ["*/HF_*", "*/RFO?"]),
    "Coil": (0.25, 0.2, ["*/LF_COIL", "*/LF_RC", "*/LF_DET", "*/LF_LOAD"]),   # up to 63 V
    "CoilDrive": (0.25, 0.1, ["*/LF_OUT?"]),
    "Supply": (0.2, 0.1, ["GND", "+3V3", "+1V1", "*/3V3_LF", "*/NFC_VDD_*"]),
}


def set_classes(board):
    settings = board.GetDesignSettings().m_NetSettings
    for name, (width, clearance, nets) in CLASSES.items():
        c = pcbnew.NETCLASS(name)
        c.SetTrackWidth(mm(width)); c.SetClearance(mm(clearance)); c.SetViaDiameter(mm(0.45)); c.SetViaDrill(mm(0.2))
        settings.SetNetclass(name, c)
        for net in nets:
            settings.SetNetclassPatternAssignment(net, name)


def add(board):
    """Put the saved tracks on the board. Positions are KiCad's own units (nm), so nothing is rounded."""
    with open(FILE, newline="") as f:
        for net, layer, width, x1, y1, x2, y2 in csv.reader(f):
            via = layer == "via"
            t = pcbnew.PCB_VIA(board) if via else pcbnew.PCB_TRACK(board)
            t.SetWidth(int(width)); t.SetNet(board.FindNet(net))
            if via:
                t.SetPosition(VECTOR2I(int(x1), int(y1))); t.SetDrill(mm(0.2))
            else:
                t.SetStart(VECTOR2I(int(x1), int(y1))); t.SetEnd(VECTOR2I(int(x2), int(y2))); t.SetLayer(board.GetLayerID(layer))
            board.Add(t)


def save(path):
    board, rows = pcbnew.LoadBoard(path), []
    for t in board.Tracks():
        via = t.Type() == pcbnew.PCB_VIA_T
        a, b = t.GetStart(), t.GetEnd()
        rows.append([t.GetNetname(), "via" if via else board.GetLayerName(t.GetLayer()),
                     t.GetWidth(pcbnew.F_Cu) if via else t.GetWidth(), a.x, a.y, b.x, b.y])
    with open(FILE, "w", newline="") as f:
        csv.writer(f, lineterminator="\n").writerows(sorted(rows, key=str))


if __name__ == "__main__":
    save(sys.argv[1])
