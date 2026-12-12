"""Set for 'Friendly Floatees' (1992 bath-toy spill): open sea, cargo ship with containers, storm, toy ducks/beavers/turtles/frogs, a bathtub.
Scene field: shot (hook four tub ocean ship box storm fall open spill far wonder question options), mode (calm|storm...)."""
import os, sys; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from kit3d import *

bg, sun = world(sky=(0.5, 0.72, 0.95), strength=0.9, sun=3.0, sun_rot=(50, 0, -25))
sea((0.08, 0.33, 0.52))
rnd = random.Random(21)
HY = 100.0          # hero area (open sea, nothing else near)
TUB = (0.0, 300.0)  # bathroom set

CALM = ((0.5, 0.72, 0.95), 0.9, 3.0); STORM = ((0.3, 0.34, 0.4), 0.5, 1.0)
def atmo(mode):
    c, st, en = STORM if mode == "storm" else CALM
    bg.inputs["Color"].default_value = (*c, 1); bg.inputs["Strength"].default_value = st; sun.data.energy = en
    for f in (S.f0, S.f1):
        bg.inputs["Color"].keyframe_insert("default_value", frame=f); bg.inputs["Strength"].keyframe_insert("default_value", frame=f)
        sun.data.keyframe_insert("energy", frame=f)

# ---------------------------------------------------------------- toys
YEL, ORA = col((0.98, 0.82, 0.1), 0.35), col((0.98, 0.45, 0.05), 0.4)
RED, BLU, GRN = col((0.82, 0.14, 0.12), 0.4), col((0.2, 0.45, 0.88), 0.4), col((0.25, 0.7, 0.2), 0.4)
WHT = col((0.96, 0.96, 0.96), 0.5)

def toy(kind, name):
    r = empty(name, HIDE)
    def eyes(y, z, dx=0.16, rr=0.06):
        for s_ in (-1, 1): sph(rr, (s_ * dx, y, z), INK, r, seg=10)
    if kind == "duck":
        sph(0.5, (0, 0, 0.38), YEL, r, scale=(1, 1.25, 0.85), seg=16); sph(0.33, (0, -0.38, 0.95), YEL, r, seg=16)
        cone(0.17, 0.0, 0.34, (0, -0.78, 0.9), ORA, r, rot=(R(90), 0, 0), v=12); eyes(-0.63, 1.04)
        sph(0.2, (0, 0.6, 0.62), YEL, r, scale=(0.8, 1, 1), seg=10)
        for s_ in (-1, 1): sph(0.28, (s_ * 0.45, 0.05, 0.42), col((0.92, 0.74, 0.08), 0.4), r, scale=(0.3, 0.9, 0.6), seg=10)
    elif kind == "beaver":
        sph(0.55, (0, 0, 0.42), RED, r, scale=(1, 1.1, 0.85), seg=16); sph(0.38, (0, -0.5, 0.82), RED, r, seg=16)
        for s_ in (-1, 1): sph(0.12, (s_ * 0.27, -0.4, 1.17), RED, r, seg=8)
        sph(0.08, (0, -0.86, 0.8), INK, r, seg=8); cube((0.14, 0.03, 0.14), (0, -0.85, 0.66), WHT, r); eyes(-0.78, 0.95, 0.17, 0.055)
        cube((0.55, 0.75, 0.09), (0, 0.8, 0.3), col((0.5, 0.1, 0.08), 0.5), r)
    elif kind == "turtle":
        sph(0.62, (0, 0, 0.3), BLU, r, scale=(1, 1.1, 0.6), seg=16); sph(0.22, (0, -0.78, 0.42), col((0.35, 0.6, 0.92), 0.4), r, seg=12)
        eyes(-0.95, 0.5, 0.1, 0.045)
        for sx_ in (-1, 1):
            for sy_ in (-1, 1): sph(0.17, (sx_ * 0.62, sy_ * 0.45, 0.14), col((0.35, 0.6, 0.92), 0.4), r, scale=(1, 1.3, 0.5), seg=8)
    else:
        sph(0.5, (0, 0, 0.35), GRN, r, scale=(1, 1, 0.8), seg=16)
        for s_ in (-1, 1):
            sph(0.17, (s_ * 0.24, -0.25, 0.78), WHT, r, seg=10); sph(0.08, (s_ * 0.24, -0.4, 0.8), INK, r, seg=8)
            sph(0.14, (s_ * 0.42, -0.35, 0.1), GRN, r, scale=(1, 1.2, 0.5), seg=8)
        cube((0.45, 0.03, 0.04), (0, -0.49, 0.3), INK, r)
    return r

KINDS = ["duck", "beaver", "turtle", "frog", "duck"]
H_DUCK, H_BEAV, H_TURT, H_FROG = (toy(k, "toy_h_" + k) for k in ("duck", "beaver", "turtle", "frog"))
NSW = 48
SW = [toy(KINDS[k % 5], "toy_s%d" % k) for k in range(NSW)]
ALLTOYS = [H_DUCK, H_BEAV, H_TURT, H_FROG] + SW

def hero(t, xyz, rz=0.0, sc=1.0, amp=0.1, phase=0.0):
    t.scale = (sc,) * 3; key(t, S.f0, "scale"); key(t, S.f1, "scale")
    n = max(3, S.n // 8)
    for j in range(n + 1):
        f = S.f0 + int(j * (S.n - 1) / n); a = math.sin(j * 1.3 + phase)
        place(t, f, (xyz[0], xyz[1], xyz[2] + amp * a), rz + 0.12 * a)

def pose(o, f, loc, rot=(0, 0, 0)):
    o.location = loc; o.rotation_euler = rot; key(o, f, "location", "rotation_euler")

# ---------------------------------------------------------------- bathroom (scene 2)
tile = col((0.85, 0.92, 0.95), 0.4)
cube((16, 12, 0.2), (TUB[0], TUB[1], 0.0), tile); cube((16, 0.4, 9), (TUB[0], TUB[1] + 6, 4.5), col((0.7, 0.85, 0.9), 0.6))
tub = empty("tub", (TUB[0], TUB[1], 0.1))
cube((3.8, 2.3, 1.3), (0, 0, 0.75), WHT, tub); cube((3.4, 1.9, 0.1), (0, 0, 1.42), col((0.45, 0.75, 0.92), 0.1), tub)
for sx_ in (-1.4, 1.4):
    for sy_ in (-0.8, 0.8): sph(0.2, (sx_, sy_, 0.1), col((0.8, 0.7, 0.3), 0.3), tub, seg=10)
for bx, by, br in ((-1.1, 0.4, 0.17), (-0.7, 0.6, 0.12), (1.1, -0.3, 0.15), (1.3, 0.3, 0.1)): sph(br, (bx, by, 1.5), col((0.97, 0.99, 1), 0.2), tub, seg=10)

# ---------------------------------------------------------------- ship + containers
SX0 = starts[3]; SXE = starts[7] + durs[7]
def SHIPX(T): return -8.0 + (min(max(T, SX0), SXE) - SX0) * 1.0
LW, LH, LL = 2.4, 2.6, 5.2          # container width / height / length
ship = empty("ship", HIDE)
cube((30, 7.6, 3), (0, 0, 0.5), col((0.12, 0.2, 0.4), 0.6), ship); cube((5.37, 5.37, 3), (15, 0, 0.5), col((0.12, 0.2, 0.4), 0.6), ship, rot=(0, 0, R(45)))
cube((30.4, 7.9, 0.2), (0, 0, 0.05), WHT, ship); cube((5.6, 5.6, 0.2), (15, 0, 0.05), WHT, ship, rot=(0, 0, R(45)))
cube((30, 7.2, 0.12), (0, 0, 2.02), col((0.5, 0.5, 0.53), 0.7), ship); cube((5.1, 5.1, 0.12), (15, 0, 2.02), col((0.5, 0.5, 0.53), 0.7), ship, rot=(0, 0, R(45)))
cube((6, 6.4, 6), (-11, 0, 5.0), WHT, ship); cube((4.2, 6.6, 1.6), (-11, 0, 8.8), WHT, ship); cube((3.6, 0.1, 0.7), (-11, -3.35, 8.8), col((0.12, 0.2, 0.3), 0.2), ship)
cyl(1.0, 3, (-12.5, 0, 10.5), col((0.7, 0.15, 0.1), 0.6), ship); cyl(1.05, 0.5, (-12.5, 0, 11.9), BLACK, ship)
CRATE_COLS = [(0.2, 0.45, 0.8), (0.9, 0.55, 0.12), (0.25, 0.6, 0.35), (0.55, 0.55, 0.58), (0.9, 0.78, 0.2), (0.6, 0.3, 0.55)]
def crate(name, rgb, loc, parent=None, label=None):
    r = empty(name, loc, parent); cube((LL, LW, LH), (0, 0, 0), col(rgb, 0.6), r)
    rib = col(tuple(c * 0.75 for c in rgb), 0.7)
    for k in range(-4, 5): cube((0.1, 0.1, LH - 0.3), (k * 0.55, -LW / 2 - 0.03, 0), rib, r)
    return r
COLX = [-5.0, 0.5, 6.0, 11.5]; ROWY = [-2.5, 0.0, 2.5]; Z1 = 3.45
n_ = 0
for ci, cx in enumerate(COLX):
    for ri, ry in enumerate(ROWY):
        if ry == -2.5 and cx in (0.5, 6.0): continue
        crate("c%d" % n_, CRATE_COLS[(ci * 2 + ri) % 6], (cx, ry, Z1), ship); n_ += 1
for cx in (-5.0, 11.5): crate("c%d" % n_, CRATE_COLS[(n_) % 6], (cx, 0.0, Z1 + LH), ship); n_ += 1

BOXA = crate("boxa", (0.9, 0.55, 0.12), HIDE)
# the toy container: openable at its -x end (door), red, label TOYS
TC = empty("tc", HIDE); DR = (0.82, 0.14, 0.12); redm = col(DR, 0.5)
cube((LL, LW, 0.15), (0, 0, -LH / 2 + 0.075), redm, TC); cube((LL, LW, 0.15), (0, 0, LH / 2 - 0.075), redm, TC)
cube((LL, 0.12, LH), (0, -LW / 2 + 0.06, 0), redm, TC); cube((LL, 0.12, LH), (0, LW / 2 - 0.06, 0), redm, TC); cube((0.12, LW, LH), (LL / 2 - 0.06, 0, 0), redm, TC)
for k in range(-4, 5): cube((0.1, 0.1, LH - 0.3), (k * 0.55, -LW / 2 - 0.03, 0), col((0.6, 0.1, 0.08), 0.7), TC)
text("TOYS", (0, -LW / 2 - 0.1, -0.45), 1.3, WHT, TC)
TCD = empty("tcdoor", (-LL / 2, LW / 2, 0), TC); cube((0.12, LW, LH), (0, -LW / 2, 0), col((0.75, 0.12, 0.1), 0.5), TCD)
def door(a0, a1, f_mid=None):
    for f, a in ((S.f0, a0), (S.f1, a1)) + (((f_mid[0], f_mid[1]),) if f_mid else ()):
        TCD.rotation_euler = (0, 0, R(a)); key(TCD, f, "rotation_euler")

# swells (white-blue humps behind the ship) and rain
swm = col((0.45, 0.7, 0.82), 0.3)
for k in range(16): sph(1.0, (rnd.uniform(-50, 70), rnd.uniform(10, 45), 0.0), swm, scale=(rnd.uniform(5, 9), rnd.uniform(2, 3), rnd.uniform(0.7, 1.2)), seg=12)
RAIN = []
rm = col((0.85, 0.9, 0.95), 0.5, emit=0.3)
for k in range(45):
    o = cyl(0.025, 2.4, HIDE, rm, rot=(R(8), 0, 0), v=6); o.name = "rain%d" % k; o.visible_shadow = False; RAIN.append((o, rnd.uniform(-35, 45), rnd.uniform(-22, -3), rnd.uniform(8, 20)))
glow = col((0.95, 0.45, 0.05), 0.4, emit=0.8)
qm = text("?", (0, HY, 3), 2.0, glow); qm.visible_shadow = False; show(qm, 1, False)

# container floating positions
T7E = starts[7] + durs[7]
PX, PY = SHIPX(T7E) + 6.0, -8.0
# inside slots (local lx along the container, ly across), first 8 are the visible front rows
SLOTS = [(lx, ly) for lx in (-1.9, -0.6, 0.7, 2.0) for ly in (-0.6, 0.6)]
for k in range(NSW - 8): SLOTS.append((rnd.uniform(-2.0, 2.0), rnd.uniform(-0.7, 0.7)))
def inside(k): lx, ly = SLOTS[k]; return (PX - ly, PY + lx, -0.1)
# final scatter positions (dart throwing)
PTS = []
while len(PTS) < NSW:
    p = (PX + rnd.uniform(-7, 7), PY + rnd.uniform(-13.5, -5.0))
    if all((p[0] - q[0]) ** 2 + (p[1] - q[1]) ** 2 > 1.45 ** 2 for q in PTS): PTS.append(p)
PTS.sort(key=lambda p: -p[1])
CY10 = PY - 6.0
PTS10 = [(PX + (p[0] - PX) * 1.7, CY10 + (p[1] - CY10) * 1.7) for p in PTS]

SHOTS = {
 "hook":     ((0.5, HY - 3.7, 1.5), (0, HY, 0.55), (0.1, HY - 3.1, 1.4), (0, HY, 0.6)),
 "four":     ((0, HY - 6.5, 3.6), (0, HY + 2.0, 0.2), (0, HY - 5.9, 3.4), (0, HY + 2.0, 0.3)),
 "tub":      ((0.0, TUB[1] - 5.8, 3.6), (0, TUB[1], 0.9), (0, TUB[1] - 5.0, 3.3), (0, TUB[1], 0.95)),
 "wonder":   ((-2.4, HY - 4.6, 1.8), (0, HY, 0.4), (2.2, HY - 4.2, 1.8), (0, HY, 0.5)),
 "question": ((0, HY - 8.0, 3.0), (0, HY + 0.5, 0.3), (0, HY - 7.4, 2.8), (0, HY + 0.5, 0.4)),
 "options":  ((0, HY - 11.0, 3.2), (0, HY, 2.4), (0, HY - 10.2, 3.0), (0, HY, 2.4)),
}

for i, s in each_scene():
    sh = s["shot"]; T0 = starts[i]; T1 = T0 + durs[i]
    atmo("storm" if i in (6, 7, 8) else "calm")
    sx0, sx1 = SHIPX(T0), SHIPX(T1)
    ship_vis = i in (3, 4, 5, 6, 7)
    # ---- camera
    if sh == "ocean":   SHOTS["ocean"] = ((sx0 + 2, -64, 10), (sx0, 0, 3.2), (sx1 + 6, -60, 9), (sx1, 0, 3.2))
    if sh == "ship":    SHOTS["ship"] = ((sx0 - 12, -37, 7.5), (sx0 + 5, 0, 4.0), (sx1 - 7, -34, 7), (sx1 + 6, 0, 4.0))
    if sh == "box":     SHOTS["box"] = ((sx0 + 5.5, -10.5, 4.8), (sx0 + 6, -2.5, 2.9), (sx1 + 6.5, -9.4, 4.6), (sx1 + 6, -2.5, 2.9))
    if sh == "storm":   SHOTS["storm"] = ((sx0 - 5, -31, 5.5), (sx0 + 3, 0, 5.0), (sx1, -27, 6.0), (sx1 + 3, 0, 5.0))
    if sh == "fall":    SHOTS["fall"] = ((sx0 + 2, -27, 6.0), (sx0 + 4, -3, 2.5), (sx1 + 3, -23, 5.0), (sx1 + 5, -5, 1.2))
    if sh == "open":    SHOTS["open"] = ((PX + 0.4, PY - 11, 2.0), (PX, PY, 0.1), (PX + 0.1, PY - 8.4, 1.8), (PX, PY, 0.0))
    if sh == "spill":   SHOTS["spill"] = ((PX - 1, PY - 20, 6.5), (PX, PY - 5, 0), (PX + 1, PY - 18, 6.0), (PX, PY - 6, 0))
    if sh == "far":     SHOTS["far"] = ((PX, PY - 36, 15), (PX, PY - 10, 0), (PX, PY - 42, 17.5), (PX, PY - 10, 0))
    shot(sh, SHOTS)
    # ---- ship, loose containers
    if ship_vis:
        place(ship, S.f0, (sx0, 0, 0)); place(ship, S.f1, (sx1, 0, 0))
        if i < 7:
            for o, dx in ((BOXA, 0.5), (TC, 6.0)):
                pose(o, S.f0, (sx0 + dx, -2.5, Z1)); pose(o, S.f1, (sx1 + dx, -2.5, Z1))
            door(0, 0)
        else:   # containers slide off and fall into the sea
            def fall(o, dx, ks, end_tilt):
                for u, y, z, tl in ks:
                    f = S.f0 + int(u * (S.n - 1)); sxx = SHIPX(T0 + u * durs[i]); pose(o, f, (sxx + dx, y, z), (R(tl), 0, 0))
            fall(BOXA, 0.5, ((0, -2.5, Z1, 0), (0.3, -5.6, Z1, 0), (0.75, -8.5, 0.5, -14), (1.0, -8.5, 0.55, -10)), 0)
            fall(TC, 6.0, ((0, -2.5, Z1, 0), (0.35, -2.5, Z1, 0), (0.62, -5.6, Z1, 0), (1.0, -8.0, 0.5, -12)), 0)
            door(0, 0)
    else:
        hide(ship, BOXA)
        if i in (8, 9, 10):
            b = 0.12 * math.sin(i)
            for f, z in ((S.f0, 0.5), (S.at(0.5), 0.62 + b), (S.f1, 0.5)): pose(TC, f, (PX, PY, z), (0, 0, R(90)))
            if i == 8: door(0, -100, (S.at(0.45), -100)); TCD.rotation_euler = (0, 0, 0); key(TCD, S.at(0.12), "rotation_euler")
            else: door(-100, -100)
        else:
            hide(TC); door(0, 0)
    # ---- rain
    for o, rx, ry, rz in RAIN:
        if i in (6, 7): move(o, S.f0, S.f1, (rx, ry, rz), (rx, ry, rz - 17))
        else: hide(o)
    # ---- toys
    plan = {}
    if i == 0:
        plan = {H_DUCK: ((0, HY, -0.1), 0.0, 1.5), SW[1]: ((-3.4, HY + 3.4, -0.1), 0.3, 1.2), SW[2]: ((3.6, HY + 4.2, -0.1), -0.3, 1.2)}
    if i == 1:
        plan = {H_DUCK: ((-1.5, HY, -0.1), 0.0, 1.3), H_BEAV: ((1.5, HY, -0.1), 0.0, 1.3), H_TURT: ((-1.5, HY + 3.4, -0.1), 0.0, 1.3), H_FROG: ((1.5, HY + 3.4, -0.1), 0.0, 1.3)}
    if i == 2:
        plan = {H_DUCK: ((TUB[0], TUB[1], 1.35), 0.0, 1.2)}
    if i == 11:
        plan = {H_DUCK: ((0, HY, -0.1), 0.0, 1.5)}
    if i == 12:
        plan = {H_DUCK: ((0, HY - 0.5, -0.1), 0.0, 1.3), H_BEAV: ((-2.5, HY + 1.8, -0.1), 0.3, 1.3), H_TURT: ((2.5, HY + 1.8, -0.1), -0.3, 1.3), H_FROG: ((0, HY + 3.8, -0.1), 0.0, 1.3)}
    if i == 13:
        plan = {H_DUCK: ((-3.3, HY, -0.1), 0.0, 1.0), H_BEAV: ((-1.1, HY, -0.1), 0.0, 1.0), H_TURT: ((1.1, HY, -0.1), 0.0, 1.0), H_FROG: ((3.3, HY, -0.1), 0.0, 1.0)}
    for k, t in enumerate(ALLTOYS):
        if t in plan: xyz, rz, sc_ = plan[t]; hero(t, xyz, rz, sc_, 0.0 if i == 2 else 0.1, k)
        elif i in (8, 9, 10) and t in SW:
            k2 = SW.index(t); t.scale = (0.85,) * 3; key(t, S.f0, "scale"); key(t, S.f1, "scale")
            if i == 8:
                if k2 < 8: place(t, S.f0, inside(k2), 0.1 * k2); place(t, S.f1, inside(k2), 0.1 * k2)
                else: hide(t)
            elif i == 9:
                d = 0.03 + 0.5 * (k2 / (NSW - 1)); lx, ly = SLOTS[k2]; mouth = (PX - ly, PY - 3.6, -0.1); fx, fy = PTS[k2]
                rzk = 0.1 * (k2 % 8)
                for u, p in ((0, inside(k2)), (d, inside(k2)), (d + 0.2, mouth), (1.0, (fx, fy, -0.1))): place(t, S.f0 + int(u * (S.n - 1)), p, rzk)
            else:
                fx, fy = PTS[k2]; gx, gy = PTS10[k2]; place(t, S.f0, (fx, fy, -0.1), 0.1 * (k2 % 8)); place(t, S.f1, (gx, gy, -0.1), 0.1 * (k2 % 8) + 0.3)
        else: hide(t)
    # ---- "?" mark
    if i in (11, 12):
        loc = (0, HY + 0.6, 3.2) if i == 11 else (0, HY + 1.5, 2.3)
        qm.location = loc; key(qm, S.f0, "location"); key(qm, S.f1, "location"); show(qm, S.f0, True)
    else: show(qm, S.f0, False)
finish(linear=("ship", "tc", "boxa", "toy", "rain"))
