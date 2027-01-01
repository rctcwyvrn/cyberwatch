"""Build the caps and holders of the display and RFID shards, check them against their shards, and write them to out/.
Run from this folder: freecadcmd build_shard_caps.py"""
import os, sys
sys.path.insert(0, os.getcwd())
import FreeCAD as App, MeshPart, Part
from shapes import box
import params as p, cap_led, cap_oled, oled_holder, cap_rfid, coil_former, winding_handle, shard_models, front_shell, back_shell, shard_cap

MIN_OVERLAP = 0.02      # mm3
os.makedirs("out", exist_ok=True)
printed = {"cap_led": cap_led.make(), "cap_oled": cap_oled.make(), "oled_holder": oled_holder.make(),
           "cap_rfid": cap_rfid.make(), "coil_former_base": coil_former.base(), "coil_former_lid": coil_former.lid(),
           "winding_handle": winding_handle.drive(), "winding_clamp": winding_handle.clamp()}
led, oled, rfid = shard_models.led(), shard_models.oled(), shard_models.rfid()
bad = 0


def clash(label, a, b):
    global bad
    for i, s in enumerate(b.Solids):
        if not a.BoundBox.intersect(s.BoundBox): continue
        c = a.common(s)
        if c.Volume > MIN_OVERLAP:
            bad += 1; q = c.BoundBox
            print("CHECK COLLISION", label, i, "mm3", round(c.Volume, 2), *[f"{n} {lo:.1f}..{hi:.1f}" for n, lo, hi in
                  (("x", q.XMin, q.XMax), ("y", q.YMin, q.YMax), ("z", q.ZMin, q.ZMax))])


def swept(shape, length):
    """Every solid's bounding box, drawn out along the whole sliding path: no gaps between steps, and on the safe side."""
    q = [s.BoundBox for s in shape.Solids]
    return Part.makeCompound([box(r.XMin, r.XMax, r.YMin, r.YMax + length, r.ZMin, r.ZMax) for r in q])


for name, s in printed.items():
    ok = s.isValid() and len(s.Solids) == 1
    bad += not ok
    q = s.BoundBox
    print("CHECK", name, "valid" if ok else "INVALID", len(s.Solids), "solid(s), size", round(q.XLength, 1), round(q.YLength, 1), round(q.ZLength, 1))
for n, s in led.items(): clash("cap_led/" + n, printed["cap_led"], s)
inside = dict(oled, holder=printed["oled_holder"])
for n, s in inside.items(): clash("cap_oled/" + n, printed["cap_oled"], s)
for n, s in oled.items(): clash("holder/" + n, printed["oled_holder"], s)
for n in "ab":
    clash("board/cable_" + n, oled["board"], oled["cable_" + n])
    print("CHECK glass_" + n, "to cap mm", round(oled["glass_" + n].distToShape(printed["cap_oled"])[0], 2))
for n, s in rfid.items(): clash("cap_rfid/" + n, printed["cap_rfid"], s)
coil_set = [n for n in rfid if n != "board"]
for i, n in enumerate(coil_set):
    clash("rfid board/" + n, rfid["board"], rfid[n])
    for m in coil_set[i + 1:]: clash(f"{n}/{m}", rfid[n], rfid[m])
for tool in ("winding_handle", "winding_clamp"):
    for n in ("former_base", "former_lid", "coil"): clash(f"{tool}/{n}", printed[tool], rfid[n])
clash("winding_handle/winding_clamp", printed["winding_handle"], printed["winding_clamp"])
print("CHECK rfid to cap mm", *[f"{n} {rfid[n].distToShape(printed['cap_rfid'])[0]:.2f}" for n in coil_set])
for n, s in rfid.items(): clash(f"sliding {n} into cap_rfid", printed["cap_rfid"], swept(s, p.SHOULDER + p.RFID_LEN + 3))
for step in (2, 5, 10, 20, 30, 40):                                   # shard, displays and holder slide in together
    for cap, parts in (("cap_led", led), ("cap_oled", inside)):
        for n, s in parts.items():
            m = s.copy(); m.translate(App.Vector(0, step, 0)); clash(f"sliding {n} at {step} into {cap}", printed[cap], m)
shells = {"front_shell": front_shell.make(), "back_shell": back_shell.make()}
seated = {n: ("cap_oled" if n == "full" else "cap_led") for n in p.SLOTS}
placed = {n: shard_cap.seat(printed[c], p.SLOTS[n]) for n, c in seated.items()}
placed["holder"] = shard_cap.seat(printed["oled_holder"], p.SLOTS["full"])
names = list(placed)
for i, n in enumerate(names):
    for m, s in shells.items(): clash(f"{n}/{m}", placed[n], s)
    for m in names[i + 1:]: clash(f"{n}/{m}", placed[n], placed[m])
full_rfid = shard_cap.seat(printed["cap_rfid"], p.SLOTS["full"])       # the RFID cap instead of the OLED cap
for m, s in shells.items(): clash(f"cap_rfid/{m}", full_rfid, s)
for n in names:
    if n not in ("full", "holder"): clash(f"cap_rfid/{n}", full_rfid, placed[n])
for name, s in printed.items():
    MeshPart.meshFromShape(Shape=s, LinearDeflection=0.05, AngularDeflection=0.3).write(f"out/{name}.stl")
    s.exportStep(f"out/{name}.step")
doc = App.newDocument("shard_caps")
for group, parts, dx in (("led", dict(led, cap=printed["cap_led"]), -25), ("oled", dict(inside, cap=printed["cap_oled"]), 10),
                         ("rfid", dict(rfid, cap=printed["cap_rfid"]), 50)):
    for n, s in parts.items():
        m = s.copy(); m.translate(App.Vector(dx, 0, 0)); doc.addObject("Part::Feature", f"{group}_{n}").Shape = m
doc.recompute(); doc.saveAs(os.path.abspath("out/shard_caps.FCStd"))
print("CHECK result:", "OK" if not bad else f"{bad} problem(s)")
