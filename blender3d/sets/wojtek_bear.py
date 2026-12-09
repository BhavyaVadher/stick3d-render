"""Set for 'Wojtek the soldier bear' (Polish army unit in WWII): bear built from spheres, soldiers, tents, badge, truck, Iran mountains, Italy hills.
Scene fields: shot, loc (iran | camp | italy). Shots: hook iran name unit care march carry corporal huge badge end disband question options."""
import os, sys; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from kit3d import *

world(sky=(0.6, 0.78, 0.95), strength=0.85, sun=3.0)
sand = ground((0.74, 0.62, 0.42), bump=0.2)
grass = ground((0.46, 0.58, 0.3), bump=0.2, z=0.02)
OLIVE = col((0.35, 0.4, 0.25), 0.8)
rnd = random.Random(5)

# ---- Iran mountains (group)
mtn = empty("mtn", (0, 0, 0))
for gx, gr, gh in ((-150, 60, 55), (-40, 75, 70), (70, 65, 60), (170, 70, 62), (-230, 55, 45)):
    cone(gr, 6, gh, (gx, 190 + rnd.uniform(-15, 15), gh / 2 - 1), col((0.6, 0.47, 0.36), 0.95), mtn, v=14)
# ---- Italy hills + pines (group)
itl = empty("itl", (0, 0, 0))
for k in range(8):
    a = k / 8 * math.pi + 0.2; r = rnd.uniform(60, 80); d = 200 + rnd.uniform(-20, 20)
    sph(r, (math.cos(a) * d * -1 + 0, abs(math.sin(a)) * d + 40, -r * 0.55), col((0.38, 0.52, 0.3), 0.95), itl, scale=(1.6, 1, 0.6), seg=20)
def pine(x, y, s):
    cyl(0.25 * s, 5 * s, (x, y, 2.5 * s), col((0.45, 0.32, 0.22), 0.8), itl, v=10)
    for k in range(3): cone(2.2 * s * (1 - k * 0.25), 0, 3 * s, (x, y, (3.5 + k * 1.6) * s), col((0.2, 0.4, 0.25), 0.9), itl, v=12)
for px, py, ps in ((-30, 40, 1.5), (34, 44, 1.4), (-52, 70, 1.6), (55, 66, 1.5), (-16, 80, 1.5), (18, 90, 1.6)): pine(px, py, ps)

# ---- camp (group): tents, flag, crates
camp = empty("camp", (0, 0, 0))
def tent(x, y):
    cone(2.8, 0.0, 3.6, (x, y, 1.8), col((0.78, 0.72, 0.52), 0.9), camp, v=16); cube((1.0, 0.06, 1.8), (x, y - 2.7, 0.9), col((0.15, 0.12, 0.1), 0.9), camp)
for tx, ty in ((-11, 12), (11, 13), (-4, 22), (6, 24)): tent(tx, ty)
flag = empty("flag", (0, 0, 0))
cyl(0.07, 5.5, (0, 18, 2.75), col((0.4, 0.3, 0.2), 0.8), flag, v=8)
cube((1.8, 0.05, 0.6), (0.9, 18, 5.0), col((0.96, 0.96, 0.96), 0.7), flag); cube((1.8, 0.05, 0.6), (0.9, 18, 4.4), col((0.8, 0.12, 0.2), 0.7), flag)
wood = col((0.55, 0.38, 0.2), 0.8)
for cx_, cy_, cz_ in ((-8.5, 6, 0.5), (-7.2, 6, 0.5), (-7.85, 6, 1.5)): cube((1.2, 1.2, 1.0), (cx_, cy_, cz_), wood, camp)
truck = car("truck", (0.3, 0.38, 0.25))

# ---- cast
sa = person("sa", OLIVE, PANTS_KHAKI, hat="helmet", hat_col=(0.35, 0.4, 0.25))
sb = person("sb", OLIVE, PANTS_BROWN, hat="cap", hat_col=(0.3, 0.35, 0.22), moustache=True)
PEOPLE = [sa, sb]

# ---- bear (faces -y). parts under root
brown, tan = col((0.4, 0.26, 0.14), 0.9), col((0.72, 0.56, 0.38), 0.9)
bear = empty("bear", HIDE)
sph(0.95, (0, 0, 1.25), brown, bear, scale=(0.85, 1.3, 0.9))
sph(0.7, (0, -0.6, 1.6), brown, bear, scale=(1, 1, 0.9))
sph(0.55, (0, -1.55, 1.65), brown, bear)
sph(0.28, (0, -2.0, 1.5), tan, bear, scale=(1, 1.2, 0.8)); sph(0.09, (0, -2.3, 1.58), INK, bear, seg=10)
for dx in (-0.22, 0.22): sph(0.07, (dx, -2.03, 1.82), INK, bear, seg=10)
for dx in (-0.42, 0.42): sph(0.17, (dx, -1.4, 2.12), brown, bear, seg=12)
for sx in (-0.55, 0.55):
    for sy in (-0.75, 0.85):
        cyl(0.3, 1.1, (sx, sy, 0.55), brown, bear, v=14); sph(0.33, (sx, sy - 0.1, 0.14), brown, bear, scale=(1, 1.3, 0.5), seg=12)
sph(0.2, (0, 1.25, 1.3), brown, bear, seg=10)
helm = empty("bhelm", (0, 0, 0), bear)
sph(0.56, (0, -1.55, 2.12), OLIVE, helm, scale=(1, 1, 0.55)); cyl(0.62, 0.04, (0, -1.55, 2.0), OLIVE, helm, v=32)
crate = empty("bcrate", (0, 0, 0), bear)
cube((1.1, 1.2, 0.5), (0, 0.45, 2.3), wood, crate); cube((0.8, 0.8, 0.45), (0, 0.45, 2.78), col((0.45, 0.32, 0.18), 0.8), crate)
stripes = empty("bstripes", (0, 0, 0), bear)
gold_s = col((0.95, 0.8, 0.25), 0.4)
for k, zz in enumerate((2.3, 2.19)):
    cube((0.2, 0.04, 0.06), (-0.09, -2.15 + 0.0, zz), gold_s, stripes, rot=(0, R(25), 0)); cube((0.2, 0.04, 0.06), (0.09, -2.15, zz), gold_s, stripes, rot=(0, R(-25), 0))
def put_bear(xy, facing="-y", scale=1.0, helmet=False, load=False, walk_to=None, stripe=False):
    r = bear; r.scale = (scale,) * 3; key(r, S.f0, "scale"); key(r, S.f1, "scale")
    rz = FACE[facing] if isinstance(facing, str) else facing
    place(r, S.f0, (xy[0], xy[1], 0), rz)
    if walk_to is None: place(r, S.f1, (xy[0], xy[1], 0), rz)
    else:
        steps = max(2, S.n // 6)
        for k in range(steps + 1):
            t = k / steps; f = S.f0 + int(t * (S.n - 1))
            place(r, f, (xy[0] + (walk_to[0] - xy[0]) * t, xy[1] + (walk_to[1] - xy[1]) * t, 0.08 if k % 2 else 0), rz)
    showg(helm, S.f0, helmet); showg(crate, S.f0, load); showg(stripes, S.f0, helmet and stripe)

# ---- badge: round blue disc with a bear head holding a shell
badge = empty("badge", HIDE)
navy, gold = col((0.12, 0.2, 0.45), 0.6), col((0.85, 0.68, 0.2), 0.4, metal=0.4)
cyl(0.22, 1.8, (0, 0.05, 0.9), wood, badge, v=10)
cyl(1.6, 0.18, (0, 0, 2.7), gold, badge, rot=(R(90), 0, 0), v=40); cyl(1.4, 0.2, (0, -0.02, 2.7), navy, badge, rot=(R(90), 0, 0), v=40)
sph(0.62, (0, -0.2, 2.95), brown, badge, scale=(1, 0.6, 1)); sph(0.26, (0, -0.55, 2.8), tan, badge, scale=(1, 0.6, 0.8)); sph(0.07, (0, -0.76, 2.86), INK, badge, seg=8)
for dx in (-0.22, 0.22): sph(0.06, (dx, -0.62, 3.1), INK, badge, seg=8)
for dx in (-0.5, 0.5): sph(0.2, (dx, -0.1, 3.5), brown, badge, scale=(1, 0.6, 1), seg=10)
qm = text("?", (3.0, 3, 0.9), 3.4, col((0.95, 0.4, 0.05), 0.4, emit=0.8)); qm.visible_shadow = False; show(qm, 1, False)

SHOTS = {
 "hook":     ((0.5, -6.6, 1.7), (0, 0, 0.9), (0.2, -5.8, 1.7), (0, 0, 0.9)),
 "iran":     ((0, -9.2, 2.6), (0, 0, 1.7), (0, -8.4, 2.6), (0, 0, 1.7)),
 "name":     ((0, -7.8, 2.5), (-0.2, 0, 1.6), (0, -7.0, 2.5), (-0.2, 0, 1.6)),
 "unit":     ((0, -11.8, 3.0), (0, 0, 1.8), (0, -10.8, 3.0), (0, 0, 1.8)),
 "care":     ((-0.4, -10.0, 2.6), (0, 0, 1.7), (0.4, -9.2, 2.6), (0, 0, 1.7)),
 "march":    ((0, -11.8, 2.8), (0, 0, 1.7), (0, -11.0, 2.8), (0, 0, 1.7)),
 "carry":    ((0, -10.0, 2.8), (0, 0, 1.9), (0, -9.2, 2.8), (0, 0, 1.9)),
 "corporal": ((0, -12.4, 3.0), (0, 0, 1.8), (0, -11.6, 3.0), (0, 0, 1.8)),
 "huge":     ((0, -13.2, 1.4), (0, 0, 3.0), (0, -12.4, 1.4), (0, 0, 3.0)),
 "badge":    ((0, -10.8, 3.0), (0, 2, 2.4), (0, -10.0, 3.0), (0, 2, 2.4)),
 "end":      ((-0.8, -12.2, 2.6), (0, 0, 1.8), (0.8, -12.2, 2.6), (0, 0, 1.8)),
 "disband":  ((0, -10.8, 2.8), (0, 2, 1.8), (0, -10.0, 2.8), (0, 2, 1.8)),
 "question": ((0, -9.0, 2.8), (0, 0, 2.0), (0, -8.2, 2.8), (0, 0, 2.0)),
 "options":  ((0.4, -9.0, 2.8), (0, 0, 2.0), (-0.2, -8.2, 2.8), (0, 0, 2.0)),
}
def park(o, loc=HIDE, rz=0.0): place(o, S.f0, loc, rz); place(o, S.f1, loc, rz)

for i, s in each_scene():
    sh, lc = s["shot"], s["loc"]; shot(sh, SHOTS)
    show(sand, S.f0, lc != "italy"); show(grass, S.f0, lc == "italy")
    showg(mtn, S.f0, lc == "iran"); showg(itl, S.f0, lc == "italy"); showg(camp, S.f0, lc != "iran"); showg(flag, S.f0, lc != "iran" and sh in ("unit", "care", "march"))
    P = {}; bz = None; truck_move = False
    if sh == "hook": bz = dict(xy=(0, 0), helmet=True)
    if sh == "iran":
        bz = dict(xy=(0, -0.5), scale=0.75); P["sa"] = ((-2.3, 0), "+x-y", "point", None); P["sb"] = ((2.3, 0), "-x-y", "hold", None)
    if sh == "name":
        bz = dict(xy=(0.6, 0), scale=0.6); P["sa"] = ((-1.7, 0.3), "+x-y", "point", None)
    if sh == "unit":
        bz = dict(xy=(0, 0), scale=0.8); P["sa"] = ((-2.9, 0), "-y", "stand", None); P["sb"] = ((2.9, 0), "-y", "wave", None)
    if sh == "care":
        bz = dict(xy=(1.2, 0), facing="-x-y", scale=0.9); P["sa"] = ((-2.2, 0), "+x-y", "hold", None)
    if sh == "march":
        bz = dict(xy=(0.2, 0), facing="+x-y", walk_to=(1.0, 0)); P["sa"] = ((-3.4, 0), "+x-y", "brave", (-2.6, 0))
    if sh == "carry":
        bz = dict(xy=(0.5, 0), facing="+x-y", helmet=True, load=True); P["sa"] = ((-2.6, 0.5), "+x-y", "brave", None)
    if sh == "corporal":
        bz = dict(xy=(0, 0), helmet=True, stripe=True); P["sa"] = ((-3.1, 0), "+x-y", "cheer", None); P["sb"] = ((3.1, 0), "-x-y", "cheer", None)
    if sh == "huge":
        bz = dict(xy=(0, 0.5), scale=1.5, helmet=True, stripe=True); P["sa"] = ((2.9, -1.0), "-x-y", "stand", None)
    if sh == "badge":
        place(badge, S.f0, (0, 2, 0)); place(badge, S.f1, (0, 2, 0)); badge.scale = (1.2,) * 3; key(badge, S.f0, "scale"); key(badge, S.f1, "scale")
        P["sa"] = ((-3.0, -0.5), "+x-y", "point", None); P["sb"] = ((3.0, -0.5), "-x-y", "cheer", None)
    if sh == "end":
        bz = dict(xy=(0, 0), helmet=True, stripe=True); P["sa"] = ((-3.1, 0), "+x-y", "cheer", None); P["sb"] = ((3.1, 0), "-x-y", "cheer", None)
    if sh == "disband":
        bz = dict(xy=(0, 0)); P["sa"] = ((-2.9, 0), "+x-y", "wave", None); P["sb"] = ((2.9, 0), "-x-y", "sad", None); truck_move = True
    if sh in ("question", "options"): bz = dict(xy=(0, 0))
    if sh != "badge": park(badge)
    for p in PEOPLE:
        if p["name"] in P:
            xy, f, ps, w = P[p["name"]]; put_person(p, xy, f, ps, walk_to=w)
        else: hide(p)
    if bz: put_bear(**bz)
    else: park(bear); showg(helm, S.f0, False); showg(crate, S.f0, False); showg(stripes, S.f0, False)
    if truck_move: move(truck, S.f0, S.f1, (-5, 7, 0), (8, 7, 0))
    else: park(truck)
    show(qm, S.f0, sh == "question")
finish(linear=("bear", "truck", "sa", "sb"))
