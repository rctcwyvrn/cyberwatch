"""Every dimension of the case, in mm. X right and Y up as in KiCad's board view, origin at the display centre
(KiCad 100, 100). Z = 0 is the board's front face; positive Z points at the wearer's chest."""
# Board
BOARD_X, BOARD_TOP, BOARD_BOTTOM, BOARD_T = 22.5, 21.0, -39.0, 1.6
CASE_SCREWS = [(-19.5, -27.15), (19.5, -27.15)]            # H5, H6
# Display module (Waveshare 1.69 touch drawing)
SPACER, MODULE_T = 2.0, 9.3
GLASS_W, GLASS_H, GLASS_R, GLASS_T = 33.13, 41.13, 7.0, 1.8
# Shell
WALL, FRONT_WALL, BACK_WALL = 2.0, 1.0, 1.6
GAP = 0.6                    # board edge to wall
GAP_TOP = 2.4                # room for the display cable to wrap over the board's top edge
GLASS_GAP = 0.2              # glass to front lip
LIP = 1.5                    # how far the lip covers the glass border
CORNER_R = 3.0               # inside corner
SPLIT_Z = 8.2                # where the back shell meets the front shell
FIT = 0.2                    # clearance between printed parts
TONGUE_T, TONGUE_H = 1.1, 1.5
# Battery: allowance for a "503450" cell with its protection board
BAT_W, BAT_H, BAT_T = 35.0, 52.2, 5.0
BAT_TOP = 22.1
TALLEST_UNDER_BAT = 4.25     # J3
BAT_SLACK = 0.8
RIB_T, RIB_H = 1.0, 2.5
# M2 screws and heat-set inserts
POST_D, INSERT_D, INSERT_DEPTH = 6.4, 3.2, 6.0
COLUMN_D, SCREW_D, HEAD_D, HEAD_DEPTH = 4.6, 2.3, 4.2, 1.2
# Hooks at the top edge
HOOK_X, HOOK_W, HOOK_OUT, HOOK_Z0, HOOK_Z1 = 13.5, 6.0, 0.8, 5.0, 6.4
# Lanyard loop
LOOP_R, LOOP_HOLE_R, LOOP_T, LOOP_RISE = 7.0, 3.0, 6.0, 4.0
# Buttons SW1-SW3
BTN_Y, BTN_Z = [16.6, 10.5, 4.0], 2.3
BTN_W, BTN_Z0, BTN_Z1, BTN_SLOT = 4.4, -9.0, 4.6, 0.7
BTN_HINGE_T, BTN_HINGE_Z1 = 1.0, -1.0
# USB, sized for the plastic body of a cable plug
USB_Y, USB_Z, USB_W, USB_H = -7.0, 3.23, 12.8, 7.0
# Reset pinhole over SW4
RESET_X, RESET_Y, RESET_D = -16.0, -33.5, 2.0
# Shard: card centre, tip when fully inserted, contact face height
SHARD_X, SHARD_TIP_Y, SHARD_Z = -0.025, -27.27, BOARD_T + 0.7
SHARD_W, SHARD_SHOULDER, SHARD_END, SHARD_T_MAX = 30.0, 16.0, 30.0, 0.9
SHARD_HOLE_Y = 27.9
SLOT_W, SLOT_Z0, SLOT_Z1 = 12.4, 1.7, 3.8
# Shard cap
CAP_WALL, CAP_Z0, CAP_Z1 = 1.6, -7.6, 5.6
CAP_GAP = 0.4                # cap to case
ARM_Z0, ARM_Z1, ARM_SLIT = -5.5, -0.5, 0.7
BARB, BARB_L = 0.8, 1.8
GROOVE_FIT = 0.25
PEG_D, PEG_TONGUE_W, PEG_TONGUE_L = 1.8, 5.0, 9.0

# Derived
IN_X = BOARD_X + GAP
IN_TOP, IN_BOTTOM = BOARD_TOP + GAP_TOP, BOARD_BOTTOM - GAP
OUT_X, OUT_TOP, OUT_BOTTOM = IN_X + WALL, IN_TOP + WALL, IN_BOTTOM - WALL
GLASS_Z = -SPACER - MODULE_T
FRONT_IN = GLASS_Z - GLASS_GAP
FRONT_OUT = FRONT_IN - FRONT_WALL
BACK_IN = BOARD_T + TALLEST_UNDER_BAT + BAT_SLACK + BAT_T
BACK_OUT = BACK_IN + BACK_WALL
