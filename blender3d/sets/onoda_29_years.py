"""Set for 'He Fought World War II for 29 Years': Lubang island jungle clearing, Hiroo Onoda, traveler Norio Suzuki,
a leaflet plane, falling leaflets/letters, a 1945 sign. Scene fields: shot, who (onoda|both), pose, sign, leaflets, letters."""
import os, sys; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from kit3d import *

world(sky=(0.6, 0.78, 0.92), strength=0.7, sun=3.0)
# island: grass disc inside a sand ring inside the sea
sea((0.1, 0.38, 0.52), z=-0.3)
cyl(95, 0.6, (0, 0, -0.35), col((0.85, 0.78, 0.55), 0.95), v=64)
cyl(88, 0.6, (0, 0, -0.3), bumpy(mat("grass", (0.2, 0.42, 0.17), 0.95), 0.6, 0.25), v=64)
rnd = random.Random(11)
# jungle backdrop: nothing closer than 14 units to any camera or the action area
for k in range(70):
    x = rnd.uniform(-60, 60); y = rnd.uniform(15, 70)
    if abs(x) < 6 and y < 20: x += 14
    tree(x, y, rnd.uniform(1.3, 2.0), leaf=(rnd.uniform(0.15, 0.25), rnd.uniform(0.38, 0.5), rnd.uniform(0.15, 0.22)), pine=False)
for x, y in ((-18, 8), (19, 10), (-24, -2), (25, 0), (-30, 14), (30, 16)):
    tree(x, y, 1.6, leaf=(0.2, 0.42, 0.2))
bush_m = col((0.16, 0.36, 0.14), 0.9)
for x, y in ((-5.0, 3.5), (5.2, 4.0), (-7, 8), (7.5, 9), (0.5, 9.5)):   # low bushes, behind/beside the action
    sph(1.5, (x, y, 0.8), bush_m, scale=(1.4, 1.1, 0.8), seg=12)

onoda = person("onoda", col((0.52, 0.5, 0.3), 0.8), PANTS_KHAKI, hat="slouch", hat_col=(0.5, 0.48, 0.28))
suzuki = person("suzuki", SHIRT_BLUE, PANTS_BROWN, hat="beanie", hat_col=(0.75, 0.3, 0.25))
# plane (faces +x)
plane = empty("plane", HIDE); gm = col((0.55, 0.58, 0.6), 0.5)
cyl(0.5, 5.0, (0, 0, 0), gm, plane, rot=(0, R(90), 0)); cone(0.5, 0.0, 1.2, (3.1, 0, 0), gm, plane, rot=(0, R(90), 0))
cube((1.3, 7.0, 0.15), (0.2, 0, 0), col((0.45, 0.5, 0.35), 0.6), plane); cube((0.8, 2.4, 0.12), (-2.3, 0, 0.2), gm, plane); cube((0.1, 0.12, 1.1), (-2.4, 0, 0.7), gm, plane)
plane.scale = (1.0, 1.0, 1.0)
paper = col((0.96, 0.95, 0.86), 0.8); env = col((0.95, 0.82, 0.55), 0.8)
leaves = [cube((0.6, 0.42, 0.02), HIDE, paper) for _ in range(16)]
for k, o in enumerate(leaves): o.name = "leaf%d" % k
letters = [cube((0.6, 0.42, 0.03), HIDE, env) for _ in range(8)]
for k, o in enumerate(letters): o.name = "let%d" % k
board = sign("s1945", "1945", HIDE, w=2.2, h=1.1)

SHOTS = {
 "hook":    ((3.0, -9.0, 2.6), (0, 0, 0.9), (2.3, -7.8, 2.5), (0, 0, 0.9)),
 "island":  ((-10, -26, 6.0), (0, 0, 1.0), (-8, -22, 5.6), (0, 0, 1.0)),
 "orders":  ((0, -6.5, 2.3), (0, 0, 0.9), (0, -5.6, 2.2), (0, 0, 0.9)),
 "sign":    ((0, -11.0, 2.3), (0, 0, 1.0), (0, -10.0, 2.3), (0, 0, 1.0)),
 "leaflets": ((0, -8.0, 2.0), (0, 3, 3.4), (0, -7.6, 2.0), (0, 3, 4.0)),
 "close":   ((1.2, -5.2, 2.0), (0, 0, 0.9), (0.7, -4.6, 2.0), (0, 0, 0.9)),
 "hide":    ((-4.5, -12.0, 1.8), (0, 0, 1.0), (-3.2, -11.0, 1.8), (0, 0, 1.0)),
 "letters": ((-1.0, -7.4, 2.3), (-0.5, 0, 0.8), (-0.4, -6.6, 2.3), (-0.5, 0, 0.8)),
 "years":   ((0, -15.0, 3.0), (0, 0, 1.2), (0, -13.0, 2.8), (0.5, 0, 1.2)),
 "meet":    ((0, -11.0, 2.5), (0, 0, 1.0), (0, -10.0, 2.4), (0, 0, 1.0)),
 "talk":    ((0.6, -11.0, 2.3), (0, 0, 1.0), (0.2, -10.0, 2.3), (0, 0, 1.0)),
 "refuse":  ((-0.8, -10.5, 2.3), (0, 0, 1.0), (-0.3, -9.6, 2.3), (0, 0, 1.0)),
 "final":   ((0, -6.8, 2.3), (0, 0, 0.9), (0, -5.8, 2.2), (0, 0, 0.9)),
 "final2":  ((0, -9.0, 2.5), (0, 0, 2.4), (0, -8.2, 2.5), (0, 0, 2.4)),
}

def park(o, loc=HIDE, rz=0.0):
    place(o, S.f0, loc, rz); place(o, S.f1, loc, rz)

for i, s in each_scene():
    shot(s["shot"], SHOTS)
    who = s.get("who", "onoda"); pose = s.get("pose", "stand")
    if s["shot"] == "years":
        put_person(onoda, (-3.0, 0), "+x-y", pose, walk_to=(3.0, 1.0))
    elif who == "both":
        put_person(onoda, (-1.3, 0), "+x-y" if i != 11 else "-y", "shock" if i == 9 else ("stand" if i == 10 else pose))
        if i == 9: put_person(suzuki, (1.3, -0.4), "-x-y", "wave", walk_to=None)
        elif i == 10: put_person(suzuki, (1.3, -0.4), "-x-y", "wave")
        else: put_person(suzuki, (1.3, -0.4), "-x-y", "sad")
    elif s["shot"] == "leaflets":
        put_person(onoda, (-1.6, 0), "-y", pose)
    elif s["shot"] == "sign":
        put_person(onoda, (-1.7, 0), "-y", pose)
    else:
        put_person(onoda, (0, 0), "-y", pose)
    if who != "both": hide(suzuki)
    # plane + leaflets
    if s["shot"] == "leaflets":
        move(plane, S.f0, S.f1, (-6.5, 8, 8.6), (6.5, 8, 8.6), 0.0)
    else: park(plane)
    fall = s["shot"] == "leaflets"; lying = bool(s.get("leaflets")) and not fall
    for k, o in enumerate(leaves):
        x = -2.6 + (k % 8) * 0.68 + (0.2 if k >= 8 else 0); y = -0.8 + (k // 8) * 1.4 + (k % 3) * 0.4
        if fall:
            z0 = 6 + (k * 0.9) % 7; showg(o, S.f0, True); move(o, S.f0, S.f1, (x, y, z0), (x + 0.4, y, 0.05), R(k * 40))
        elif lying:
            showg(o, S.f0, True); place(o, S.f0, (x, y - 0.6, 0.03 + k * 0.004), R(k * 37)); place(o, S.f1, (x, y - 0.6, 0.03 + k * 0.004), R(k * 37))
        else: showg(o, S.f0, False); park(o)
    for k, o in enumerate(letters):
        x = -2.4 + k * 0.62; y = -1.2 + (k % 3) * 0.9
        if s.get("letters"):
            showg(o, S.f0, True); move(o, S.f0, S.f1, (x, y, 5 + (k * 1.1) % 5), (x + 0.3, y, 0.05), R(k * 50))
        else: showg(o, S.f0, False); park(o)
    if s.get("sign"): park(board, (1.6, 0.8, 0), 0.0)
    else: park(board)
finish(linear=("onoda", "suzuki", "plane", "leaf", "let"))
