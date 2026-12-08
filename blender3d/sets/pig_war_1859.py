"""Set for 'A Pig Almost Started a War' (Pig War, San Juan Island 1859): potato patch + farmer + pig, flag signs, soldiers, tents, shore with warships.
Scene field: shot (+ optional pose). Shots: pig_close island_wide claim farmer_close pig_potato shot_pig arrest soldiers ships1 standoff admiral camps share question options."""
import os, sys; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from kit3d import *

world(sky=(0.55, 0.74, 0.95), strength=0.85, sun=3.0)
ground((0.3, 0.5, 0.2), bump=0.2)
rnd = random.Random(11)

# ---- sea (y > 100), sand strip, far shore
cube((3000, 2000, 0.4), (0, 1100, -0.15), bumpy(mat("seam", (0.1, 0.38, 0.6), 0.15), 1.5, 0.12))
cube((3000, 10, 0.2), (0, 95, 0.02), col((0.85, 0.78, 0.55), 0.95))
for gx in (-260, -120, 140, 280): sph(60, (gx, 700, -25), col((0.3, 0.45, 0.25), 0.95), scale=(2.4, 1, 0.5), seg=16)   # far islands on the horizon
trees([(-30, 30, 1.4), (32, 26, 1.5), (-34, 58, 1.4), (36, 62, 1.3), (-48, 12, 1.5), (50, 8, 1.4)], pine=True)
house(-13, 16, rz=R(15))

# ---- potato patch
brown, ridge, leafg = col((0.42, 0.3, 0.2), 0.95), col((0.34, 0.23, 0.15), 0.95), col((0.25, 0.55, 0.2), 0.9)
cube((15, 6.4, 0.1), (0, 6.2, 0.05), brown)
for ry in (4.2, 5.6, 7.0, 8.4):
    cube((14, 0.7, 0.3), (0, ry, 0.2), ridge)
    for px in range(-6, 7, 2): sph(0.5, (px + (ry % 2) * 0.5, ry, 0.55), leafg, scale=(1, 1, 0.8), seg=10)

# ---- cast
cutlar = person("cutlar", col((0.65, 0.45, 0.25), 0.8), PANTS_BROWN, hat="straw", moustache=True)
offic = person("offic", SHIRT_RED, BLACK, hat="top", hat_col=(0.08, 0.08, 0.1))
adm = person("adm", col((0.12, 0.17, 0.33), 0.8), col((0.95, 0.95, 0.97), 0.8), hat="cap", hat_col=(0.95, 0.95, 0.97), moustache=True)
us = [person("us%d" % k, SHIRT_BLUE, PANTS_DARK, hat="cap", hat_col=(0.13, 0.18, 0.4)) for k in range(4)]
br = [person("br%d" % k, SHIRT_RED, PANTS_DARK, hat="helmet", hat_col=(0.93, 0.9, 0.82)) for k in range(4)]
ALL = [cutlar, offic, adm] + us + br

# ---- pig (faces -y). parts under root "pig"
pig = empty("pig", HIDE); pk = col((0.98, 0.68, 0.7), 0.7); pd = col((0.9, 0.5, 0.55), 0.7)
sph(0.8, (0, 0, 0.95), pk, pig, scale=(0.85, 1.25, 0.85), seg=20)            # body
sph(0.55, (0, -1.15, 1.05), pk, pig, seg=18)                                 # head
cyl(0.24, 0.25, (0, -1.62, 0.98), pd, pig, rot=(R(90), 0, 0), v=14)           # snout
for dx in (-0.08, 0.08): sph(0.04, (dx, -1.76, 0.98), INK, pig, seg=8)
for dx in (-0.2, 0.2): sph(0.06, (dx, -1.52, 1.3), INK, pig, seg=8)           # eyes
for dx in (-0.36, 0.36): cone(0.2, 0.0, 0.4, (dx, -1.05, 1.62), pd, pig, rot=(R(-20), 0, 0), v=8)   # ears
for sx in (-0.4, 0.4):
    for sy in (-0.55, 0.6): cyl(0.13, 0.55, (sx, sy, 0.3), pd, pig, v=10)
torus(0.14, 0.04, (0, 1.05, 1.2), pd, pig, rot=(0, R(90), 0))                # curly tail

# ---- signs, tents, ships, "?"
sg_us = sign("sg_us", "USA", HIDE, w=2.4, h=1.0); sg_br = sign("sg_br", "BRITAIN", HIDE, w=2.8, h=1.0)
def tent(name, c):
    r = empty(name, HIDE); cone(2.6, 0.0, 3.4, (0, 0, 1.7), col(c, 0.9), r, v=16); cube((1.0, 0.06, 1.7), (0, -2.55, 0.85), col((0.15, 0.12, 0.1), 0.9), r)
    return r
tent_us, tent_br = tent("tent_us", (0.4, 0.5, 0.75)), tent("tent_br", (0.8, 0.3, 0.28))
def ship(name):
    r = empty(name, HIDE); wood, sail = col((0.4, 0.26, 0.15), 0.8), col((0.96, 0.95, 0.9), 0.9)
    cube((8.4, 2.4, 1.3), (0, 0, 0.7), wood, r); cube((8.6, 2.5, 0.15), (0, 0, 1.38), col((0.2, 0.12, 0.08), 0.8), r)
    cube((1.6, 2.0, 1.2), (3.6, 0, 1.4), wood, r, rot=(0, 0, 0)); cyl(0.12, 1.8, (4.9, 0, 1.7), wood, r, rot=(0, R(70), 0), v=8)
    for mx, mh in ((-1.8, 7.5), (1.6, 8.5)):
        cyl(0.14, mh, (mx, 0, mh / 2 + 1), wood, r, v=8)
        for k in range(2): cube((3.2 - k * 0.8, 0.1, 2.9), (mx, -0.1, 2.9 + k * 3.0), sail, r)
    return r
ships = [ship("ship%d" % k) for k in range(5)]
qm = text("?", (0.0, 9, 1.4), 4.6, col((1.0, 0.85, 0.15), 0.4, emit=1.2)); qm.visible_shadow = False; show(qm, 1, False)

SHOTS = {
 "pig_close":   ((3.8, -2.2, 2.2), (2.1, 4.5, 0.9), (3.5, -1.5, 2.2), (2.1, 4.5, 0.9)),
 "island_wide": ((-1, -15, 5.2), (1, 6, 0.6), (1, -13, 4.8), (1, 6, 0.6)),
 "claim":       ((0, -14.8, 3.6), (0, 0, 0.6), (0, -13.8, 3.6), (0, 0, 0.6)),
 "farmer_close": ((0.0, -5.6, 3.0), (0, 0, 1.9), (0.3, -4.8, 3.0), (0, 0, 1.9)),
 "pig_potato":  ((0.4, -9.2, 3.4), (0, 2, 1.1), (0.4, -8.2, 3.4), (0, 2, 1.1)),
 "shot_pig":    ((-0.3, -5.2, 3.0), (0, 0, 1.9), (0.2, -4.6, 3.0), (0, 0, 1.9)),
 "arrest":      ((0, -9.2, 3.3), (0, 0, 1.0), (0, -8.4, 3.3), (0, 0, 1.0)),
 "soldiers":    ((0, -11.5, 3.4), (0, 0, 0.5), (0, -10.5, 3.4), (0, 0, 0.5)),
 "ships1":      ((0, 80, 4.5), (0, 135, -8), (0, 84, 4.5), (0, 135, -8)),
 "standoff":    ((0, 70, 5.0), (0, 135, -10), (0, 73, 5.0), (0, 135, -10)),
 "admiral":     ((0, 82.5, 2.7), (0, 90, 0.1), (0, 83.5, 2.7), (0, 90, 0.1)),
 "camps":       ((0, -14, 4.6), (0, 0, 1.2), (0, -13, 4.6), (0, 0, 1.2)),
 "share":       ((0, -8.2, 3.2), (0, 0, 1.2), (0, -7.4, 3.2), (0, 0, 1.2)),
 "question":    ((0, -16, 3.7), (0, 10, 4.6), (0, -14.5, 3.7), (0, 10, 4.6)),
 "options":     ((0, -16, 3.7), (0, 10, 4.6), (0, -14.5, 3.7), (0, 10, 4.6)),
}
def park(o, loc=HIDE, rz=0.0): place(o, S.f0, loc, rz); place(o, S.f1, loc, rz)

for i, s in each_scene():
    sh = s["shot"]; pose = s.get("pose", "stand"); shot(sh, SHOTS)
    P = {}   # person -> (xy, facing, pose, walk_to, z)
    pg = None; sg = (None, None); tn = (None, None); sp = None
    if sh == "pig_close":   pg = ((1.9, 4.6), (2.3, 4.5), R(-35))
    if sh == "island_wide":
        pg = ((-1.0, 5.2), (1.5, 4.9), R(30)); P[cutlar["name"]] = ((4.5, 1.0), "-x-y", "wave", None)
    if sh == "claim":
        sg = ((-3.6, 2.5), (3.7, 2.5)); P[us[0]["name"]] = ((-1.3, -1.0), "+x-y", "point", None); P[br[0]["name"]] = ((1.3, -1.0), "-x-y", "point", None)
    if sh == "farmer_close": P[cutlar["name"]] = ((0, 0), "-y", pose, None)
    if sh == "pig_potato":
        P[cutlar["name"]] = ((-2.3, 0), "+x-y", "shock", None); pg = ((1.8, 4.2), (2.3, 4.3), R(-25))
    if sh == "shot_pig": P[cutlar["name"]] = ((0, 0), "-y", "angry", None)
    if sh == "arrest": P[cutlar["name"]] = ((-1.8, 0), "+x-y", "scared", None); P[offic["name"]] = ((1.8, 0), "-x-y", "angry", None)
    if sh == "soldiers":
        for k in range(3): P[us[k]["name"]] = ((-2.8 + k * 2.8, 2.2), "-y", "brave", (-2.8 + k * 2.8, -1.8))
    if sh == "ships1": sp = [(-13.0, 134), (0, 140), (13.0, 134)]
    if sh == "standoff":
        sp = [(-19, 138), (-9.5, 132), (0, 140), (9.5, 132), (19, 138)]
        for k in range(3): P[us[k]["name"]] = ((-2.8 + k * 2.8, 82.0), "+y", "brave", None)
    if sh == "admiral": P[adm["name"]] = ((0, 88.5), "-y", "no", None)
    if sh == "camps":
        tn = ((-3.9, 4.5), (3.9, 4.5)); P[us[0]["name"]] = ((-4.0, -0.5), "-y", "wave", None); P[us[1]["name"]] = ((-1.4, -0.5), "-y", "stand", None)
        P[br[0]["name"]] = ((1.4, -0.5), "-y", "stand", None); P[br[1]["name"]] = ((4.0, -0.5), "-y", "wave", None)
    if sh == "share":
        tn = (None, None); P[us[0]["name"]] = ((-1.4, 0), "+x-y", "wave", None); P[br[0]["name"]] = ((1.4, 0), "-x-y", "wave", None)
    if sh == "question": P[cutlar["name"]] = ((-3.4, 1.0), "-y", "think", None); P[br[0]["name"]] = ((3.4, 1.0), "-y", "think", None)
    if sh == "options": P[us[0]["name"]] = ((-3.4, 1.0), "-y", "think", None); P[br[0]["name"]] = ((3.4, 1.0), "-y", "think", None)
    for p in ALL:
        if p["name"] in P:
            xy, f, ps, w = P[p["name"]]; put_person(p, xy, f, ps, walk_to=w)
        else: hide(p)
    # pig
    if pg:
        a, b, rz = pg; n = max(2, S.n // 5)
        for k in range(n + 1):
            t = k / n; f = S.f0 + int(t * (S.n - 1)); place(pig, f, (a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t, 0.12 * (k % 2)), rz)
    else: park(pig)
    # signs / tents / ships
    park(sg_us, sg[0] and (*sg[0], 0) or HIDE); park(sg_br, sg[1] and (*sg[1], 0) or HIDE)
    park(tent_us, tn[0] and (*tn[0], 0) or HIDE); park(tent_br, tn[1] and (*tn[1], 0) or HIDE)
    for k, sh_ in enumerate(ships):
        if sp and k < len(sp): move(sh_, S.f0, S.f1, (sp[k][0] - 1.2, sp[k][1], 0.05), (sp[k][0] + 1.2, sp[k][1], 0.05), 0.0)
        else: park(sh_)
    show(qm, S.f0, sh in ("question", "options"))
finish(linear=("pig", "ship", "cutlar", "us", "br", "offic", "adm"))
