"""Build every case part, check it, and write STL/STEP/FCStd to out/.
Run from this folder: freecadcmd build.py"""
import os, sys, subprocess
sys.path.insert(0, os.getcwd())
import FreeCAD as App, Part, MeshPart
import params as p, front_shell, back_shell, shard_cap, stand_ins, check

os.makedirs("out", exist_ok=True)
subprocess.run(["kicad-cli", "pcb", "export", "step", "--no-dnp", "--subst-models", "-f", "-o", "out/board.step",
                "../watch/watch.kicad_pcb"], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
printed = {"front_shell": front_shell.make(), "back_shell": back_shell.make()}
caps = {"cap_" + name: shard_cap.make(slot) for name, slot in p.SLOTS.items()}
board = Part.read("out/board.step")
board.translate(App.Vector(-100, 100, 0))
fitted = dict(stand_ins.make(), board=board)
doc = App.newDocument("case")
for name, shape in {**printed, **caps, **fitted}.items():
    doc.addObject("Part::Feature", name).Shape = shape
for name, shape in {**printed, "cap_full": caps["cap_full"], "cap_small": caps["cap_small1"]}.items():
    MeshPart.meshFromShape(Shape=shape, LinearDeflection=0.05, AngularDeflection=0.3).write(f"out/{name}.stl")
    shape.exportStep(f"out/{name}.step")
doc.recompute()
doc.saveAs(os.path.abspath("out/case.FCStd"))
print("CASE outside", [round(v, 2) for v in (2 * p.OUT_X, p.OUT_TOP - p.OUT_BOTTOM, p.BACK_OUT - p.FRONT_OUT)])
check.run(printed, fitted, caps)
