"""Set for 'Stone of Destiny 1950': abbey interior with coronation chair, street + abbey front, stonemason workshop, neutral field.
Scene fields: shot, loc (abbey|street|work|field), lay (hook|walk|none|four|sneak|lift|crack|car|police|mason|empty|found|think),
stone (floor|chair|crack|bench|pedestal|none). Shots: hook street chair four sneak lift crack car police bench empty found q opts."""
import os, sys; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from kit3d import *

world(sky=(0.62, 0.72, 0.9), strength=0.9, sun=3.0)
ground((0.4, 0.58, 0.3), bump=0.2)
OX = {"abbey": 0, "street": 100, "work": 200, "field": 300}
grey, dgrey, wood, sand = col((0.5, 0.49, 0.5), 0.9), col((0.45, 0.44, 0.43), 0.9), col((0.45, 0.3, 0.18), 0.8), col((0.8, 0.66, 0.46), 0.95)
glass = col((0.55, 0.72, 0.9), 0.2); asph = col((0.3, 0.3, 0.32), 0.95); cream = col((0.76, 0.68, 0.52), 0.9)

def room(ox, w=20, d0=-16, d1=18, h=12, floor=grey, wall=cream):
    cube((2 * w, d1 - d0, 0.1), (ox, (d0 + d1) / 2, 0.0), floor)
    cube((2 * w, 0.6, h), (ox, d1, h / 2), wall)
    for s_ in (-1, 1): cube((0.6, d1 - d0, h), (ox + s_ * w, (d0 + d1) / 2, h / 2), wall)

# ---- 1. abbey interior (x=0): stone floor, walls, arched windows, pillars, coronation chair
room(0)
for x in (-12, -4, 4, 12):
    cube((2.4, 0.3, 5.5), (x, 17.55, 6.0), glass); sph(1.2, (x, 17.55, 8.75), glass, scale=(1, 0.2, 1))
for x in (-14, 14):
    for y in (4, 12): cyl(1.0, 11.5, (x, y, 5.75), dgrey)
cube((6, 4, 0.12), (0, 12, 0.07), col((0.55, 0.15, 0.18), 0.95))      # red carpet square
cx, cy = 0, 13
for dx in (-1.5, 1.5):
    for dy in (-0.9, 0.9): cube((0.3, 0.3, 2.6), (cx + dx, cy + dy, 1.3), wood)
cube((3.6, 2.2, 0.3), (cx, cy, 2.75), wood); cube((3.6, 0.35, 4.0), (cx, cy + 1.0, 4.6), wood)
for dx in (-1.7, 1.7): cube((0.3, 2.2, 0.9), (cx + dx, cy, 3.4), wood)
# ---- 2. street (x=100): road, pavement, abbey front with towers
ox = 100
cube((90, 14, 0.1), (ox, -6, 0.04), asph); cube((90, 6, 0.3), (ox, 4, 0.15), grey)
cube((26, 4, 14), (ox, 18, 7), sand); prism("gable", 26, 4.2, 5, (ox, 18, 14), col((0.4, 0.42, 0.5), 0.8))
for s_ in (-1, 1):
    cube((6, 6, 22), (ox + s_ * 16, 18, 11), sand); prism("tw", 6.6, 6.6, 5, (ox + s_ * 16, 18, 22), col((0.4, 0.42, 0.5), 0.8))
    cube((1.4, 0.3, 4.5), (ox + s_ * 16, 14.85, 15), glass)
cube((3.4, 0.4, 5.5), (ox, 15.85, 2.75), col((0.35, 0.22, 0.12), 0.8)); sph(1.7, (ox, 15.85, 5.5), col((0.35, 0.22, 0.12), 0.8), scale=(1, 0.12, 0.7))
for x in (-9, -4, 4, 9): cube((1.6, 0.3, 4.0), (ox + x, 15.9, 8.5), glass)
for x in (-30, 30): cube((10, 8, 9), (ox + x, 20, 4.5), col((0.8, 0.6, 0.5), 0.9))
# ---- 3. stonemason workshop (x=200)
ox = 200
room(ox, w=14, d0=-16, d1=10, h=9, floor=col((0.5, 0.42, 0.34), 0.95), wall=col((0.72, 0.66, 0.58), 0.9))
cube((7, 2.4, 0.3), (ox, 5, 2.4), wood)
for dx in (-3, 3):
    for dy in (-0.9, 0.9): cube((0.3, 0.3, 2.3), (ox + dx, 5 + dy, 1.15), wood)
cube((3, 0.3, 3.2), (ox + 9, 9.6, 3.2), glass); cube((4, 0.3, 3.2), (ox - 2, 9.6, 5.2), glass); cube((5, 0.3, 0.3), (ox - 2, 9.55, 3.4), wood)
for dx, c in ((-5, (0.55, 0.55, 0.57)), (5.2, (0.6, 0.5, 0.4))): cube((1.4, 1.2, 1.5), (ox + dx, 8, 0.75), col(c, 0.9))
# ---- 4. neutral field (x=300): grass + pedestal with ? sign (does not show where the stone was found)
ox = 300
cyl(2.4, 1.6, (ox, 6, 0.8), grey, v=24)
text("?", (ox, 5.4, 4.6), 3.6, col((0.85, 0.2, 0.15), 0.5, emit=0.6))
trees([(ox - 40, 70, 1.6), (ox + 45, 80, 1.7)])

# ---- the stone: whole block (+ the two halves for the crack)
def block(name, size, loc, parent=None):
    o = cube(size, loc, bumpy(mat(name, (0.6, 0.48, 0.33), 0.95), 8, 0.4), parent); return o
stone = empty("stone", HIDE); block("sw", (1.8, 1.1, 0.8), (0, 0, 0.4), stone)
for s_ in (-1, 1): torus(0.13, 0.03, (s_ * 0.93, 0, 0.45), col((0.2, 0.2, 0.22), 0.4, metal=0.5), stone, rot=(0, R(90), 0))
halfA = empty("halfA", HIDE); block("ha", (0.86, 1.1, 0.8), (-0.45, 0, 0.4), halfA)
halfB = empty("halfB", HIDE); block("hb", (0.86, 1.1, 0.8), (0.45, 0, 0.4), halfB)

# ---- cast
mk = lambda *a, **k: person(*a, **k)
ian = mk("ian", SHIRT_BLUE, PANTS_DARK, hair=(0.3, 0.18, 0.1))
gav = mk("gav", SHIRT_RED, PANTS_BROWN, hat="beanie", hat_col=(0.2, 0.3, 0.2))
kay = mk("kay", col((0.3, 0.55, 0.35), 0.8), PANTS_DARK, hair=(0.4, 0.22, 0.1), bun=True, dress=True)
alan = mk("alan", SHIRT_WHITE, PANTS_KHAKI, hair=(0.1, 0.1, 0.12), moustache=True)
cop1 = mk("cop1", NAVY, NAVY, hat="cap", hat_col=(0.12, 0.16, 0.3))
cop2 = mk("cop2", NAVY, NAVY, hat="cap", hat_col=(0.12, 0.16, 0.3), moustache=True)
mason = mk("mason", col((0.55, 0.5, 0.45), 0.8), PANTS_BROWN, hair=(0.75, 0.75, 0.78), moustache=True)
lorry = car("lorry", (0.25, 0.45, 0.6))
PEOPLE = [ian, gav, kay, alan, cop1, cop2, mason]

def sh(loc, p0, t0, p1, t1):
    o = OX[loc]; return ((p0[0] + o, p0[1], p0[2]), (t0[0] + o, t0[1], t0[2]), (p1[0] + o, p1[1], p1[2]), (t1[0] + o, t1[1], t1[2]))
SHOTS = {
 "hook":   sh("abbey", (0, -1.2, 1.9), (0, 4.0, 0.3), (0.5, -0.6, 1.9), (0, 4.0, 0.3)),
 "street": sh("street", (-1, -9, 2.6), (0, 2, 1.0), (0.5, -8, 2.6), (0, 2, 1.0)),
 "chair":  sh("abbey", (0.8, 5.0, 1.7), (0, 13, 0.9), (-0.5, 5.8, 1.7), (0, 13, 0.9)),
 "four":   sh("street", (0, -10, 2.8), (0, 2, 0.8), (0, -9, 2.8), (0, 2, 0.8)),
 "sneak":  sh("abbey", (0, -4.5, 2.6), (0, 9, 1.0), (0, -3.5, 2.6), (0, 9, 1.0)),
 "lift":   sh("abbey", (0, -4.0, 2.4), (0, 4.5, 0.6), (0, -3.2, 2.4), (0, 4.5, 0.6)),
 "crack":  sh("abbey", (0, -4.0, 2.4), (0, 4.5, 0.6), (0, -3.2, 2.4), (0, 4.5, 0.6)),
 "car":    sh("street", (0, -12, 2.6), (0, -4, 0.9), (0, -11, 2.6), (0, -4, 0.9)),
 "police": sh("street", (0, -7.5, 2.6), (0, 1.5, 1.0), (0, -6.5, 2.6), (0, 1.5, 1.0)),
 "bench":  sh("work", (-1.5, -3.5, 3.4), (-1.5, 5, 1.2), (-1.5, -2.5, 3.3), (-1.5, 5, 1.2)),
 "empty":  sh("abbey", (0, -3.5, 2.8), (0, 9, 1.4), (0, -2.5, 2.8), (0, 9, 1.4)),
 "found":  sh("abbey", (0, -3.5, 2.8), (0, 9, 1.2), (0, -2.5, 2.8), (0, 9, 1.2)),
 "q":      sh("field", (0, -5.5, 2.6), (0, 4, 0.6), (0, -4.8, 2.6), (0, 4, 0.6)),
 "opts":   sh("field", (-0.5, -5.0, 2.7), (0, 4, 0.5), (0.5, -4.4, 2.7), (0, 4, 0.5)),
}
D = lambda ox, lst: [(p, (x + ox, y), f, ps) for p, (x, y), f, ps in lst]
def layout(lay, loc):
    o = OX[loc]
    L = {
     "hook":   [(ian, (-2.1, 6.3), "-y", "hold"), (gav, (2.1, 6.3), "-y", "cheer")],
     "walk":   [(ian, (-2.6, 4), "-y", "stand"), (gav, (0, 4.8), "-y", "stand"), (kay, (2.6, 4), "-y", "stand")],
     "four":   [(ian, (-3.75, 3), "-y", "wave"), (gav, (-1.25, 3), "-y", "point"), (kay, (1.25, 3), "-y", "cheer"), (alan, (3.75, 3), "-y", "brave")],
     "sneak":  [(ian, (-2.4, 2), "+y", "scared"), (gav, (2.4, 2), "+y", "scared")],
     "lift":   [(ian, (-2.5, 4.5), "-y", "shock"), (gav, (2.5, 4.5), "-y", "hold")],
     "crack":  [(ian, (-3.0, 4.5), "-y", "shock"), (gav, (3.0, 4.5), "-y", "scared")],
     "police": [(cop1, (-2.4, 1.5), "-y", "point"), (cop2, (2.4, 1.5), "-y", "think")],
     "mason":  [(mason, (-5.6, 5.0), "-y", "hold")],
     "empty":  [(cop1, (-3.0, 7.5), "-y", "think")],
     "found":  [(cop1, (-3.0, 6.5), "-y", "shock"), (cop2, (3.0, 6.5), "-y", "point")],
     "think":  [(ian, (-3.4, 2.5), "-y", "think"), (kay, (3.4, 2.5), "-y", "shock")],
    }.get(lay, [])
    return D(o, L)

for i, s in each_scene():
    shot(s["shot"], SHOTS)
    loc = s["loc"]; ox = OX[loc]; lay = s.get("lay", "none")
    lst = layout(lay, loc); used = [p for p, *_ in lst]
    for p in PEOPLE:
        if p not in used: hide(p)
    for p, xy, f_, ps in lst:
        if lay == "walk": put_person(p, xy, f_, ps, walk_to=(xy[0], xy[1] - 2.5))
        elif lay == "sneak": put_person(p, xy, f_, ps, walk_to=(xy[0] * 0.8, xy[1] + 4))
        else: put_person(p, xy, f_, ps)
    # crack: pose change mid-scene
    # stone state
    st = s.get("stone", "none")
    hide(stone, halfA, halfB)
    if st == "floor":    place(stone, S.f0, (ox, 4.5 if lay != "hook" else 3.8, 0.1), R(8)); place(stone, S.f1, (ox, 4.5 if lay != "hook" else 3.8, 0.1), R(8))
    elif st == "chair":  place(stone, S.f0, (ox, 13, 0.1), 0); place(stone, S.f1, (ox, 13, 0.1), 0)
    elif st == "bench":  place(stone, S.f0, (ox, 5, 2.55), R(5)); place(stone, S.f1, (ox, 5, 2.55), R(5))
    elif st == "pedestal": place(stone, S.f0, (ox, 6, 1.6), 0); place(stone, S.f1, (ox, 6, 1.6), 0)
    elif st == "crack":
        c = S.at(0.3)
        place(stone, S.f0, (ox, 4.5, 0.1), 0); place(stone, c - 1, (ox, 4.5, 0.1), 0); place(stone, c, HIDE, 0); place(stone, S.f1, HIDE, 0)
        place(halfA, S.f0, HIDE, 0); place(halfA, c - 1, HIDE, 0); place(halfA, c, (ox - 0.2, 4.5, 0.1), R(6)); place(halfA, S.f1, (ox - 0.9, 4.4, 0.1), R(14))
        place(halfB, S.f0, HIDE, 0); place(halfB, c - 1, HIDE, 0); place(halfB, c, (ox + 0.2, 4.5, 0.1), R(-6)); place(halfB, S.f1, (ox + 0.9, 4.4, 0.1), R(-14))
    # lorry
    if lay == "car": move(lorry, S.f0, S.f1, (ox - 5, -4, 0), (ox + 5, -4, 0))
    else: hide(lorry)
    # question mark on field pedestal
    if loc == "field": pass
finish(linear=("lorry", "ian", "gav", "kay", "alan", "stone", "half"))
