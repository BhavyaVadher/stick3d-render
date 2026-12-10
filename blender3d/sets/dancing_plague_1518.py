"""Set for 'The Dancing Plague of 1518' (Strasbourg): cobbled square, half-timbered houses, red cathedral spire, dancers, council officials, signs.
Scene fields: shot. Shots: hook crowd town empire tired shrug saint kept alarm doctors council plan question options."""
import os, sys; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from kit3d import *

world(sky=(0.62, 0.78, 0.95), strength=0.9, sun=3.0, sun_rot=(50, 0, -25))
ground((0.58, 0.53, 0.47), bump=0.3)
hills(rgb=(0.42, 0.52, 0.34))

# ---- town: back row of houses, side houses, cathedral
rnd = random.Random(11)
WALLS = [(0.93, 0.86, 0.72), (0.85, 0.78, 0.66), (0.9, 0.82, 0.8), (0.8, 0.84, 0.78)]
ROOFS = [(0.62, 0.25, 0.2), (0.5, 0.3, 0.22), (0.7, 0.35, 0.2)]
hx = -26
k = 0
while hx < 27:
    house(hx, 17 + (k % 2) * 3, w=7.0, d=5.0, h=4.6, wall=WALLS[k % 4], roof=ROOFS[k % 3], name="h%d" % k)
    hx += 8.4; k += 1
for sx_, sy_, rz_ in ((-17, 4, R(-90)), (17, 4, R(90))):
    house(sx_, sy_, w=6.0, d=5.0, h=4.2, wall=WALLS[1], roof=ROOFS[0], rz=rz_, name="side%d" % sx_)
SAND = col((0.66, 0.4, 0.34), 0.9); SAND2 = col((0.6, 0.35, 0.3), 0.9)
cat = empty("cathedral", (-6, 110, 0))
cube((30, 14, 22), (0, 0, 11), SAND, cat)                       # long nave
cube((7, 7, 40), (-9, -2, 20), SAND2, cat); cone(5.2, 0.0, 22, (-9, -2, 51), SAND2, cat, v=4, rot=(0, 0, R(45)))   # tall tower + spire
cone(15, 0.0, 9, (3, 0, 26), col((0.45, 0.3, 0.28), 0.9), cat, v=4, rot=(0, 0, R(45)))                            # nave roof
# fountain
stone = col((0.62, 0.62, 0.64), 0.7)
fountain = empty("fountain", (9.5, 9, 0))
cyl(1.8, 0.7, (0, 0, 0.35), stone, fountain, v=24); cyl(1.45, 0.1, (0, 0, 0.72), col((0.35, 0.6, 0.8), 0.15), fountain, v=24); cyl(0.3, 2.2, (0, 0, 1.1), stone, fountain, v=12)
# signs
sgn_town = sign("sgn_town", "STRASBOURG", (0, 7, 0), w=5.4, h=1.2)
sgn_vitus = sign("sgn_vitus", "SAINT VITUS", (0, 3, 0), w=5.0, h=1.2, board=(0.85, 0.75, 0.5))
# 3D question / idea marks
glow = col((0.95, 0.45, 0.05), 0.4, emit=0.8)
qm = text("?", (3.9, 3, 0.9), 3.4, glow); qm.visible_shadow = False; show(qm, 1, False)
em = text("!", (0, 3.6, 3.7), 2.6, glow); em.visible_shadow = False; show(em, 1, False)

# ---- cast
woman = person("woman", SHIRT_RED, PANTS_BROWN, hair=(0.35, 0.2, 0.1), bun=True, dress=True)
d1 = person("d1", SHIRT_BLUE, PANTS_DARK, hat="straw", moustache=True)
d2 = person("d2", SHIRT_GREEN, PANTS_BROWN, hat="beanie", hat_col=(0.6, 0.3, 0.25))
d3 = person("d3", SHIRT_WHITE, PANTS_DARK, hair=(0.85, 0.7, 0.3), dress=True)
d4 = person("d4", col((0.8, 0.6, 0.2), 0.8), PANTS_DARK, hair=(0.1, 0.08, 0.06))
d5 = person("d5", col((0.55, 0.3, 0.55), 0.8), PANTS_BROWN, hair=(0.5, 0.25, 0.1), bun=True, dress=True)
o1 = person("o1", NAVY, PANTS_DARK, hat="top", hat_col=(0.1, 0.1, 0.12), moustache=True)
o2 = person("o2", col((0.45, 0.15, 0.2), 0.8), PANTS_DARK, hat="top", hat_col=(0.15, 0.1, 0.1))
DANCERS = [woman, d1, d2, d3, d4, d5]
ALL = DANCERS + [o1, o2]
BYNAME = {p["name"]: p for p in ALL}

def dance(p, xy, face="-y", amp=0.28, tired=False):
    r = p["root"]; r.scale = (1, 1, 1); key(r, S.f0, "scale")
    base = FACE[face]; steps = max(4, S.n // 5)
    ph = sum(map(ord, p["name"])) % 2
    for j in range(steps + 1):
        f = S.f0 + int(j * (S.n - 1) / steps); up = (j + ph) % 2
        place(r, f, (xy[0], xy[1], amp * up), base + (0.4 if up else -0.4))
        pose_at(p, f, ("sad" if up else "hold") if tired else ("cheer" if up else "wave"))

SHOTS = {
 "hook":     ((0.6, -6.2, 2.2), (0, 0, 1.6), (0.2, -5.4, 2.2), (0, 0, 1.6)),
 "crowd":    ((-1.0, -12.5, 3.0), (0, 2, 1.4), (1.0, -11.2, 3.0), (0, 2, 1.4)),
 "town":     ((-3.0, -12.0, 3.0), (0, 8, 1.8), (2.0, -11.0, 3.0), (0, 8, 1.8)),
 "empire":   ((-6, -12.0, 2.2), (-5, 110, 22), (-6, -11.0, 2.4), (-5, 110, 23)),
 "tired":    ((0, -9.0, 2.0), (0, 0, 0.9), (0, -8.2, 2.0), (0, 0, 0.9)),
 "shrug":    ((0, -8.6, 2.2), (0, 1.5, 1.0), (0, -7.8, 2.2), (0, 1.5, 1.0)),
 "saint":    ((-1.5, -8.8, 2.2), (0, 3, 1.0), (1.0, -8.2, 2.2), (0, 3, 1.0)),
 "kept":     ((-7.5, -8.0, 2.4), (0.5, 3, 1.0), (-6.0, -8.5, 2.4), (1.0, 3, 1.0)),
 "alarm":    ((0.8, -9.2, 2.2), (0, 1, 1.1), (-0.6, -8.4, 2.2), (0, 1, 1.1)),
 "doctors":  ((-0.8, -8.0, 2.0), (0, 0, 0.9), (0.6, -7.4, 2.0), (0, 0, 0.9)),
 "council":  ((1.0, -9.5, 2.2), (0, 0, 1.0), (-0.6, -8.7, 2.2), (0, 0, 1.0)),
 "plan":     ((0, -8.2, 2.4), (0, 0, 1.5), (0, -7.4, 2.4), (0, 0, 1.5)),
 "question": ((0, -9.0, 2.2), (0.4, 0, 1.0), (0, -8.2, 2.2), (0.4, 0, 1.0)),
 "options":  ((0.5, -15.0, 2.2), (0.4, 0, 4.4), (-0.3, -14.2, 2.2), (0.4, 0, 4.4)),
}
def park(o, loc=HIDE): place(o, S.f0, loc, 0); place(o, S.f1, loc, 0)

for i, s in each_scene():
    sh = s["shot"]; shot(sh, SHOTS)
    D = {}   # name -> (xy, face, kind, pose)
    if sh == "hook":
        D = {"woman": ((0, 0), "-y", "dance", 0.3), "d1": ((-3.3, 3.0), "-y", "dance", 0.2), "d2": ((3.4, 3.4), "-y", "dance", 0.2)}
    if sh == "crowd":
        D = {"woman": ((0, 0), "-y", "dance", 0.3), "d1": ((-2.8, 0.8), "-y", "dance", 0.3), "d2": ((2.8, 0.8), "-y", "dance", 0.3),
             "d3": ((-5.6, 3.4), "-y", "dance", 0.3), "d4": ((0.2, 3.6), "-y", "dance", 0.3), "d5": ((5.6, 3.4), "-y", "dance", 0.3)}
    if sh == "town":
        D = {"woman": ((-5.2, 2.0), "-y", "dance", 0.25), "d1": ((5.2, 2.0), "-y", "dance", 0.25), "d4": ((8.6, 4.5), "-y", "dance", 0.25)}
    if sh == "empire":
        D = {"d3": ((-3.0, 0), "-y", "dance", 0.25), "d2": ((3.0, 1.0), "-y", "dance", 0.25)}
    if sh == "tired":
        D = {"woman": ((0, 0), "-y", "dance", 0.12, True), "d1": ((-2.9, 0.4), "-y", "dance", 0.1, True), "d5": ((2.9, 0.4), "-y", "dance", 0.1, True)}
    if sh == "shrug":
        D = {"o1": ((-1.6, 0), "+x-y", "pose", "think"), "o2": ((1.6, 0), "-x-y", "pose", "no"), "woman": ((0, 4.5), "-y", "dance", 0.3)}
    if sh == "saint":
        D = {"o1": ((-3.0, 0), "+x-y", "pose", "point"), "d2": ((3.3, 2.0), "-y", "dance", 0.25)}
    if sh == "kept":
        D = {"woman": ((-2.4, 1.0), "-y", "dance", 0.3), "d1": ((0.6, 3.6), "-y", "dance", 0.3), "d2": ((3.4, 1.0), "-y", "dance", 0.3),
             "d3": ((6.2, 3.6), "-y", "dance", 0.3), "d4": ((-5.2, 3.6), "-y", "dance", 0.3), "d5": ((9.0, 1.0), "-y", "dance", 0.3)}
    if sh == "alarm":
        D = {"o1": ((-1.7, 0), "+x-y", "pose", "scared"), "o2": ((1.7, 0), "-x-y", "pose", "shock"), "woman": ((-5.2, 6.5), "-y", "dance", 0.25), "d1": ((0, 7.5), "-y", "dance", 0.25), "d2": ((5.2, 6.5), "-y", "dance", 0.25)}
    if sh == "doctors":
        D = {"d4": ((-1.7, 0), "+x-y", "pose", "hold"), "o2": ((1.7, 0), "-x-y", "pose", "think")}
    if sh == "council":
        D = {"o1": ((-1.7, 0), "+x-y", "pose", "think"), "o2": ((1.7, 0), "-x-y", "pose", "point"), "woman": ((-6.0, 7.5), "-y", "dance", 0.2), "d1": ((6.0, 7.5), "-y", "dance", 0.2)}
    if sh == "plan":
        D = {"o1": ((-1.7, 0), "+x-y", "pose", "cheer"), "o2": ((1.7, 0), "-x-y", "pose", "wave")}
    if sh in ("question", "options"):
        D = {"o1": ((-1.7, 0), "+x-y", "pose", "think"), "o2": ((1.7, 0), "-x-y", "pose", "shock")}
    for name, p in BYNAME.items():
        if name in D:
            v = D[name]
            if v[2] == "dance": dance(p, v[0], v[1], v[3], tired=(len(v) > 4))
            else: put_person(p, v[0], v[1], v[3])
        else: hide(p)
    showg(sgn_town, S.f0, sh == "town"); showg(sgn_vitus, S.f0, sh == "saint")
    show(em, S.f0, sh == "plan"); show(qm, S.f0, sh in ("question", "options"))
finish(linear=("woman", "d1", "d2", "d3", "d4", "d5", "o1", "o2"))
