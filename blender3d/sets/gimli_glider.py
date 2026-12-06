"""Set for 'A Jet Ran Out of Fuel at 41,000 Feet' (Air Canada Flight 143): airport apron, jet, cockpit, sky, landing-site aerial.
Scene fields: shot, pose. Shots: sky_hook apron_wide taxi queue plane_nose signs bars cock_two sky_low sky_back capt_close sky_far aerial1 aerial2 aerial3."""
import os, sys; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from kit3d import *

world(sky=(0.5, 0.72, 0.95), strength=0.8, sun=3.0)
ground((0.28, 0.45, 0.15), bump=0.2)
rnd = random.Random(5)

# ---- apron: tarmac, terminal building (far behind the plane)
cube((90, 50, 0.1), (0, 16, 0.03), col((0.38, 0.38, 0.4), 0.9))
cube((34, 7, 6), (0, 42, 3), col((0.82, 0.82, 0.85), 0.8)); cube((34.4, 7.2, 0.5), (0, 42, 6.2), col((0.35, 0.4, 0.55), 0.7))
for k in range(-7, 8): cube((1.6, 0.1, 1.5), (k * 2.2, 38.4, 3.2), col((0.5, 0.75, 0.9), 0.2))
cube((4, 4, 14), (10, 46, 7), col((0.7, 0.7, 0.72), 0.8)); cube((5, 5, 2.5), (10, 46, 14.5), col((0.5, 0.75, 0.9), 0.2))

# ---- clouds over the apron and over the cockpit
cl = col((0.97, 0.97, 1.0), 1.0, emit=0.7)
GRP = {n: empty(n, (0, 0, 0)) for n in ('cl_apron', 'cl_cock', 'cl_sky')}
for k in range(40):
    cx = rnd.choice([rnd.uniform(-170, 170), rnd.uniform(-380, -220), rnd.uniform(520, 640), rnd.uniform(760, 880)]); cy = rnd.uniform(70, 260); cz = rnd.uniform(30, 90)
    if cx > 500: cy = rnd.uniform(110, 300); cz = rnd.uniform(60, 110)
    r_ = rnd.uniform(9, 16)
    g_ = GRP['cl_sky'] if cx > 500 else GRP['cl_cock'] if cx < -200 else GRP['cl_apron']
    for d in range(3): sph(r_ * (1 - d * 0.18), (cx + d * r_ * 0.9, cy + rnd.uniform(-2, 2), cz + rnd.uniform(-1, 2)), cl, g_, scale=(1.5, 1, 0.55), seg=14)
# Winnipeg: a far-away airport (only shown in the 'too far' scene)
wpg = empty("wpg", (0, 0, 0))
cube((60, 12, 11), (700, 262, 5.5), col((0.8, 0.8, 0.84), 0.8), wpg); cube((60.4, 12.2, 1.2), (700, 262, 11.6), col((0.3, 0.38, 0.55), 0.7), wpg)
for k in range(-8, 9): cube((2.2, 0.1, 2.0), (700 + k * 3.2, 255.9, 6), col((0.5, 0.75, 0.9), 0.2), wpg)
cube((5, 5, 26), (742, 262, 13), col((0.7, 0.7, 0.72), 0.8), wpg); cube((7, 7, 3.5), (742, 262, 27.5), col((0.5, 0.75, 0.9), 0.2), wpg)
sign("sgw", "WINNIPEG", (700, 248, 24), w=72, h=15, post=False, parent=wpg)
for _x in (-30, 30): cube((1.6, 1.6, 20), (700 + _x, 248, 10), col((0.45, 0.32, 0.2), 0.8), wpg)
# ---- landing site (x ~ 396): highway, racetrack, farm field
asph, grass = col((0.2, 0.2, 0.22), 0.9), col((0.3, 0.55, 0.22), 0.95)
cube((8, 230, 0.08), (366, 60, 0.04), asph)
for k in range(-9, 10): cube((0.5, 5, 0.02), (366, 60 + k * 11, 0.1), col((0.95, 0.9, 0.3), 0.8))
cyl(15, 0.08, (389, 40, 0.05), asph, v=48); cyl(10, 0.1, (389, 40, 0.07), grass, v=48)
cube((1.2, 5.6, 0.02), (389, 26.2, 0.1), col((0.95, 0.95, 0.95), 0.8))                    # start line across the track
for dx in (-1.5, 1.5): cube((2.2, 1.0, 0.5), (389 + dx * 3.6, 53.5, 0.35), col((0.8, 0.2, 0.2) if dx < 0 else (0.2, 0.4, 0.8), 0.5))
for dx, w in ((-6, 3), (-3.5, 3), (3.5, 3), (6, 3)): cube((w, 1.6, 0.9), (389 + dx * 1.4, 21.3, 0.5), col((0.6, 0.55, 0.45), 0.8))   # small grandstand blocks
for gx in range(330, 480, 25):
    for gy in range(-25, 160, 25):
        if 345 < gx + 12 and gx - 12 < 445 and 15 < gy + 12 and gy - 12 < 68: continue
        cube((23, 23, 0.1), (gx, gy, 0.05), col(rnd.choice([(0.22, 0.4, 0.12), (0.3, 0.44, 0.14), (0.45, 0.42, 0.16), (0.2, 0.36, 0.1)]), 0.95))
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
plane = empty("plane", HIDE); body = col((0.95, 0.95, 0.97), 0.4, emit=0.7); belly = col((0.86, 0.87, 0.9), 0.5, emit=0.9); dark = col((0.12, 0.14, 0.2), 0.3)
sph(1.15, (0, 0, 0), body, plane, scale=(7.4, 1, 1), seg=24)
cube((13.4, 2.34, 0.14), (0, 0, 0.1), col((0.75, 0.15, 0.15), 0.6), plane)
for k in range(10): cube((0.45, 0.05, 0.35), (-4 + k * 0.85, -1.16, 0.55), dark, plane); cube((0.45, 0.05, 0.35), (-4 + k * 0.85, 1.16, 0.55), dark, plane)
sph(0.55, (6.7, 0, 0.5), dark, plane, scale=(1.1, 1.3, 0.55), seg=12)                       # cockpit windows
for sgn in (-1, 1):
    cube((3.4, 8.6, 0.14), (-1.4, sgn * 4.6, -0.35), belly, plane, rot=(0, 0, R(sgn * 20)))
    cyl(0.8, 3.0, (0.6, sgn * 3.6, -1.45), belly, plane, rot=(0, R(90), 0), v=16); cyl(0.62, 0.06, (2.12, sgn * 3.6, -1.45), dark, plane, rot=(0, R(90), 0), v=16)
    cube((1.6, 3.2, 0.14), (-6.6, sgn * 1.8, 0.7), belly, plane, rot=(0, 0, R(sgn * 18)))
_bm = bmesh.new(); _pts = ((-4.6, 0.7), (-7.8, 0.7), (-7.8, 4.0), (-6.4, 4.0))
_v = [[_bm.verts.new((x, y, z)) for x, z in _pts] for y in (-0.2, 0.2)]
_bm.faces.new(_v[0]); _bm.faces.new(_v[1][::-1])
for _i in range(4): _bm.faces.new((_v[0][_i], _v[0][(_i + 1) % 4], _v[1][(_i + 1) % 4], _v[1][_i]))
_fin = mesh_obj("fin", _bm, col((0.5, 0.07, 0.1), 0.6)); _fin.parent = plane
for _p in _fin.data.polygons: _p.use_smooth = False
gear = empty("gear", (0, 0, 0), plane)
for gx, gy in ((3.5, 0), (-1.0, -1.2), (-1.0, 1.2)):
    cyl(0.12, 1.4, (gx, gy, -1.7), dark, gear, v=8); cyl(0.5, 0.35, (gx, gy, -2.4), col((0.05, 0.05, 0.06), 0.8), gear, rot=(R(90), 0, 0), v=14)
puffs = empty("puffs", (0, 0, 0), plane)
for sgn in (-1, 1):
    for k, rr in enumerate((0.45, 0.65, 0.9)): sph(rr, (-2.6 - k * 1.9, sgn * 3.6, -1.2 + k * 0.35), col((0.62, 0.62, 0.64), 1.0, emit=0.5), puffs, seg=10)

# ---- other props
truck = car("truck", (0.9, 0.5, 0.1)); cyl(0.9, 3.0, (-0.3, 0, 2.4), col((0.8, 0.8, 0.82), 0.4), truck, rot=(0, R(90), 0), v=16)
sign_lb = sign("sg1", "POUNDS", HIDE, w=3.0, h=1.1); sign_kg = sign("sg2", "KILOGRAMS", HIDE, w=3.9, h=1.1)
bar_full = cube((2.2, 1.4, 6.0), HIDE, col((0.2, 0.45, 0.85), 0.5)); bar_half = cube((2.1, 1.6, 3.0), HIDE, col((0.2, 0.45, 0.85), 0.5))
bar_empty = cube((2.2, 1.4, 6.0), HIDE, col((0.8, 0.82, 0.86), 0.7))
lab_need = sign("sg3", "NEEDED", HIDE, w=3.0, h=1.0, post=False); lab_have = sign("sg4", "LOADED", HIDE, w=3.0, h=1.0, post=False)

# ---- cockpit (high in the sky at CP)
CP = (-300, 0, 60)
# cockpit seen through the windshield: glare shield in front, pilots facing us, bulkhead behind
GREY = col((0.8, 0.8, 0.84), 0.7); DK = col((0.2, 0.22, 0.27), 0.6)
cube((9.6, 0.8, 3.2), (CP[0], CP[1] - 2.0, CP[2] - 0.1), col((0.3, 0.32, 0.38), 0.6))                       # glare shield / nose cowl
cube((9.6, 8, 0.3), (CP[0], CP[1] + 1.0, CP[2] - 0.15), col((0.3, 0.3, 0.34), 0.9))                         # floor
for dx in (-3.8, 3.8): cube((0.4, 0.5, 5.4), (CP[0] + dx, CP[1] - 2.6, CP[2] + 2.8), DK)                  # windshield pillars (in front of the pilots)
cube((9.6, 0.5, 0.5), (CP[0], CP[1] - 2.6, CP[2] + 5.5), DK)                                              # windshield top beam
for dx in (-4.6, 4.6): cube((0.5, 9, 5.8), (CP[0] + dx, CP[1] + 0.5, CP[2] + 2.9), GREY)                # side walls
cube((9.6, 9, 0.7), (CP[0], CP[1] + 0.5, CP[2] + 5.7), GREY)                                              # ceiling
cube((9.6, 0.4, 5.8), (CP[0], CP[1] + 3.4, CP[2] + 2.9), GREY)                                            # bulkhead behind the pilots
cube((2.2, 0.1, 4.2), (CP[0] + 3.0, CP[1] + 3.15, CP[2] + 2.1), col((0.55, 0.57, 0.62), 0.7))              # cabin door
for dx in (-2.8, -1.4, 0.0, 1.4):
    cube((1.0, 0.08, 0.7), (CP[0] + dx, CP[1] + 3.15, CP[2] + 4.5), col((0.08, 0.3, 0.35), 0.3, emit=0.8))
    for _k, _c in enumerate(((1, 0.8, 0.2), (0.3, 1, 0.4), (1, 0.3, 0.3))): cube((0.12, 0.05, 0.12), (CP[0] + dx - 0.3 + _k * 0.3, CP[1] + 3.1, CP[2] + 4.5), col(_c, 0.3, emit=2.0))
lights = [sph(0.14, (CP[0] + dx, CP[1] - 2.0, CP[2] + 1.65), col((1.0, 0.1, 0.05), 0.3, emit=6.0), seg=12) for dx in (-0.35, 0.35)]
pass

SHOTS = {
 "sky_hook":  ((700, -6, 30), (700, 30, 36), (700, -6, 30), (700, 30, 37)),
 "apron_wide": ((0, -20, 6.5), (0, 16, 2.6), (0, -17, 6.0), (0, 16, 2.6)),
 "taxi":      ((0, -20, 2.2), (0, 14, 3.0), (1.5, -19, 2.2), (0.5, 14, 3.0)),
 "queue":     ((-0.3, -14.5, 3.0), (0, 0, 0.4), (-0.3, -13.5, 3.0), (0, 0, 0.4)),
 "plane_nose": ((10, -11, 3.6), (0, 17, 2.6), (8, -9, 3.6), (0, 17, 2.6)),
 "signs":     ((0, -13, 3.0), (0, 0, 0.2), (0, -12, 3.0), (0, 0, 0.2)),
 "bars":      ((0, -14, 4.0), (0, 0, 3.0), (0, -13, 4.0), (0, 0, 3.0)),
 "cock_two":  ((CP[0] + 0.5, CP[1] - 7.5, CP[2] + 2.3), (CP[0], CP[1], CP[2] + 1.9), (CP[0] + 0.5, CP[1] - 6.6, CP[2] + 2.3), (CP[0], CP[1], CP[2] + 1.9)),
 "sky_low":   ((688, -6, 24), (700, 40, 38), (690, -6, 24), (701, 40, 38)),
 "sky_back":  ((700, 0, 26), (700, 50, 40), (700, 0, 26), (700, 60, 42)),
 "capt_close": ((CP[0] - 1.6, CP[1] - 5.6, CP[2] + 2.2), (CP[0] - 1.6, CP[1], CP[2] + 1.6), (CP[0] - 1.6, CP[1] - 4.8, CP[2] + 2.2), (CP[0] - 1.6, CP[1], CP[2] + 1.6)),
 "sky_far":   ((700, 0, 34), (700, 100, 46), (700, 0, 34), (700, 100, 47)),
 "aerial1":   ((396, -80, 50), (396, 62, 0), (396, -76, 48), (396, 62, 0)),
 "aerial2":   ((396, -76, 48), (396, 62, 0), (396, -68, 44), (396, 60, 0)),
 "aerial3":   ((396, -84, 52), (396, 58, 0), (396, -80, 50), (396, 58, 0)),
}

def park(o, loc=HIDE, rz=0.0): place(o, S.f0, loc, rz); place(o, S.f1, loc, rz)
def letter(ch, x, color):
    t = text(ch, (x, -4, 1), 17, col(color, 0.5, 0.25), rot=(R(62), 0, 0)); t.visible_shadow = False; return t
LET = {"A": letter("A", 372, (0.9, 0.1, 0.1)), "B": letter("B", 389, (0.1, 0.35, 0.9)), "C": letter("C", 417, (0.55, 0.2, 0.85))}
for t in LET.values(): show(t, 1, False)

FLY = {   # shot -> (start pos, end pos, rz, gear?, puffs?)
 "sky_hook": ((697.5, 30, 36), (702.5, 30, 37), R(-25), False, False),
 "sky_low":  ((698, 40, 38), (702, 38, 37), R(-30), False, True),
 "sky_back": ((700, 38, 38), (700, 70, 42), R(90), False, False),
 "sky_far":  ((692, 75, 56), (708, 75, 54), R(5), False, False),
 "aerial1":  ((396, -45, 44), (396, -28, 40), R(90), False, False),
 "aerial2":  ((396, -28, 40), (396, -10, 33), R(90), False, False),
}
PARK = {"apron_wide": ((0, 16, 2.6), R(-22)), "queue": ((0, 24, 2.6), 0.0), "plane_nose": ((0, 17, 2.6), R(-38)), "signs": ((0, 30, 2.6), 0.0), "bars": ((0, 30, 2.6), 0.0)}

for i, s in each_scene():
    sh = s["shot"]; pose = s.get("pose", "stand"); shot(sh, SHOTS)
    # plane
    if sh in FLY:
        a, b, rz, g, pf = FLY[sh]; move(plane, S.f0, S.f1, a, b, rz); showg(gear, S.f0, g); showg(puffs, S.f0, pf)
    elif sh == "taxi":
        move(plane, S.f0, S.f1, (-4, 14, 2.6), (2, 14, 2.6), R(-12)); showg(gear, S.f0, True); showg(puffs, S.f0, False)
    elif sh in PARK:
        park(plane, *PARK[sh]); showg(gear, S.f0, True); showg(puffs, S.f0, False)
    else: park(plane)
    # people
    if sh == "apron_wide": put_person(worker, (-4.0, -2), "-y", "wave")
    elif sh == "signs": put_person(worker, (0, -1.0), "-y", pose)
    else: hide(worker)
    for k, p in enumerate(pax):
        if sh == "queue" and k < 4: put_person(p, (-3.0 + k * 2.0, 2.5), "-y", "wave" if k % 2 else "stand", walk_to=(-3.0 + k * 2.0, -1.0))
        else: hide(p)
    if sh in ("cock_two", "capt_close"):
        put_person(capt, (CP[0] - 1.6, CP[1]), "-y", pose, z=CP[2]); 
        if sh == "cock_two": put_person(fo, (CP[0] + 1.5, CP[1]), "-y", "scared", z=CP[2])
        else: hide(fo)
    else: hide(capt, fo)
    # props
    if sh == "apron_wide": park(truck, (-14, 6, 0), 0.0)
    else: park(truck)
    if sh == "signs": park(sign_lb, (-2.8, 1.5, 0)); park(sign_kg, (3.2, 1.5, 0))
    else: park(sign_lb); park(sign_kg)
    if sh == "bars":
        park(bar_full, (-2.6, 1.5, 3.0)); park(bar_empty, (2.6, 1.6, 3.0))
        place(bar_half, S.f0, (2.6, 1.45, 0.08)); bar_half.scale = (2.1, 1.6, 0.1); key(bar_half, S.f0, 'scale'); place(bar_half, S.at(0.5), (2.6, 1.45, 1.5)); bar_half.scale = (2.1, 1.6, 3.0); key(bar_half, S.at(0.5), 'scale'); place(bar_half, S.f1, (2.6, 1.45, 1.5))
        park(lab_need, (-2.6, 1.5, 7.2)); park(lab_have, (2.6, 1.5, 7.2))
    else:
        for o in (bar_full, bar_half, bar_empty, lab_need, lab_have): park(o)
        bar_half.scale = (2.1, 1.6, 3.0); key(bar_half, S.f0, 'scale')
    for k, l in enumerate(lights):
        for f in range(S.f0, S.f1 + 1, 6):
            show(l, f, (sh == "cock_two" and ((f - S.f0) // 6) % 2 == k) or False)
    for k, t in LET.items(): showg(t, S.f0, sh == "aerial3")
    showg(wpg, S.f0, sh == "sky_far"); place(wpg, S.f0, (0, 0, 0)); place(wpg, S.f1, (0, 0, 0))
    showg(GRP["cl_apron"], S.f0, sh in ("apron_wide", "taxi", "queue", "plane_nose", "signs", "bars"))
    showg(GRP["cl_cock"], S.f0, False)
    showg(GRP["cl_sky"], S.f0, sh in ("sky_hook", "sky_low", "sky_back", "sky_far"))
finish(linear=("plane", "capt", "fo", "worker", "pax", "truck"))
