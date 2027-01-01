"""Board edge of the body and the hole for the cap's screw. The tongue's edge comes with its own footprint."""
import math
import pcbnew
from pcbnew import FromMM as mm, VECTOR2I
from geometry import CORNER, HALF, HOLE_Y, LENGTH, pt

NECK = 6.5   # half width where the tongue joins


def _shape(board, kind, *points):
    s = pcbnew.PCB_SHAPE(board, kind)
    if kind == pcbnew.SHAPE_T_ARC:
        s.SetArcGeometry(*[pt(*p) for p in points])
    else:
        s.SetStart(pt(*points[0])); s.SetEnd(pt(*points[1]))
    s.SetWidth(mm(0.05)); s.SetLayer(pcbnew.Edge_Cuts); board.Add(s)


def add(board):
    r, q, h, n = CORNER, CORNER * (1 - math.sqrt(0.5)), HALF, LENGTH
    for side in (-1, 1):
        x = side * h
        _shape(board, pcbnew.SHAPE_T_SEGMENT, (side * NECK, 0), (x - side * r, 0))
        _shape(board, pcbnew.SHAPE_T_ARC, (x - side * r, 0), (x - side * q, q), (x, r))
        _shape(board, pcbnew.SHAPE_T_SEGMENT, (x, r), (x, n - r))
        _shape(board, pcbnew.SHAPE_T_ARC, (x, n - r), (x - side * q, n - q), (x - side * r, n))
    _shape(board, pcbnew.SHAPE_T_SEGMENT, (r - h, n), (h - r, n))
    hole = pcbnew.FOOTPRINT(board)
    p = pcbnew.PAD(hole)
    p.SetAttribute(pcbnew.PAD_ATTRIB_NPTH); p.SetShape(pcbnew.PAD_SHAPE_CIRCLE); p.SetLayerSet(pcbnew.LSET.AllCuMask())
    p.SetSize(VECTOR2I(mm(2.2), mm(2.2))); p.SetDrillSize(VECTOR2I(mm(2.2), mm(2.2))); p.SetPosition(pt(0, HOLE_Y)); hole.Add(p)
    hole.SetReference("H1"); hole.Reference().SetVisible(False)
    hole.SetAttributes(pcbnew.FP_EXCLUDE_FROM_BOM | pcbnew.FP_EXCLUDE_FROM_POS_FILES | pcbnew.FP_BOARD_ONLY)
    board.Add(hole)
