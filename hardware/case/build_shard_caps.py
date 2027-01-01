"""Build the windowed caps and the display holder, check them against their shards, and write them to out/.
Run from this folder: freecadcmd build_shard_caps.py"""
import os, sys
sys.path.insert(0, os.getcwd())
import FreeCAD as App, MeshPart, Part
import params as p, cap_led, cap_oled, oled_holder, shard_models, front_shell, back_shell, shard_cap

MIN_OVERLAP = 0.02      # mm3
os.makedirs("out", exist_ok=True)
printed = {"cap_led": cap_led.make(), "cap_oled": cap_oled.make(), "oled_holder": oled_holder.make()}
led, oled = shard_models.led(), shard_models.oled()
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
for name, s in printed.items():
    MeshPart.meshFromShape(Shape=s, LinearDeflection=0.05, AngularDeflection=0.3).write(f"out/{name}.stl")
    s.exportStep(f"out/{name}.step")
doc = App.newDocument("shard_caps")
for group, parts, dx in (("led", dict(led, cap=printed["cap_led"]), -25), ("oled", dict(inside, cap=printed["cap_oled"]), 10)):
    for n, s in parts.items():
        m = s.copy(); m.translate(App.Vector(dx, 0, 0)); doc.addObject("Part::Feature", f"{group}_{n}").Shape = m
doc.recompute(); doc.saveAs(os.path.abspath("out/shard_caps.FCStd"))
print("CHECK result:", "OK" if not bad else f"{bad} problem(s)")
