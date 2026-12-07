"""Set for 'A Con Man Sold the Eiffel Tower. Twice.' (Paris 1925): the tower, a hotel street, cast of 4, a getaway car, a money bag.
Scene fields: shot, who (list of person ids: lus poi d1 d2), pose. Shots: tower_hook tower_wide tower_low lustig_close lustig_med dealers
two pay road poisson_close tower_still away poisson_med poisson_q options."""
import os, sys; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from kit3d import *

world(sky=(0.62, 0.78, 0.95), strength=0.8, sun=3.0)
ground((0.52, 0.5, 0.46), bump=0.1)
hills((0.45, 0.55, 0.4))

# ---- park lawn + road
cube((70, 56, 0.06), (0, 62, 0.03), col((0.3, 0.52, 0.24), 0.95))
cube((120, 6, 0.05), (0, -4, 0.025), col((0.28, 0.28, 0.3), 0.9))
for k in range(-9, 10): cube((2.2, 0.25, 0.02), (k * 6, -4, 0.06), col((0.9, 0.9, 0.85), 0.8))

# ---- the tower (rusty iron lattice) at (0, 60)
TX, TY = 0.0, 60.0
iron = col((0.42, 0.27, 0.2), 0.7)
def bar(p0, p1, r, m):
    a, b = Vector(p0), Vector(p1); d = b - a
    return cyl(r, d.length, tuple((a + b) / 2), m, rot=tuple(d.to_track_quat("Z", "Y").to_euler()), v=8)
def half(z): return 9.0 - 7.8 * z / 40.0          # leg offset from the centre line at height z
for sx in (-1, 1):
    for sy in (-1, 1): bar((TX + sx * 9, TY + sy * 9, 0), (TX + sx * 1.2, TY + sy * 1.2, 40), 0.7, iron)
for z0, z1 in ((0, 14), (14, 30), (30, 40)):
    a, b = half(z0), half(z1)
    for sy in (-1, 1):   # front/back faces (x varies)
        bar((TX - a, TY + sy * a, z0), (TX + b, TY + sy * b, z1), 0.22, iron); bar((TX + a, TY + sy * a, z0), (TX - b, TY + sy * b, z1), 0.22, iron)
    for sx in (-1, 1):   # side faces (y varies)
        bar((TX + sx * a, TY - a, z0), (TX + sx * b, TY + b, z1), 0.22, iron); bar((TX + sx * a, TY + a, z0), (TX + sx * b, TY - b, z1), 0.22, iron)
for z in (14, 30):
    h = half(z); cube((2 * h + 1.6, 2 * h + 1.6, 0.9), (TX, TY, z), iron)
    cube((2 * h + 2.2, 0.3, 0.9), (TX, TY - h - 0.9, z + 0.9), iron); cube((2 * h + 2.2, 0.3, 0.9), (TX, TY + h + 0.9, z + 0.9), iron)
cube((3.4, 3.4, 2.2), (TX, TY, 41), iron)
cone(1.6, 0.0, 20, (TX, TY, 52), iron, v=12)
bar((TX - 6.2, TY - 6.2, 0.8), (TX + 6.2, TY - 6.2, 0.8), 0.3, iron)

# ---- hotel street: hotel, buildings, trees
house(-17, 24, w=11, d=6, h=5.5, wall=(0.93, 0.88, 0.78), roof=(0.4, 0.42, 0.5), name="hotel")
sign("hotelsign", "HOTEL", (-17, 20.8, 4.2), w=4.2, h=1.1, post=False)
house(18, 28, w=9, d=6, h=6, wall=(0.88, 0.82, 0.7), roof=(0.45, 0.35, 0.35), name="h2")
house(32, 30, w=8, d=6, h=5, wall=(0.9, 0.86, 0.8), roof=(0.4, 0.42, 0.5), name="h3")
house(-34, 30, w=8, d=6, h=5, wall=(0.85, 0.8, 0.72), roof=(0.45, 0.35, 0.35), name="h4")
trees([(-26, 14, 1.3), (27, 14, 1.4), (-40, 12, 1.5), (42, 16, 1.4), (-12, 40, 1.4), (14, 42, 1.4)])

# ---- cast
lus = person("lus", col((0.15, 0.15, 0.18), 0.7), col((0.12, 0.12, 0.15), 0.7), hat="top", hat_col=(0.08, 0.08, 0.1), moustache=True)
poi = person("poi", SHIRT_GREEN, PANTS_BROWN, hat="cap", hat_col=(0.45, 0.32, 0.2))
d1 = person("d1", SHIRT_RED, PANTS_DARK, hat="slouch", hat_col=(0.4, 0.3, 0.2))
d2 = person("d2", SHIRT_BLUE, PANTS_KHAKI, hat="beanie", hat_col=(0.55, 0.2, 0.2))
CAST = {"lus": lus, "poi": poi, "d1": d1, "d2": d2}

van = car("getaway", (0.12, 0.12, 0.16))
for _sy in (-0.96, 0.96): cube((1.5, 0.05, 0.55), (-0.3, _sy, 1.8), col((0.6, 0.8, 0.95), 0.1), van)
bag = empty("bag", HIDE); _sack = col((0.62, 0.45, 0.25), 0.9)
sph(0.5, (0, 0, 0.5), _sack, bag, scale=(1, 0.8, 0.95), seg=16); cone(0.3, 0.12, 0.35, (0, 0, 1.15), _sack, bag, v=12); sph(0.14, (0, 0, 1.38), _sack, bag, scale=(1.6, 1, 0.6), seg=10)
text("$", (0, -0.38, 0.28), 0.6, col((0.95, 0.85, 0.3), 0.5), parent=bag)

SHOTS = {
 "tower_hook":   ((0, -14, 9), (0, 60, 12), (0, -4, 10), (0, 60, 13)),
 "tower_wide":   ((-34, -6, 6), (-6, 50, 12), (-30, -2, 6), (-4, 50, 12)),
 "tower_low":    ((10, -6, 5), (0, 60, 13), (6, 2, 6), (0, 60, 14)),
 "lustig_close": ((-1.2, -6.6, 2.8), (0, 0, 0.7), (-0.4, -5.6, 2.8), (0, 0, 0.8)),
 "lustig_med":   ((2.6, -9.5, 3.4), (0, 0, 0.7), (1.4, -8.5, 3.3), (0, 0, 0.8)),
 "dealers":      ((0, -15, 4.0), (0, 0, 0.5), (0, -13.4, 3.8), (0, 0, 0.6)),
 "two":          ((0, -8.5, 3.0), (0, 0, 0.7), (0, -7.5, 2.9), (0, 0, 0.8)),
 "pay":          ((-2.5, -7.0, 3.0), (0, 0, 0.7), (-1.2, -6.2, 2.9), (0, 0, 0.7)),
 "road":         ((-3, -17, 3.2), (3, -4, 1.4), (4, -17, 3.2), (6, -4, 1.4)),
 "poisson_close": ((1.3, -6.0, 2.9), (0, 0, 0.7), (0.5, -5.2, 2.9), (0, 0, 0.8)),
 "tower_still":  ((12, -16, 5), (0, 60, 11), (7, -8, 6), (0, 60, 12)),
 "away":         ((0, -10, 4.0), (0, 10, 1.6), (0, -9, 4.0), (0, 16, 1.6)),
 "poisson_med":  ((-3.0, -9.0, 3.5), (0, 0, 0.5), (-2.0, -8.0, 3.4), (0, 0, 0.6)),
 "poisson_q":    ((0, -6.8, 3.0), (0, 0, 0.7), (0, -5.6, 3.0), (0, 0, 0.8)),
 "options":      ((0, -7.6, 3.2), (0, 0, 0.7), (0, -6.6, 3.2), (0, 0, 0.8)),
}
POS = {   # shot -> {who: (x, y, facing)}
 "lustig_close": {"lus": (0, 0, "-y")},
 "lustig_med":   {"lus": (0, 0, "-y")},
 "dealers":      {"lus": (-3.75, 0, "-y"), "d1": (-1.25, 0, "-y"), "d2": (1.25, 0, "-y"), "poi": (3.75, 0, "-y")},
 "two":          {"lus": (-1.6, 0, "-y"), "poi": (1.6, 0, "-y")},
 "pay":          {"lus": (-1.7, 0, "-y"), "poi": (1.7, 0, "-y")},
 "poisson_close": {"poi": (0, 0, "-y")}, "poisson_med": {"poi": (0, 0, "-y")}, "poisson_q": {"poi": (0, 0, "-y")}, "options": {"poi": (0, 0, "-y")},
}

for i, s in each_scene():
    sh = s["shot"]; pose = s.get("pose", "stand"); shot(sh, SHOTS)
    lens(18 if sh == "tower_wide" else 26)
    pl = POS.get(sh, {})
    for nm, p in CAST.items():
        if nm in pl:
            x, y, f = pl[nm]; ps = pose
            if sh == "dealers": ps = pose if nm == "lus" else ("think" if nm == "poi" else "stand")
            if sh == "two": ps = "point" if nm == "lus" else "stand"
            if sh == "pay": ps = "hold"
            put_person(p, (x, y), f, ps)
        else: hide(p)
    # props
    if sh == "pay": move(bag, S.f0, S.f1, (0.7, -0.9, 0.9), (-0.7, -0.9, 0.9))
    else: place(bag, S.f0, HIDE); place(bag, S.f1, HIDE)
    if sh == "road": move(van, S.f0, S.f1, (-0.5, -5.2, 0), (9.5, -5.2, 0))
    elif sh == "away": move(van, S.f0, S.f1, (0, -2, 0), (0, 36, 0), R(90))
    else: place(van, S.f0, HIDE); place(van, S.f1, HIDE)
finish(linear=("getaway", "lus", "poi", "d1", "d2", "bag"))
