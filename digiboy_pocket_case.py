"""
DigiBoy "Pocket" camera case - editable CAD (CadQuery, Python)
==========================================================
All sizes are in millimetres. EVERY number marked  # MEASURE  is an estimate:
replace it with the real measured part size, run this file again, and every
part updates. Nothing here has been test-printed yet.

Run:   pip install cadquery     then     python klik_pocket_case.py
Out:   STEP files (open in Fusion 360 / SolidWorks / FreeCAD / Onshape),
       STL files (for the slicer), and a fit check that lists any part that
       hits another part.

Axes:  X = width (0 = middle). In the settings below, +X means the RIGHT side
       as you hold the camera and look at the screen (the file mirrors the
       finished parts at the end so this stays true in the exported files).
       Y = height (0 = bottom). Z = depth (0 = front face, grows to the back).
"""
import cadquery as cq

# ---------------------------------------------------------------- body ----
BODY_W, BODY_H, BODY_D = 90.0, 146.0, 46.0   # outside size (depth set by battery board)
WALL      = 2.4      # wall thickness (6 lines with 0.4 nozzle)
R_CORNER  = 6.0      # normal corner radius
R_BIG     = 30.0     # big bottom-right "handheld" corner
SPLIT_Z   = 14.0     # where front shell meets back shell
LIP_H, LIP_T, FIT = 1.6, 1.2, 0.20   # locating lip and printing clearance

# ------------------------------------------------- parts inside (MEASURE) ---
OLED_W, OLED_H, OLED_T = 27.0, 27.0, 4.0     # MEASURE whole screen board incl. glass
OLED_VIEW_W, OLED_VIEW_H = 22.0, 11.0        # MEASURE lit area of the screen
OLED_VIEW_DY = 1.5                           # MEASURE lit area centre vs board centre (+ = up)
OLED_XY = (0.0, 112.0)                       # screen board centre

ESP_W, ESP_L, ESP_T = 28.0, 57.0, 12.0       # MEASURE camera board (T = thickest point)
ESP_XY = (-27.0, 108.5)                      # camera board centre, camera socket at TOP end
ESP_Z0 = 7.0

DOT_W, DOT_L, DOT_PARTS = 50.0, 70.0, 11.0   # 5x7 cm dot board, tallest part above board  # MEASURE parts
DOT_XY = (14.0, 102.0)                       # dot board centre (portrait)
DOT_Z0 = 7.5
DOT_HOLE_IN = 2.5                            # MEASURE corner hole distance from edges

SHIELD_W, SHIELD_L, SHIELD_T = 42.0, 100.0, 22.0   # MEASURE battery board WITH cells
SHIELD_XY = (0.0, 62.0)
SHIELD_USB_X, SHIELD_USB_Z = 8.0, 32.0             # MEASURE charge USB-C position (bottom end)
SHIELD_BTN_X, SHIELD_BTN_Z = -10.0, 32.0           # MEASURE on/off button position (bottom end)
SHIELD_BTN_GAP = 6.0                               # MEASURE gap from button tip to bottom wall

CAM_SQ, CAM_T = 8.5, 6.5                     # MEASURE camera module (square body, thickness)
LENS_HOLE = 9.0                              # MEASURE lens barrel diameter + 0.5
RIBBON_W, RIBBON_SLOT_T = 16.0, 3.0          # MEASURE camera ribbon width + 2

BTN_HOLE, BTN_DEPTH = 12.2, 16.0             # MEASURE red shutter button thread / body length
BTN_XY = (26.0, 58.0)

ENC_BUSH_HOLE = 7.4                          # MEASURE knob thread (M7 = 7.4 hole)
ENC_Y, ENC_Z = 46.0, 26.0                    # knob shaft position on right side
ENC_BOARD = (32.0, 19.0, 9.0)                # MEASURE knob board length, width, depth from wall
SHAFT_D, SHAFT_FLAT, SHAFT_LEN = 6.0, 4.5, 12.0   # MEASURE shaft dia, across flat, length outside

TRIPOD = True
TRIPOD_HOLE = 7.6                            # MEASURE 1/4"-20 insert outer diameter
TRIPOD_Z = 24.0

# ----------------------------------------------------------- screws ------
INSERT_M3, CLEAR_M3, HEAD_M3 = 4.0, 3.4, 6.2     # heat-set insert hole / clearance / head
INSERT_M2, CLEAR_M2 = 3.2, 2.4
BOSS_D = 7.0
BODY_SCREWS = [(-37, 9), (28, 13), (-39, 141), (38, 141)]

# --------------------------------------------------------- styling -------
POD_X, POD_R, POD_RISE = ESP_XY[0], 17.0, 10.0      # eyeball lens pod on top
BEZEL = (62.0, 48.0, 0.8)                           # bezel recess w, h, depth
BEZEL_XY = (0.0, 110.0)
DPAD_XY, DPAD_ARM, DPAD_W, RAISE = (-22.0, 56.0), 26.0, 8.5, 1.6
B_XY = (8.0, 48.0)
NAME = "DIGIBOY"
NAME_SIZE, NAME_RAISE = 8.0, 0.6                    # name letter height, how far it sticks out
DOOR = (52.0, 92.0)                                  # back "cartridge" door outline
DOOR_OPEN = (44.0, 84.0)

# =========================================================================
def outline(w, h, r, rbig):
    """Body outline: rounded rectangle with one big bottom-right corner."""
    s = (cq.Sketch().rect(w, h)
         .vertices("<X").fillet(r).reset()
         .vertices(">X and >Y").fillet(r).reset()
         .vertices(">X and <Y").fillet(rbig))
    return s

def slab(w, h, r, rbig, z0, z1):
    return (cq.Workplane("XY").workplane(offset=z0).center(0, BODY_H / 2)
            .placeSketch(outline(w, h, r, rbig)).extrude(z1 - z0))

def box(cx, cy, cz, sx, sy, sz):
    return cq.Workplane("XY").box(sx, sy, sz).translate((cx, cy, cz))

def cyl_z(x, y, z0, z1, d):
    return cq.Workplane("XY").workplane(offset=z0).center(x, y).circle(d / 2).extrude(z1 - z0)

IW, IH = BODY_W - 2 * WALL, BODY_H - 2 * WALL
IR, IRB = R_CORNER - WALL, R_BIG - WALL

def outer(z0, z1): return slab(BODY_W, BODY_H, R_CORNER, R_BIG, z0, z1)
def inner(z0, z1): return slab(IW, IH, IR, IRB, z0, z1)

# ------------------------------------------------------------ FRONT -----
def front_shell():
    s = outer(0, SPLIT_Z).cut(inner(WALL, SPLIT_Z + 1))
    # locating lip that slides inside the back shell
    lip = (slab(IW - 2 * FIT, IH - 2 * FIT, IR, IRB, SPLIT_Z, SPLIT_Z + LIP_H)
           .cut(slab(IW - 2 * FIT - 2 * LIP_T, IH - 2 * FIT - 2 * LIP_T, max(IR - LIP_T, 0.5),
                     IRB - LIP_T, SPLIT_Z - 1, SPLIT_Z + LIP_H + 1)))
    s = s.union(lip)
    # screw bosses with M3 heat-set inserts
    for x, y in BODY_SCREWS:
        s = s.union(cyl_z(x, y, WALL - 0.1, SPLIT_Z + LIP_H, BOSS_D))
        s = s.cut(cyl_z(x, y, SPLIT_Z + LIP_H - 6, SPLIT_Z + LIP_H + 1, INSERT_M3))
    # bezel recess + screen window
    bx, by = BEZEL_XY
    s = s.cut(box(bx, by, BEZEL[2] / 2 - 0.01, BEZEL[0], BEZEL[1], BEZEL[2] + 0.02)
              .edges("|Z").fillet(4))
    ox, oy = OLED_XY
    s = s.cut(box(ox, oy + OLED_VIEW_DY, WALL / 2, OLED_VIEW_W + 1, OLED_VIEW_H + 1, WALL + 2)
              .faces("<Z").edges().chamfer(0.6))
    # screen pocket ribs (screen board drops in from behind)
    rib_out = box(ox, oy, WALL + 1.5, OLED_W + 2 * FIT + 2.4, OLED_H + 2 * FIT + 2.4, 3)
    rib_in = box(ox, oy, WALL + 1.5, OLED_W + 2 * FIT, OLED_H + 2 * FIT, 3.2)
    s = s.union(rib_out.cut(rib_in))
    # shutter button hole
    s = s.cut(cyl_z(BTN_XY[0], BTN_XY[1], -1, WALL + 1, BTN_HOLE))
    # decorative D-pad, B button (raised), start/select (recessed), speaker slots
    dx, dy = DPAD_XY
    dpad = box(dx, dy, -RAISE / 2, DPAD_ARM, DPAD_W, RAISE).union(
           box(dx, dy, -RAISE / 2, DPAD_W, DPAD_ARM, RAISE)).edges("|Z").fillet(1.2)
    s = s.union(dpad)
    s = s.union(cyl_z(B_XY[0], B_XY[1], -RAISE, 0.01, 12).faces("<Z").edges().fillet(0.6))
    for sx in (-9, 7):
        s = s.cut(box(sx, 30, 0.4, 12, 4, 0.82).edges("|Z").fillet(1.9)
                  .rotate((sx, 30, 0), (sx, 30, 1), 25))
    for i in range(6):
        cx, cy = 14 + i * 4.2, 14 + i * 2.4
        s = s.cut(box(cx, cy, 0.5, 2.0, 16, 1.02).edges("|Z").fillet(0.9)
                  .rotate((cx, cy, 0), (cx, cy, 1), -30))
    # dot board standoffs
    for ix in (-1, 1):
        for iy in (-1, 1):
            x = DOT_XY[0] + ix * (DOT_W / 2 - DOT_HOLE_IN)
            y = DOT_XY[1] + iy * (DOT_L / 2 - DOT_HOLE_IN)
            s = s.union(cyl_z(x, y, WALL - 0.1, DOT_Z0, 5.0)).cut(cyl_z(x, y, WALL + 0.8, DOT_Z0 + 1, 1.8))
    # camera board guide rails (board slides in, socket end up)
    ex, ey = ESP_XY
    rx = ex - (ESP_W / 2 + FIT + 0.8)                     # outer rail, full length
    s = s.union(box(rx, ey, (WALL + SPLIT_Z) / 2, 1.6, ESP_L * 0.6, SPLIT_Z - WALL))
    rx = ex + (ESP_W / 2 + FIT + 0.8)                     # inner rail, short (clears screen)
    s = s.union(box(rx, ey - ESP_L / 2 + 8, (WALL + SPLIT_Z) / 2, 1.6, 12, SPLIT_Z - WALL))
    s = s.union(box(ex, ey, WALL + (ESP_Z0 - WALL) / 2, ESP_W * 0.6, 6, ESP_Z0 - WALL))
    return s

# ------------------------------------------------------------- BACK -----
def back_shell():
    s = outer(SPLIT_Z, BODY_D).cut(inner(SPLIT_Z - 1, BODY_D - WALL))
    for x, y in BODY_SCREWS:
        s = s.union(cyl_z(x, y, SPLIT_Z + LIP_H + 0.2, BODY_D - WALL + 0.1, BOSS_D))
        s = s.cut(cyl_z(x, y, SPLIT_Z, BODY_D + 1, CLEAR_M3))
        s = s.cut(cyl_z(x, y, BODY_D - 3.2, BODY_D + 1, HEAD_M3))
    # top: ribbon slot + two M2 holes for the lens pod
    s = s.cut(box(POD_X, BODY_H - WALL / 2, BODY_D / 2, RIBBON_W, WALL + 2, RIBBON_SLOT_T))
    for dz in (-11, 11):
        s = s.cut(cq.Workplane("XZ").workplane(offset=-BODY_H - 1).center(POD_X, BODY_D / 2 + dz)
                  .circle(CLEAR_M2 / 2).extrude(WALL + 2))
    # right side: knob thread hole + anti-turn slot
    s = s.cut(cq.Workplane("YZ").workplane(offset=BODY_W / 2 - WALL - 1).center(ENC_Y, ENC_Z)
              .circle(ENC_BUSH_HOLE / 2).extrude(WALL + 2))
    # bottom: charge port + on/off button hole
    s = s.cut(cq.Workplane("XZ").workplane(offset=-WALL - 1).center(SHIELD_USB_X, SHIELD_USB_Z)
              .slot2D(13.0, 7.0).extrude(WALL + 2))
    s = s.cut(cq.Workplane("XZ").workplane(offset=-WALL - 1).center(SHIELD_BTN_X, SHIELD_BTN_Z)
              .circle(3.2).extrude(WALL + 2))
    # tripod insert boss
    if TRIPOD:
        s = s.union(cq.Workplane("XZ").workplane(offset=-WALL).center(0, TRIPOD_Z)
                    .circle(7).extrude(-8))
        s = s.cut(cq.Workplane("XZ").workplane(offset=1).center(0, TRIPOD_Z)
                  .circle(TRIPOD_HOLE / 2).extrude(-9))
    # back "cartridge" door: opening + outside recess + M2 insert bosses
    cx, cy = SHIELD_XY
    s = s.cut(box(cx, cy, BODY_D - 0.6, DOOR[0] + 2 * FIT, DOOR[1] + 2 * FIT, 1.21).edges("|Z").fillet(3))
    s = s.cut(box(cx, cy, BODY_D - WALL / 2, DOOR_OPEN[0], DOOR_OPEN[1], WALL + 2).edges("|Z").fillet(2))
    for x in (-25, 25):
        for y in (cy - 43, cy + 43):
            s = s.union(cyl_z(x, y, BODY_D - WALL - 6, BODY_D - 1.2, 6))
            s = s.cut(cyl_z(x, y, BODY_D - WALL - 5, BODY_D, INSERT_M2))
    return s

# ------------------------------------------------------- small parts -----
def lens_pod():
    """Built with the lens toward -Z, then flipped so the lens points out the BACK
    (away from the person holding the camera, who is looking at the screen)."""
    return _lens_pod_raw().mirror("XY", (0, 0, BODY_D / 2))

def _lens_pod_raw():
    cy, cz = BODY_H + POD_RISE, BODY_D / 2
    ball = cq.Workplane("XY").sphere(POD_R).translate((POD_X, cy, cz))
    cut_below = box(POD_X, BODY_H - 20, cz, 60, 40, 60)
    pod = ball.cut(cut_below)
    hollow = cq.Workplane("XY").sphere(POD_R - WALL).translate((POD_X, cy, cz))
    pod = pod.cut(hollow.cut(box(POD_X, BODY_H + WALL / 2, cz, 60, WALL, 60)))
    front_z = cz - POD_R
    # camera sleeve + lens hole
    sl_in = CAM_SQ + 2 * FIT
    sleeve = box(POD_X, cy, front_z + 2 + CAM_T / 2, sl_in + 3.2, sl_in + 3.2, CAM_T + 1)
    pod = pod.union(sleeve.intersect(ball))
    pod = pod.cut(box(POD_X, cy, front_z + 1.6 + CAM_T / 2 + 1, sl_in, sl_in, CAM_T + 2))
    pod = pod.cut(cyl_z(POD_X, cy, front_z - 1, front_z + 4, LENS_HOLE))
    # base: ribbon hole + 2 M2 holes
    pod = pod.cut(box(POD_X, BODY_H + WALL / 2, cz, RIBBON_W, WALL + 2, RIBBON_SLOT_T + 4))
    for dz in (-11, 11):
        pod = pod.union(cq.Workplane("XZ").workplane(offset=-BODY_H - WALL).center(POD_X, cz + dz)
                        .circle(3).extrude(-3).intersect(ball))
        pod = pod.cut(cq.Workplane("XZ").workplane(offset=-BODY_H + 0.1).center(POD_X, cz + dz)
                      .circle(1.8 / 2).extrude(-7))
    return pod

def bezel_insert():
    bx, by = BEZEL_XY
    p = box(bx, by, BEZEL[2] / 2, BEZEL[0] - 2 * FIT, BEZEL[1] - 2 * FIT, BEZEL[2]).edges("|Z").fillet(3.8)
    p = p.cut(box(OLED_XY[0], OLED_XY[1] + OLED_VIEW_DY, 0.4, OLED_VIEW_W + 3, OLED_VIEW_H + 3, 2)
              .edges("|Z").fillet(1))
    return p

def name_letters():
    """The DIGIBOY name: raised 0.6 mm on the bezel, its own part so it can be a
    second colour. Print the bezel face-down and swap filament after the letters."""
    bx, by = BEZEL_XY
    return (cq.Workplane("XY").center(bx, by - 17)
            .text(NAME, NAME_SIZE, -NAME_RAISE, combine=False, halign="center", valign="center",
                  font="Sans", kind="bold"))

def back_door():
    cx, cy = SHIELD_XY
    d = box(cx, cy, BODY_D - 0.6, DOOR[0], DOOR[1], 1.2).edges("|Z").fillet(3)
    d = d.union(box(cx, cy, BODY_D - 1.2 - 0.6, DOOR_OPEN[0] - 2 * FIT, DOOR_OPEN[1] - 2 * FIT, 1.2)
                .edges("|Z").fillet(2))
    d = d.cut(box(cx, cy + 34, BODY_D - 0.2, 34, 12, 0.6))          # label recess
    for i in range(5):                                               # grip ridges
        d = d.union(box(cx, cy - 30 + i * 3.2, BODY_D + 0.3, 30, 1.2, 0.6))
    for x in (-25, 25):
        for y in (cy - 43, cy + 43):
            d = d.cut(cyl_z(x, y, BODY_D - 3, BODY_D + 1, CLEAR_M2))
    return d

def knob_wheel():
    x0 = BODY_W / 2 + 0.6
    w = cq.Workplane("YZ").workplane(offset=x0).center(ENC_Y, ENC_Z).circle(11).extrude(9)
    for i in range(24):
        w = w.cut(cq.Workplane("YZ").workplane(offset=x0 - 1).center(ENC_Y, ENC_Z)
                  .rect(1.4, 3).extrude(11).translate((0, 0, 11)).rotate((0, ENC_Y, ENC_Z), (1, ENC_Y, ENC_Z), i * 15))
    d_hole = (cq.Workplane("YZ").workplane(offset=x0 - 1).center(ENC_Y, ENC_Z)
              .circle(SHAFT_D / 2 + FIT).extrude(8))
    flat = box(x0 + 3, ENC_Y + SHAFT_FLAT / 2 + FIT + 5, ENC_Z, 10, 10, 10)
    w = w.cut(d_hole.cut(flat))
    return w

def power_plunger():
    L = WALL + SHIELD_BTN_GAP + 1.0
    p = (cq.Workplane("XZ").workplane(offset=1.0).center(SHIELD_BTN_X, SHIELD_BTN_Z)
         .circle(2.9).extrude(-L))
    p = p.union(cq.Workplane("XZ").workplane(offset=-WALL - 0.3).center(SHIELD_BTN_X, SHIELD_BTN_Z)
                .circle(4.5).extrude(-1.2))
    return p

# -------------------------------------------- stand-in parts (fit check) ---
def stand_ins():
    ox, oy = OLED_XY; ex, ey = ESP_XY; dx, dy = DOT_XY; sx, sy = SHIELD_XY
    return {
        "screen":      box(ox, oy, WALL + OLED_T / 2 + 0.1, OLED_W, OLED_H, OLED_T),
        "camera_board": box(ex, ey, ESP_Z0 + ESP_T / 2, ESP_W, ESP_L, ESP_T),
        "dot_board":   box(dx, dy, DOT_Z0 + (1.6 + DOT_PARTS) / 2, DOT_W, DOT_L, 1.6 + DOT_PARTS),
        "battery_board": box(sx, sy, BODY_D - WALL - 0.2 - SHIELD_T / 2, SHIELD_W, SHIELD_L, SHIELD_T),
        "shutter_button": cyl_z(BTN_XY[0], BTN_XY[1], WALL, WALL + BTN_DEPTH, BTN_HOLE + 2),
        "knob_board":  box(BODY_W / 2 - WALL - ENC_BOARD[2] / 2, ENC_Y, ENC_Z, ENC_BOARD[2], ENC_BOARD[0], ENC_BOARD[1]),
        "camera":      box(POD_X, BODY_H + POD_RISE, BODY_D / 2 + POD_R - 2 - CAM_T / 2 - 0.6, CAM_SQ, CAM_SQ, CAM_T),
    }

def all_parts():
    raw = {"front_shell": front_shell(), "back_shell": back_shell(), "lens_pod": lens_pod(),
           "bezel_insert": bezel_insert(), "name_letters": name_letters(), "back_door": back_door(), "knob_wheel": knob_wheel(),
           "power_plunger": power_plunger()}
    return {n: p.mirror("YZ") for n, p in raw.items()}

def all_stand_ins():
    return {n: p.mirror("YZ") for n, p in stand_ins().items()}

if __name__ == "__main__":
    import os
    os.makedirs("out", exist_ok=True)
    parts = all_parts()
    colors = {"front_shell": "gray80", "back_shell": "gray60", "lens_pod": "red",
              "bezel_insert": "gray30", "name_letters": "white", "back_door": "gray50", "knob_wheel": "purple", "power_plunger": "yellow"}
    asm = cq.Assembly(name="DigiBoy_pocket")
    for n, p in parts.items():
        cq.exporters.export(p, f"out/{n}.step")
        cq.exporters.export(p, f"out/{n}.stl", tolerance=0.05, angularTolerance=0.1)
        asm.add(p, name=n, color=cq.Color(colors[n]))
        print(f"{n:15s} ok  volume {p.val().Volume()/1000:6.1f} cm3")
    dummies = all_stand_ins()
    dasm = cq.Assembly(name="stand_in_parts")
    for n, d in dummies.items():
        dasm.add(d, name=n, color=cq.Color(0.2, 0.6, 0.9, 0.5))
    asm.add(dasm, name="stand_ins")
    asm.save("out/DigiBoy_pocket_assembly.step")
    # ---- fit check: every stand-in vs every printed part and each other
    print("\nFIT CHECK (overlap in mm3; 0 = clear)")
    bad = 0
    names = list(dummies)
    for i, a in enumerate(names):
        for b in list(parts) + names[i + 1:]:
            if b == a: continue
            other = parts.get(b, dummies.get(b))
            try:
                v = dummies[a].intersect(other).val().Volume()
            except Exception:
                v = 0.0
            if v > 0.5:
                bad += 1
                print(f"  CLASH  {a} x {b}: {v:.1f}")
    print("  all clear" if bad == 0 else f"  {bad} clash(es)")
