"""Set for 'The Mona Lisa theft (1911)': museum gallery with a wall of framed pictures, the gold-framed portrait, an empty patch with four pegs,
a plain attic room (calendar years + trunk), a thief, a painter, police and visitors. No violence.
Scene fields: shot. Shots: hook louvre lift exit painter empty police crowd calendar trunk clueless question options."""
import os, sys; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from kit3d import *

world(sky=(0.7, 0.78, 0.9), strength=0.9, sun=2.6, sun_rot=(52, 0, -20))
ground((0.52, 0.36, 0.22), bump=0.12)   # wooden floor everywhere

WALL = col((0.82, 0.76, 0.64), 0.9); BAND = col((0.45, 0.2, 0.2), 0.8); TRIM = col((0.95, 0.9, 0.8), 0.7)
GOLD = col((0.88, 0.68, 0.16), 0.35, metal=0.4)

# ---- room 1: the gallery (x = 0)
cube((60, 1.0, 15), (0, 10.7, 7.5), WALL)
cube((60, 1.02, 1.6), (0, 10.7, 0.8), BAND)                     # dado band
cube((1.0, 30, 15), (-26, 0, 7.5), WALL); cube((1.0, 30, 15), (26, 0, 7.5), WALL)
cube((60, 1.05, 0.25), (0, 10.7, 1.7), TRIM)
sign("sgn_louvre", "LOUVRE", (0, 10.1, 7.0), w=7.0, h=1.5, board=(0.15, 0.2, 0.35), ink=(0.95, 0.85, 0.5), post=False)
PANELS = [(-8.5, (0.3, 0.45, 0.35)), (8.5, (0.55, 0.35, 0.25)), (-15, (0.3, 0.35, 0.55)), (15, (0.5, 0.45, 0.25)), (-21.5, (0.45, 0.3, 0.4)), (21.5, (0.3, 0.5, 0.5))]
for px, pc in PANELS:
    cube((2.6, 0.12, 3.4), (px, 10.1, 4.4), col((0.28, 0.18, 0.1), 0.8)); cube((2.2, 0.14, 3.0), (px, 10.08, 4.4), col(pc, 0.8))
    sph(0.5, (px, 10.0, 4.8), col((0.9, 0.78, 0.6), 0.7), scale=(1, 0.3, 1.2)); cube((1.7, 0.16, 1.0), (px, 10.0, 3.6), col((0.15, 0.12, 0.1), 0.8))
# the empty spot: lighter patch + four pegs (visible once the portrait is gone)
cube((2.3, 0.02, 3.1), (0, 10.19, 4.4), col((0.93, 0.89, 0.8), 0.95))
for dx in (-0.95, 0.95):
    for dz in (-1.2, 1.2): cyl(0.07, 0.4, (dx, 10.0, 4.4 + dz), col((0.3, 0.3, 0.32), 0.5, metal=0.6), rot=(R(90), 0, 0), v=10)
BENCH = col((0.35, 0.22, 0.14), 0.8)
for bx in (-11, 11): cube((3.4, 1.0, 0.5), (bx, 6.5, 0.6), BENCH); cube((3.4, 0.9, 0.3), (bx, 6.5, 0.25), BENCH)

def portrait(name, s):
    r = empty(name, HIDE); r.scale = (s, s, s)
    for (sx, sz, px, pz) in ((1.56, 0.22, 0, 1.29), (1.56, 0.22, 0, -1.29), (0.22, 2.8, -0.89, 0), (0.22, 2.8, 0.89, 0)): cube((sx, 0.14, sz), (px, 0, pz), GOLD, r)
    cube((1.7, 0.05, 2.5), (0, 0.0, 0), col((0.4, 0.32, 0.15), 0.8), r)
    cube((1.7, 0.05, 0.95), (0, -0.01, 0.78), col((0.5, 0.6, 0.45), 0.9), r)                       # distant landscape
    cube((1.5, 0.05, 1.1), (0, -0.02, -0.75), col((0.13, 0.1, 0.07), 0.8), r)                      # dark dress
    sph(0.62, (0, -0.02, 0.38), col((0.1, 0.07, 0.05), 0.8), r, scale=(1, 0.1, 1.25))              # hair
    sph(0.42, (0, -0.04, 0.34), col((0.86, 0.7, 0.45), 0.6), r, scale=(1, 0.15, 1.2))              # face (looks at the viewer = -y)
    for dx in (-0.14, 0.14): sph(0.05, (dx, -0.08, 0.42), INK, r, seg=10)
    return r
P_WALL = portrait("p_wall", 1.0); P_HAND = portrait("p_hand", 0.55)

# ---- room 2: plain attic (x = 60): calendar board + trunk
cube((30, 1.0, 15), (60, 10.7, 7.5), col((0.55, 0.45, 0.4), 0.95)); cube((1.0, 30, 15), (46, 0, 7.5), col((0.5, 0.4, 0.36), 0.95)); cube((1.0, 30, 15), (74, 0, 7.5), col((0.5, 0.4, 0.36), 0.95))
board = empty("board", (57, 10.1, 4.6)); cube((5.2, 0.15, 3.8), (0, 0, 0), col((0.95, 0.93, 0.86), 0.8), board); cube((5.2, 0.16, 0.9), (0, -0.01, 1.45), col((0.7, 0.2, 0.2), 0.7), board)
YEARS = [text(y_, (57, 9.95, 3.5), 1.7, col((0.1, 0.1, 0.12), 0.5)) for y_ in ("1911", "1912", "1913")]
trunk = empty("trunk", (66.8, 5.5, 0)); BR = col((0.42, 0.26, 0.14), 0.7)
cube((3.4, 2.0, 1.4), (0, 0, 0.7), BR, trunk); cube((2.9, 1.5, 0.05), (0, 0, 1.43), col((0.12, 0.08, 0.06), 0.9), trunk)
for rx, ry, rw, rd in ((0, -0.9, 3.4, 0.2), (0, 0.9, 3.4, 0.2), (-1.6, 0, 0.2, 2.0), (1.6, 0, 0.2, 2.0)): cube((rw, rd, 0.2), (rx, ry, 1.5), col((0.3, 0.3, 0.32), 0.4, metal=0.5), trunk)
for dx in (-1.1, 1.1): cube((0.18, 2.12, 1.45), (dx, 0, 0.72), col((0.3, 0.3, 0.32), 0.4, metal=0.5), trunk)
cube((3.4, 0.12, 2.1), (0, 1.4, 2.4), BR, trunk, rot=(R(-20), 0, 0))                                      # open lid at the back

# glowing "?"
glow = col((0.95, 0.45, 0.05), 0.4, emit=0.8)
qm = text("?", (1.6, 2.4, 1.0), 2.8, glow); qm.visible_shadow = False; show(qm, 1, False)

# ---- cast
thief = person("thief", col((0.35, 0.4, 0.5), 0.8), PANTS_DARK, hat="beanie", hat_col=(0.3, 0.3, 0.33), moustache=True)
painter = person("painter", col((0.65, 0.3, 0.25), 0.8), PANTS_BROWN, hat="beanie", hat_col=(0.55, 0.15, 0.2))
cop1 = person("cop1", NAVY, PANTS_DARK, hat="cap", hat_col=(0.12, 0.17, 0.3), moustache=True)
cop2 = person("cop2", NAVY, PANTS_DARK, hat="cap", hat_col=(0.12, 0.17, 0.3))
v1 = person("v1", SHIRT_GREEN, PANTS_BROWN, hat="straw")
v2 = person("v2", col((0.75, 0.55, 0.2), 0.8), PANTS_DARK, hair=(0.3, 0.18, 0.1), bun=True, dress=True)
v3 = person("v3", SHIRT_RED, PANTS_DARK, hat="top", hat_col=(0.1, 0.1, 0.12), moustache=True)
ALL = {"thief": thief, "painter": painter, "cop1": cop1, "cop2": cop2, "v1": v1, "v2": v2, "v3": v3}

SHOTS = {
 "hook":     ((0.5, -5.2, 2.4), (0, 0, 1.5), (0.2, -4.6, 2.4), (0, 0, 1.5)),
 "louvre":   ((0, 1.0, 5.5), (0, 10, 5.5), (0, 2.2, 5.4), (0, 10, 5.4)),
 "lift":     ((0.5, 0.0, 3.0), (0.5, 9, 2.4), (0.6, 0.8, 3.0), (0.5, 9, 2.4)),
 "exit":     ((0, -5.5, 2.4), (0, 2, 1.7), (0, -4.8, 2.4), (0, 2, 1.7)),
 "painter":  ((0, -3.5, 2.8), (0, 5, 2.4), (0, -2.8, 2.8), (0, 5, 2.4)),
 "empty":    ((0, -2.0, 3.4), (0, 10, 2.9), (0, -0.8, 3.4), (0, 10, 2.9)),
 "police":   ((-0.4, -1.8, 2.6), (0, 5, 2.1), (0.4, -1.2, 2.6), (0, 5, 2.1)),
 "crowd":    ((0, -2.5, 3.2), (0, 10, 3.6), (0, -1.5, 3.2), (0, 10, 3.6)),
 "calendar": ((57, 0.5, 4.2), (57, 10, 4.2), (57, 2.0, 4.2), (57, 10, 4.2)),
 "trunk":    ((67.7, -3.5, 3.2), (67.7, 5.5, 1.6), (67.9, -2.7, 3.2), (67.7, 5.5, 1.6)),
 "clueless": ((-2.4, -2.6, 2.6), (0, 4, 2.1), (-1.6, -1.8, 2.6), (0, 4, 2.1)),
 "question": ((0.8, -3.3, 2.4), (0.4, 3, 2.2), (0.2, -2.6, 2.4), (0.4, 3, 2.2)),
 "options":  ((0.3, -5.0, 2.4), (0, 3, 1.5), (0, -4.2, 2.4), (0, 3, 1.5)),
}
def park(o): place(o, S.f0, HIDE, 0); place(o, S.f1, HIDE, 0)

for i, s in each_scene():
    sh = s["shot"]; shot(sh, SHOTS)
    D = {}   # name -> (xy, face, pose, walk_to)
    # portrait
    park(P_HAND); park(P_WALL)
    if sh in ("louvre",):
        place(P_WALL, S.f0, (0, 10.0, 4.4), 0); place(P_WALL, S.f1, (0, 10.0, 4.4), 0)
    if sh == "lift":
        place(P_WALL, S.f0, (0, 10.0, 4.4), 0); place(P_WALL, S.at(0.38), (0, 10.0, 4.4), 0); place(P_WALL, S.at(0.39), HIDE, 0); place(P_WALL, S.f1, HIDE, 0)
        place(P_HAND, S.f0, HIDE, 0); place(P_HAND, S.at(0.38), HIDE, 0); place(P_HAND, S.at(0.39), (-0.2, 8.0, 1.6), 0); place(P_HAND, S.f1, (-0.2, 8.0, 1.6), 0)
    if sh == "hook":
        place(P_HAND, S.f0, (0.15, -0.8, 0.85), 0); place(P_HAND, S.f1, (0.15, -0.8, 0.85), 0)
        D = {"thief": ((0, 0), "-y", "hold", None)}
    if sh == "louvre":
        D = {}
    if sh == "lift":
        D = {"thief": ((1.3, 8.5), "-x", "hold", None)}
    if sh == "exit":
        D = {"thief": ((-1.2, 2.0), "+x", "hold", (1.2, 2.0))}
        move(P_HAND, S.f0, S.f1, (-1.2 + 0.1, 1.15, 0.85), (1.2 + 0.1, 1.15, 0.85), 0)
    if sh == "painter":
        D = {"painter": ((-2.0, 4.2), "+x", "stand", (0.8, 4.2))}
    if sh == "empty":
        D = {"painter": ((0, 6.5), "+y", "shock", None)}
    if sh == "police":
        D = {"cop1": ((-1.3, 5.0), "+x-y", "point", None), "cop2": ((1.3, 5.0), "-x-y", "think", None)}
    if sh == "crowd":
        D = {"v1": ((-2.3, 6.2), "+y", "think", None), "v2": ((0, 7.4), "+y", "stand", None), "v3": ((2.3, 6.2), "+y", "think", None)}
    if sh == "trunk":
        place(P_HAND, S.f0, (66.8, 5.2, 1.2), 0); place(P_HAND, S.f1, (66.8, 5.2, 1.2), 0)
        D = {"thief": ((69.8, 3.8), "-x-y", "think", None)}
    if sh == "clueless":
        D = {"cop1": ((-1.3, 4.0), "+x-y", "no", None), "cop2": ((1.3, 4.0), "-x-y", "think", None)}
    if sh == "question":
        D = {"cop1": ((0, 3.0), "-y", "think", None)}
    if sh == "options":
        D = {"cop1": ((-1.6, 3.0), "+x-y", "think", None), "cop2": ((1.6, 3.0), "-x-y", "stand", None)}
    for name, p in ALL.items():
        if name in D:
            xy, face, pose, wt = D[name]
            put_person(p, xy, face, pose, walk_to=wt)
        else: hide(p)
    show(qm, S.f0, sh == "question")
    for k, y_ in enumerate(YEARS):
        if sh == "calendar":
            show(y_, S.f0, False); show(y_, S.at(k / 3.0), True); show(y_, S.at((k + 1) / 3.0) if k < 2 else S.f1, False) if k < 2 else None
        else: show(y_, S.f0, False)
finish(linear=("thief", "painter", "p_hand", "cop1", "cop2", "v1", "v2", "v3"))
