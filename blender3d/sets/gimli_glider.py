"""Set for 'A Jet Ran Out of Fuel at 41,000 Feet' (Air Canada Flight 143): airport apron, jet, cockpit, sky, landing-site aerial.
Scene fields: shot, pose. Shots: sky_hook apron_wide taxi queue plane_nose signs bars cock_two sky_low sky_back capt_close sky_far aerial1 aerial2 aerial3."""
import os, sys; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from kit3d import *

world(sky=(0.5, 0.72, 0.95), strength=0.8, sun=3.0)
ground((0.5, 0.6, 0.28), bump=0.2)
rnd = random.Random(5)

# ---- apron: tarmac, terminal building (far behind the plane)
cube((90, 50, 0.1), (0, 16, 0.03), col((0.38, 0.38, 0.4), 0.9))
for k in range(-4, 5): cube((3.0, 0.3, 0.02), (k * 9, -6, 0.1), col((0.9, 0.85, 0.3), 0.8))
cube((34, 7, 6), (0, 42, 3), col((0.82, 0.82, 0.85), 0.8)); cube((34.4, 7.2, 0.5), (0, 42, 6.2), col((0.35, 0.4, 0.55), 0.7))
for k in range(-7, 8): cube((1.6, 0.1, 1.5), (k * 2.2, 38.4, 3.2), col((0.5, 0.75, 0.9), 0.2))
cube((4, 4, 14), (22, 44, 7), col((0.7, 0.7, 0.72), 0.8)); cube((5, 5, 2.5), (22, 44, 14.5), col((0.5, 0.75, 0.9), 0.2))

# ---- clouds over the apron and over the cockpit
cl = col((0.97, 0.97, 1.0), 1.0)
for k in range(26):
    cx = rnd.choice([rnd.uniform(-170, 170), rnd.uniform(-380, -220)]); cy = rnd.uniform(110, 260); cz = rnd.uniform(30, 90); r_ = rnd.uniform(9, 16)
    for d in range(3): sph(r_ * (1 - d * 0.18), (cx + d * r_ * 0.9, cy + rnd.uniform(-2, 2), cz + rnd.uniform(-1, 2)), cl, scale=(1.5, 1, 0.55), seg=14)
# Winnipeg: a far skyline of plain boxes
for k, (x, h) in enumerate(((-70, 38), (-55, 55), (-42, 30), (-30, 46), (-18, 34), (-6, 26))):
    cube((9, 9, h), (x - 40, 520, h / 2), col((0.55 + 0.04 * (k % 3), 0.58, 0.66), 0.8))

# ---- landing site (x ~ 396): highway, racetrack, farm field
asph, grass = col((0.2, 0.2, 0.22), 0.9), col((0.3, 0.55, 0.22), 0.95)
cube((8, 230, 0.08), (366, 60, 0.04), asph)
for k in range(-9, 10): cube((0.5, 5, 0.02), (366, 60 + k * 11, 0.1), col((0.95, 0.9, 0.3), 0.8))
cyl(15, 0.08, (389, 40, 0.05), asph, v=48); cyl(10, 0.1, (389, 40, 0.07), grass, v=48)
cube((1.2, 5.6, 0.02), (389, 26.2, 0.1), col((0.95, 0.95, 0.95), 0.8))                    # start line across the track
for dx in (-1.5, 1.5): cube((2.2, 1.0, 0.5), (389 + dx * 3.6, 53.5, 0.35), col((0.8, 0.2, 0.2) if dx < 0 else (0.2, 0.4, 0.8), 0.5))
for dx, w in ((-6, 3), (-3.5, 3), (3.5, 3), (6, 3)): cube((w, 1.6, 0.9), (389 + dx * 1.4, 21.3, 0.5), col((0.6, 0.55, 0.45), 0.8))   # small grandstand blocks
cube((26, 36, 0.06), (419, 40, 0.04), col((0.86, 0.7, 0.22), 0.95))
for k in range(-5, 6): cube((0.8, 36, 0.02), (419 + k * 2.2, 40, 0.09), col((0.78, 0.6, 0.15), 0.95))

# ---- cast
capt = person("capt", col((0.95, 0.95, 0.97), 0.8), NAVY, hat="cap", hat_col=(0.12, 0.17, 0.33), moustache=True)
fo = person("fo", col((0.95, 0.95, 0.97), 0.8), NAVY, hat="cap", hat_col=(0.12, 0.17, 0.33))
worker = person("worker", col((0.95, 0.55, 0.1), 0.8), PANTS_BROWN, hat="helmet", hat_col=(0.95, 0.85, 0.15))
pax = [person("pax%d" % k, c, p, hair=h, bun=b, dress=d) for k, (c, p, h, b, d) in enumerate((
    (SHIRT_RED, PANTS_DARK, (0.3, 0.18, 0.1), False, False), (SHIRT_GREEN, PANTS_BROWN, (0.1, 0.1, 0.1), False, False),
    (col((0.9, 0.7, 0.2), 0.8), PANTS_DARK, (0.55, 0.3, 0.1), True, True), (SHIRT_BLUE, PANTS_KHAKI, (0.85, 0.75, 0.4), False, False),
    (col((0.6, 0.3, 0.6), 0.8), PANTS_DARK, (0.15, 0.1, 0.1), True, True)))]

# ---- the jet (faces +x). parts as children of "plane"
plane = empty("plane", HIDE); body = col((0.96, 0.96, 0.98), 0.4); belly = col((0.72, 0.74, 0.78), 0.5); dark = col((0.12, 0.14, 0.2), 0.3)
sph(1.15, (0, 0, 0), body, plane, scale=(7.4, 1, 1), seg=24)
cube((13.4, 2.34, 0.14), (0, 0, 0.1), col((0.75, 0.15, 0.15), 0.6), plane)
for k in range(10): cube((0.45, 0.05, 0.35), (-4 + k * 0.85, -1.16, 0.55), dark, plane); cube((0.45, 0.05, 0.35), (-4 + k * 0.85, 1.16, 0.55), dark, plane)
sph(0.55, (6.7, 0, 0.5), dark, plane, scale=(1.1, 1.3, 0.55), seg=12)                       # cockpit windows
for sgn in (-1, 1):
    cube((3.4, 8.6, 0.2), (-1.4, sgn * 4.6, -0.5), belly, plane, rot=(0, 0, R(sgn * 20)))
    cyl(0.72, 2.8, (0.6, sgn * 3.6, -1.5), belly, plane, rot=(0, R(90), 0), v=16); cyl(0.55, 0.06, (1.98, sgn * 3.6, -1.5), dark, plane, rot=(0, R(90), 0), v=16)
    cube((1.6, 3.2, 0.14), (-6.6, sgn * 1.8, 0.7), belly, plane, rot=(0, 0, R(sgn * 18)))
cube((2.6, 0.18, 3.2), (-6.4, 0, 2.2), col((0.75, 0.15, 0.15), 0.6), plane, rot=(0, R(-12), 0))
gear = empty("gear", (0, 0, 0), plane)
for gx, gy in ((3.5, 0), (-1.0, -1.2), (-1.0, 1.2)):
    cyl(0.12, 1.4, (gx, gy, -1.7), dark, gear, v=8); cyl(0.5, 0.35, (gx, gy, -2.4), col((0.05, 0.05, 0.06), 0.8), gear, rot=(R(90), 0, 0), v=14)
puffs = empty("puffs", (0, 0, 0), plane)
for sgn in (-1, 1):
    for k, rr in enumerate((0.55, 0.8, 1.1)): sph(rr, (-1.2 - k * 1.5, sgn * 3.6, -1.5 + k * 0.1), col((0.25, 0.25, 0.27), 1.0), puffs, seg=10)

# ---- other props
truck = car("truck", (0.9, 0.5, 0.1)); cyl(0.9, 3.0, (-0.3, 0, 2.4), col((0.8, 0.8, 0.82), 0.4), truck, rot=(0, R(90), 0), v=16)
sign_lb = sign("sg1", "POUNDS", HIDE, w=3.4, h=1.1); sign_kg = sign("sg2", "KILOGRAMS", HIDE, w=4.2, h=1.1)
bar_full = cube((2.2, 1.4, 6.0), HIDE, col((0.2, 0.45, 0.85), 0.5)); bar_half = cube((2.2, 1.4, 3.0), HIDE, col((0.2, 0.45, 0.85), 0.5))
bar_empty = cube((2.2, 1.4, 3.0), HIDE, col((0.8, 0.82, 0.86), 0.7))
lab_need = sign("sg3", "NEEDED", HIDE, w=3.0, h=1.0, post=False); lab_have = sign("sg4", "LOADED", HIDE, w=3.0, h=1.0, post=False)

# ---- cockpit (high in the sky at CP)
CP = (-300, 0, 60)
cube((7.4, 1.2, 0.95), (CP[0], CP[1] - 1.5, CP[2] + 0.5), col((0.25, 0.27, 0.32), 0.6))
for dx in (-2.6, -1.4, 0.0, 1.4, 2.6): cube((0.7, 0.1, 0.35), (CP[0] + dx, CP[1] - 2.12, CP[2] + 0.8), col((0.55, 0.6, 0.7), 0.4))
for dx in (-3.6, 3.6): cube((0.35, 0.5, 5.2), (CP[0] + dx, CP[1] + 2.6, CP[2] + 2.6), col((0.2, 0.22, 0.27), 0.6))
cube((7.6, 0.5, 0.4), (CP[0], CP[1] + 2.6, CP[2] + 5.4), col((0.2, 0.22, 0.27), 0.6))
lights = [sph(0.2, (CP[0] + dx, CP[1] - 2.15, CP[2] + 1.05), col((1.0, 0.1, 0.05), 0.3, emit=6.0), seg=12) for dx in (-2.0, 2.0)]
cube((20, 6, 0.3), (CP[0], CP[1] + 12, CP[2] - 2.6), cl)   # cloud deck behind the cockpit (hides the far ground)

SHOTS = {
 "sky_hook":  ((0, 0, 2.5), (0, 35, 25), (0, 0, 2.5), (1, 35, 27)),
 "apron_wide": ((0, -32, 9), (0, 14, 3), (0, -28, 8), (0, 14, 3)),
 "taxi":      ((0, -28, 6), (0, 14, 3), (2, -27, 5.6), (2, 14, 3)),
 "queue":     ((-3, -15, 4.6), (0, 0, 2.4), (-2, -13.5, 4.4), (0, 0, 2.4)),
 "plane_nose": ((9, -12, 3.2), (0, 17, 3), (7, -9, 3.4), (0, 17, 3)),
 "signs":     ((0, -9.5, 3.4), (0, 0, 2.0), (0, -8.5, 3.3), (0, 0, 2.0)),
 "bars":      ((0, -13, 4.2), (0, 0, 3.8), (0, -12, 4.2), (0, 0, 3.8)),
 "cock_two":  (((CP[0] + 1.5), CP[1] - 7.5, CP[2] + 2.7), (CP[0], CP[1], CP[2] + 2.0), (CP[0] + 0.8, CP[1] - 6.6, CP[2] + 2.7), (CP[0], CP[1], CP[2] + 2.0)),
 "sky_low":   ((-22, 0, 3), (8, 30, 30), (-18, 4, 3), (10, 31, 30)),
 "sky_back":  ((0, 0, 6), (0, 42, 36), (0, 0, 6), (0, 52, 38)),
 "capt_close": ((CP[0] - 0.5, CP[1] - 6.0, CP[2] + 2.5), (CP[0] + 1.5, CP[1], CP[2] + 2.1), (CP[0] + 0.3, CP[1] - 5.2, CP[2] + 2.5), (CP[0] + 1.5, CP[1], CP[2] + 2.1)),
 "sky_far":   ((0, 0, 6), (0, 100, 24), (0, 0, 6), (0, 100, 25)),
 "aerial1":   ((396, -80, 52), (396, 25, 12), (396, -76, 50), (396, 25, 12)),
 "aerial2":   ((396, -76, 50), (396, 25, 12), (396, -68, 45), (396, 27, 11)),
 "aerial3":   ((396, -88, 54), (396, 25, 14), (396, -84, 53), (396, 25, 14)),
}

def park(o, loc=HIDE, rz=0.0): place(o, S.f0, loc, rz); place(o, S.f1, loc, rz)
def letter(ch, x, color):
    t = text(ch, (x, 14, 6), 13, col(color, 0.4, 1.0), rot=(R(90), 0, 0)); return t
LET = {"A": letter("A", 366, (0.95, 0.2, 0.2)), "B": letter("B", 389, (0.2, 0.55, 0.95)), "C": letter("C", 420, (0.95, 0.75, 0.1))}
for t in LET.values(): show(t, 1, False)

FLY = {   # shot -> (start pos, end pos, rz, gear?, puffs?)
 "sky_hook": ((-24, 35, 27), (24, 35, 30), 0.0, False, False),
 "sky_low":  ((-6, 30, 34), (14, 33, 33), R(-8), False, True),
 "sky_back": ((0, 32, 36), (0, 78, 40), R(90), False, False),
 "sky_far":  ((-26, 62, 38), (22, 62, 33), R(5), False, False),
 "aerial1":  ((396, -34, 32), (396, 2, 20), R(90), False, False),
 "aerial2":  ((396, -26, 25), (396, 22, 12), R(90), False, False),
}
PARK = {"apron_wide": ((0, 22, 2.6), 0.0), "queue": ((0, 24, 2.6), 0.0), "plane_nose": ((0, 17, 2.6), R(-38)), "signs": ((0, 26, 2.6), 0.0), "bars": ((0, 26, 2.6), 0.0)}

for i, s in each_scene():
    sh = s["shot"]; pose = s.get("pose", "stand"); shot(sh, SHOTS)
    # plane
    if sh in FLY:
        a, b, rz, g, pf = FLY[sh]; move(plane, S.f0, S.f1, a, b, rz); showg(gear, S.f0, g); showg(puffs, S.f0, pf)
    elif sh == "taxi":
        move(plane, S.f0, S.f1, (-9, 14, 2.6), (9, 14, 2.6), 0.0); showg(gear, S.f0, True); showg(puffs, S.f0, False)
    elif sh in PARK:
        park(plane, *PARK[sh]); showg(gear, S.f0, True); showg(puffs, S.f0, False)
    else: park(plane)
    # people
    wk = sh in ("apron_wide", "signs", "bars")
    if sh == "apron_wide": put_person(worker, (-6, -2), "-y", "wave")
    elif sh == "signs": put_person(worker, (0, 0), "-y", pose)
    elif sh == "bars": put_person(worker, (0, -3.5), "-y", pose)
    else: hide(worker)
    for k, p in enumerate(pax):
        if sh == "queue": put_person(p, (-6 + k * 3.0, 3.0), "-y", "wave" if k % 2 else "stand", walk_to=(-6 + k * 3.0, -1.0))
        else: hide(p)
    if sh in ("cock_two", "capt_close"):
        put_person(capt, (CP[0] - 1.6, CP[1]), "-y", pose, z=CP[2]); 
        if sh == "cock_two": put_person(fo, (CP[0] + 1.8, CP[1]), "-y", "shock", z=CP[2])
        else: hide(fo)
    else: hide(capt, fo)
    # props
    if sh == "apron_wide": park(truck, (-14, 6, 0), 0.0)
    else: park(truck)
    if sh == "signs": park(sign_lb, (-4.0, 1.5, 0)); park(sign_kg, (4.2, 1.5, 0))
    else: park(sign_lb); park(sign_kg)
    if sh == "bars":
        park(bar_full, (-2.6, 1.5, 3.0)); park(bar_half, (2.6, 1.5, 1.5)); park(bar_empty, (2.6, 1.5, 4.5))
        park(lab_need, (-2.6, 1.5, 7.2)); park(lab_have, (2.6, 1.5, 7.2))
    else:
        for o in (bar_full, bar_half, bar_empty, lab_need, lab_have): park(o)
    for k, l in enumerate(lights):
        for f in range(S.f0, S.f1 + 1, 6):
            show(l, f, sh in ("cock_two", "capt_close") and ((f - S.f0) // 6) % 2 == (k if sh == "cock_two" else 0))
    for k, t in LET.items(): showg(t, S.f0, sh == "aerial3")
finish(linear=("plane", "capt", "fo", "worker", "pax", "truck"))
