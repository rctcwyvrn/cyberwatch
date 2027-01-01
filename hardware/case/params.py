"""Every dimension of the five-slot case, in mm. X right and Y up as in KiCad's board view, origin at the display
centre (KiCad 100, 100). Z = 0 is the board's front face; positive Z points at the wearer's chest."""
# Board
BOARD_X, BOARD_TOP, BOARD_BOTTOM, BOARD_T = 31.0, 21.0, -57.0, 1.6
PEGS = [(-11.5, -40.9), (11.5, -40.9)]                     # H5, H6: pegs of the back shell locate the board
PEG_D, COLUMN_D = 2.0, 4.6
# Display module (Waveshare 1.69 touch drawing)
SPACER, MODULE_T = 3.0, 9.3
GLASS_W, GLASS_H, GLASS_R, GLASS_T = 33.13, 41.13, 7.0, 1.8
# Shell
WALL, FRONT_WALL, BACK_WALL = 2.0, 1.0, 1.6
GAP = 0.8                    # board edge to wall
GAP_BOTTOM = GAP             # equal, so a small cap fits both the bottom and the side slots
GAP_TOP = 2.4                # room for the display cable to wrap over the board's top edge
GLASS_GAP = 0.2              # glass to front lip
LIP = 1.5                    # how far the lip covers the glass border
CORNER_R = 3.0               # inside corner
SPLIT_Z = 7.0                # where the back shell meets the front shell
FIT = 0.2                    # clearance between printed parts
TONGUE_T, TONGUE_H = 1.1, 1.5
TALLEST = 5.5                # battery plug J2
TALL_GAP = 0.4
# Battery: "103450" cell with its protection board, in front of the board and below the display
BAT_W, BAT_H, BAT_T = 52.0, 34.5, 10.0
BAT_TOP = -22.2
BAT_PAD = 0.6                # extra front wall over the battery
SHEET_T = 0.2                # insulating sheet between battery and board
RIB_T, RIB_GAP = 1.0, 0.15   # pocket ribs; they also support the board from the front
LEAD_Y0, LEAD_Y1, LEAD_CUT = -24.6, -20.9, 1.0             # where the battery lead passes the board's right edge
# Case screws: M2 x 6 into heat-set inserts, in ears outside the board
EAR_X, EAR_Y, EAR_R = 34.6, -50.0, 3.2
INSERT_D, INSERT_DEPTH, SCREW_D, HEAD_D, HEAD_DEPTH = 3.2, 6.0, 2.3, 4.2, 1.0
# Hooks at the top edge
HOOK_X, HOOK_W, HOOK_OUT, HOOK_Z0, HOOK_Z1 = 25.5, 6.0, 0.8, 4.0, 5.2
# Lanyard loop
LOOP_R, LOOP_HOLE_R, LOOP_T, LOOP_RISE = 7.0, 3.0, 6.0, 4.0
# Buttons SW1-SW3
BTN_Y, BTN_Z = [16.6, 10.5, 4.0], 2.3
BTN_W, BTN_Z0, BTN_Z1, BTN_SLOT = 4.4, -9.0, 4.6, 0.7
BTN_HINGE_T, BTN_HINGE_Z1 = 1.0, -1.0
BTN_NUB = 0.2                # nub toward the switch, which ends at X 31.4
# USB, sized for the plastic body of a cable plug
USB_Y, USB_Z, USB_W, USB_H = -7.0, 3.23, 12.8, 7.0
# Infrared openings in the top edge: centre X, width, Z range. The outer half of the wall is wider by IR_FLARE.
IR = [(-18.05, 7.2, 1.4, 5.0), (16.2, 4.0, 1.4, 4.2)]
IR_FLARE = 1.0
# Reset pinhole over SW4
RESET_X, RESET_Y, RESET_D = -19.0, 10.5, 2.0
# Shard sockets: (X, Y) where the slot's centre line meets the board edge, outward direction, shard width, length outside
SLOTS = {"full": ((0.0, -57.0), (0, -1), 26.0, 14.0),
         "small1": ((-23.4, -57.0), (0, -1), 14.0, 10.0), "small2": ((23.4, -57.0), (0, -1), 14.0, 10.0),
         "small3": ((-31.0, -33.4), (-1, 0), 14.0, 10.0), "small4": ((31.0, -33.4), (1, 0), 14.0, 10.0)}
SHARD_IN = 11.73             # card tip to board edge when fully inserted
SHARD_TONGUE = 16.0          # card tip to the wide part
SHARD_Z, SHARD_T = BOARD_T + 0.7, 0.8
SLOT_W, SLOT_Z0, SLOT_Z1 = 12.4, 1.7, 3.8
LATCH_W, LATCH_Z1, LATCH_CLEAR = 8.6, 5.9, 5.2             # opening for the cap's latch, just behind the card opening

LUG_POCKET = (5.2, 1.3, -6.2, -3.8)                        # half width, depth, Z range: takes the cap's lug
# Shard caps. Distances V are measured outward from the board edge, as in slot_box.
CAP_WALL, CAP_FIT, CAP_GAP, CAP_Z0, CAP_Z1 = 1.2, 0.25, 0.4, -7.6, 5.8
CAP_RAIL, CAP_RAIL_T, GROOVE_FIT = 1.0, 1.25, 0.25
SHARD_T_MAX = 0.9
HOLE_FROM_END = 2.1          # the shard's 2.2 mm hole to its outer end
ARM_W, ARM_T, ARM_SLIT, BARB, BARB_L = 8.0, 1.0, 0.7, 0.55, 1.6
BOSS_D, BOSS_PILOT, CAP_HEAD_DEPTH = 4.4, 1.7, 1.4         # M2 x 6 screw cuts its own thread in the boss
THUMB_H = 0.6

# Windowed caps. Positions W are measured along the shard from the tip of its tongue, as in the shard layouts.
LED_LEN, LED_FACE, LED_FLAT = 21.5, -2.2, 5.4              # body length, front of the low part, V where the slope starts
LED_WIN_W, LED_WIN = (23.6, 33.5), 6.6                     # window along and half width; the lights are 24.1 to 33.0
LED_PANE, LED_PANE_T = 0.6, 0.5                            # ledge and depth for a glued-in clear sheet
LED_THIN_RAIL = (33.5, 6.7)                                # small parts reach the board's edge: rail thinned up to W, inner half width
OLED_LEN, OLED_X = 25.0, 6.6                               # body length, display centres
OLED_GLASS, OLED_GLASS_T, OLED_GLASS_W = (24.85, 35.85), 1.25, 12.0
OLED_WIN_W, OLED_WIN, OLED_FLARE = (25.7, 31.9), 5.1, 0.8  # visible area 10.2 x 6.2
OLED_GLASS_Z = -6.05                                       # front of the glass
HOLDER_Z0, HOLDER_Z1, HOLDER_HALF = -6.3, 0.5, 13.05
HOLDER_LEG, HOLDER_LEG_W, HOLDER_LEG_Z1 = 12.0, 14.9, 0.7  # legs beside the connectors, up to the case wall

# RFID shard: cap, former for the 125 kHz coil, and the tool for winding it. Sizes named HALF, CORE and OPEN are half widths.
RFID_LEN, RFID_HOLE, RFID_COIL_AT = 54.0, 13.0, 41.0       # body length; screw hole and loop centre below the shoulder
RFID_FACE, RFID_FLAT = -2.0, 5.4                           # front of the low part, V where the slope starts
NUT_D, NUT_T = 4.62, 1.6                                   # M2 nut across its corners, glued to the contact side
FORMER_HALF, FORMER_CORE, FORMER_OPEN, FORMER_R = 11.9, 9.7, 8.7, 2.0   # flanges, core, opening, corner radius
FORMER_FLANGE, FORMER_WIND = 0.6, 1.4                      # flange thickness, height of the winding
FORMER_STEP, FORMER_FIT = 0.5, 0.1                         # collar that centres the lid
FORMER_SLIT, FORMER_SLIT_X = 0.8, (-4.85, -1.05)           # wire exits, in line with TP10 and TP11
COIL_DEPTH = 1.6                                           # wound depth for about 87 turns of 0.1 mm wire (estimate)
HANDLE_HALF, HANDLE_T, HANDLE_FIT, HANDLE_SHORT = 11.7, 3.0, 0.15, 0.3
HANDLE_PLUG_R, HANDLE_BOLT, HANDLE_SLOT = 1.0, 3.3, 1.4

# Derived
SHOULDER = SHARD_TONGUE - SHARD_IN
IN_X = BOARD_X + GAP
IN_TOP, IN_BOTTOM = BOARD_TOP + GAP_TOP, BOARD_BOTTOM - GAP_BOTTOM
OUT_X, OUT_TOP, OUT_BOTTOM = IN_X + WALL, IN_TOP + WALL, IN_BOTTOM - WALL
GLASS_Z = -SPACER - MODULE_T
FRONT_IN = GLASS_Z - GLASS_GAP
FRONT_OUT = FRONT_IN - FRONT_WALL
BACK_IN = BOARD_T + TALLEST + TALL_GAP
BACK_OUT = BACK_IN + BACK_WALL
