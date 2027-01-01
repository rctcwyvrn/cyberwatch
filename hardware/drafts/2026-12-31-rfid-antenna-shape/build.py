"""Strip and paddle RFID shards on the five-slot case. Run from this folder: freecadcmd build.py
Set MESH_DIR to also write one STL per part."""
import os, sys
HERE = os.getcwd()
CASE = os.path.join(HERE, "..", "..", "case")
sys.path.insert(0, CASE)
sys.dont_write_bytecode = True
import FreeCAD as App, Part, MeshPart
import params as p, shard_cap, stand_ins
from shapes import slot_box, fuse, cut, box, cyl

SLOT = p.SLOTS["full"]
Z0, Z1 = p.SHARD_Z, p.SHARD_Z + p.SHARD_T
b = lambda a, c, h, z0=Z0, z1=Z1: slot_box(SLOT, a, c, h, z0, z1)
S = p.SHOULDER


def ring(v0, v1, half, width, z0, z1):
    return b(v0, v1, half, z0, z1).cut(b(v0 + width, v1 - width, half - width, z0 - 1, z1 + 1))


def shard(kind):
    tongue = b(-p.SHARD_IN, S + 0.1, 5.5)
    if kind == "strip":
        board, a0, a1, half = fuse(tongue, b(S, S + 40, 13)), S + 15, S + 39, 12
    else:
        board, a0, a1, half = fuse(tongue, b(S, S + 14.1, 13), b(S + 14, S + 50, 24)), S + 15, S + 49, 23
    hole = p.BOARD_BOTTOM - S - 14 + p.HOLE_FROM_END      # screw beside the electronics, not inside the antenna
    board = board.cut(cyl(0, hole, Z0 - 1, Z1 + 1, 2.2))
    loop = Part.makeCompound([ring(a0 + i, a1 - i, half - i, 0.5, Z1, Z1 + 0.1) for i in range(4)])
    coil = ring(a0 + 0.5, a1 - 0.5, half - 0.5, 2.5, Z0 - 1.5, Z0)
    y = p.BOARD_BOTTOM - S
    chips = Part.makeCompound([box(-10, -3, y - 11, y - 4, Z1, Z1 + 0.9), box(3, 8, y - 9, y - 4, Z1, Z1 + 0.9),
                               box(3, 7, y - 13, y - 10, Z1, Z1 + 0.6)])
    return {"board": board, "loop": loop, "coil": coil, "chips": chips}


def cap(kind):
    """Current full cap for the first 14 mm, with its latch and screw, then a plain box around the antenna."""
    w, f = p.CAP_WALL, p.CAP_FIT
    length, half = (40, 13) if kind == "strip" else (50, 24)
    neck = shard_cap.make((SLOT[0], SLOT[1], 26.0, 14.0)).common(b(-9, S + 13.5, 20, -30, 30))
    a0, a1 = S + 14 - f, S + length + 0.3
    body = cut(b(a0 - w, a1 + w, half + f + w, p.CAP_Z0, p.CAP_Z1), b(a0, a1, half + f, p.CAP_Z0 + w, p.CAP_Z1 - p.ARM_T),
               b(a0 - w - 1, a0 + 1, 12, p.CAP_Z0 + w, p.CAP_Z1 - p.ARM_T), b(a0 - w - 1, a0 + 1, 13.25, Z0 - .25, Z1 + .25))
    return fuse(neck, body)


shells = {n: Part.read(f"{CASE}/out/{n}.step") for n in ("front_shell", "back_shell")}
small = {f"small{i}": shard_cap.make(p.SLOTS[f"small{i}"]) for i in range(1, 5)}
display = stand_ins.make()["display"]
doc, bad = App.newDocument("shapes"), 0
for kind, dx in (("strip", -50), ("paddle", 50)):
    c, parts = cap(kind), shard(kind)
    for n, other in {**shells, **small, **{k: parts[k] for k in ("board", "loop", "coil", "chips")}}.items():
        v = c.common(other).Volume
        if v > 0.01:
            bad += 1
            print("COLLISION", kind, n, round(v, 2))
    bb = c.BoundBox
    print(kind, "valid", c.isValid(), "solids", len(c.Solids), "cap W", round(bb.XLength, 1), "T", round(p.CAP_Z1 - p.CAP_Z0, 1),
          "hangs below case", round(p.OUT_BOTTOM - bb.YMin, 1))
    for n, s in {**shells, **small, "display": display, "cap": c, **parts}.items():
        s = s.copy(); s.translate(App.Vector(dx, 0, 0))
        doc.addObject("Part::Feature", f"{kind}_{n}").Shape = s
card = Part.makeBox(54, 85.6, 0.8, App.Vector(113, -100, -5))
doc.addObject("Part::Feature", "bank_card").Shape = card
doc.recompute()
doc.saveAs(os.path.join(HERE, "shapes.FCStd"))
if os.environ.get("MESH_DIR"):
    for o in doc.Objects:
        MeshPart.meshFromShape(Shape=o.Shape, LinearDeflection=0.1, AngularDeflection=0.4).write(f"{os.environ['MESH_DIR']}/{o.Name}.stl")
print("collisions", bad)
