"""Back shell: back wall, battery pocket, screw columns, top hooks, reset pinhole."""
import params as p
from shapes import box, cyl, rbox, fuse, cut


def make():
    outer = rbox(-p.OUT_X, p.OUT_X, p.OUT_BOTTOM, p.OUT_TOP, p.SPLIT_Z, p.BACK_OUT, p.CORNER_R + p.WALL)
    rim = [e for f in outer.Faces if abs(f.CenterOfMass.z - p.BACK_OUT) < 1e-6 for e in f.Edges]
    outer = outer.makeChamfer(1.0, rim)
    shell = cut(outer, rbox(-p.IN_X, p.IN_X, p.IN_BOTTOM, p.IN_TOP, p.SPLIT_Z - 1, p.BACK_IN, p.CORNER_R))
    f, t = p.FIT, p.TONGUE_T
    z0, z1 = p.SPLIT_Z - p.TONGUE_H, p.BACK_IN + 0.2      # full depth, so it prints without an overhang
    tongue = cut(rbox(-p.IN_X + f, p.IN_X - f, p.IN_BOTTOM + f, p.IN_TOP - f, z0, z1, p.CORNER_R - f),
                 rbox(-p.IN_X + f + t, p.IN_X - f - t, p.IN_BOTTOM + f + t, p.IN_TOP - f - t, z0 - 1, z1 + 1,
                      p.CORNER_R - f - t))
    bridge = cut(rbox(-p.IN_X - 0.3, p.IN_X + 0.3, p.IN_BOTTOM - 0.3, p.IN_TOP + 0.3, p.SPLIT_Z, z1, p.CORNER_R),
                 rbox(-p.IN_X + f + t, p.IN_X - f - t, p.IN_BOTTOM + f + t, p.IN_TOP - f - t, z0 - 1, z1 + 1,
                      p.CORNER_R - f - t))
    adds = [tongue, bridge]
    y1 = p.IN_TOP - f
    for s in (-1, 1):
        x = s * p.HOOK_X
        adds += [box(x - p.HOOK_W / 2, x + p.HOOK_W / 2, y1 - t, y1, p.HOOK_Z0, p.SPLIT_Z),
                 box(x - p.HOOK_W / 2, x + p.HOOK_W / 2, y1 - t, y1 + f + p.HOOK_OUT, p.HOOK_Z0, p.HOOK_Z1)]
    top = p.BACK_IN + 0.2
    w, y0 = p.BAT_W / 2, p.BAT_TOP - p.BAT_H
    r0 = p.BACK_IN - p.RIB_H
    adds += [box(-w - p.RIB_T, -w, y0 - p.RIB_T, p.BAT_TOP, r0, top), box(w, w + p.RIB_T, y0 - p.RIB_T, p.BAT_TOP, r0, top),
             box(-w, w, y0 - p.RIB_T, y0, r0, top)]
    battery_space = box(-w, w, y0, p.BAT_TOP, 0, top + 1)        # columns are flattened where they meet the battery
    adds += [cyl(x, y, p.BOARD_T + 0.05, top, p.COLUMN_D).cut(battery_space) for x, y in p.CASE_SCREWS]
    # two pads hold the top of the board; the right one sits above SW1
    adds += [box(-22.4, -18.7, 17.0, 20.8, p.BOARD_T + 0.1, top), box(18.7, 22.4, 19.2, 20.8, p.BOARD_T + 0.1, top)]
    shell = fuse(shell, *adds)
    cuts = [cyl(p.RESET_X, p.RESET_Y, p.BACK_IN - 1, p.BACK_OUT + 1, p.RESET_D)]
    for x, y in p.CASE_SCREWS:
        cuts += [cyl(x, y, 0, p.BACK_OUT + 1, p.SCREW_D), cyl(x, y, p.BACK_OUT - p.HEAD_DEPTH, p.BACK_OUT + 1, p.HEAD_D)]
    return cut(shell, *cuts)
