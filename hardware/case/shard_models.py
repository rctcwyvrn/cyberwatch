"""The shards that have their own caps as solids, in the caps' position (slot at the origin, outward is -Y). The boards
come from KiCad; lights, connectors, glass, cables, the nut and the coil are plain shapes."""
import subprocess
import FreeCAD as App, Part
import coil_former
import params as p
from shapes import box, cyl, fuse

FACE = p.SHARD_Z                                                     # contact side of the board, toward the viewer


def _board(name):
    out = f"out/shard_{name}.step"
    subprocess.run(["kicad-cli", "pcb", "export", "step", "--no-dnp", "--subst-models", "-f", "-o", out,
                    f"../shards/{name}/{name}.kicad_pcb"], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, check=True)
    s = Part.read(out)
    s.translate(App.Vector(-99.35, 50, 0))                           # body centre line and tongue tip on the sheet
    s.rotate(App.Vector(), App.Vector(0, 1, 0), 180)
    face = max(s.Solids, key=lambda q: q.Volume).BoundBox.ZMin       # largest solid is the bare board
    s.translate(App.Vector(0, p.SHARD_IN, FACE - face))
    return s


def led():
    y = lambda w: p.SHARD_IN - w
    return {"board": _board("text-badge"), "lights": box(-6.25, 6.25, y(33.0), y(24.1), FACE - 0.3, FACE)}


def rfid():
    """Board with the glued nut, and the coil on its former."""
    return {"board": _board("rfid"), "nut": cyl(0, -(p.SHOULDER + p.RFID_HOLE), FACE - p.NUT_T, FACE, p.NUT_D),
            "former_base": coil_former.base(), "former_lid": coil_former.lid(), "coil": coil_former.winding()}


def oled():
    y = lambda w: p.SHARD_IN - w
    parts, back = {"board": _board("oled-pair")}, p.OLED_GLASS_Z + p.OLED_GLASS_T
    r = (p.HOLDER_Z1 - back) / 2
    for n, x in (("a", -p.OLED_X), ("b", p.OLED_X)):
        parts["connector_" + n] = box(x - 5, x + 5, y(23.45), y(19.95), FACE - 1.0, FACE)
        parts["glass_" + n] = box(x - p.OLED_GLASS_W / 2, x + p.OLED_GLASS_W / 2, y(p.OLED_GLASS[1]), y(p.OLED_GLASS[0]), p.OLED_GLASS_Z, back)
        half = 4.25
        ring = [Part.makeCylinder(q, 2 * half, App.Vector(x - half, y(p.OLED_GLASS[1]), back + r), App.Vector(1, 0, 0)) for q in (r + 0.35, r + 0.05)]
        turn = ring[0].cut(ring[1]).common(box(x - half, x + half, y(p.OLED_GLASS[1]) - 9, y(p.OLED_GLASS[1]), -9, 9))
        flat = box(x - half, x + half, y(p.OLED_GLASS[1]), y(24.5), p.HOLDER_Z1 + 0.05, p.HOLDER_Z1 + 0.35)
        parts["cable_" + n] = fuse(turn, flat)
    return parts
