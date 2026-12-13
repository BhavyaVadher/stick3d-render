"""Set for 'First flyers 1783': Versailles courtyard, palace, fence, crowd pawns, Montgolfier balloon with wicker cage (sheep, duck, rooster), brothers, king.
Scene fields: shot, bal (ground|rise|fly1|fly2|down|low), who (none|walk|bros|one|king), pa/pb (poses), hops.
Shots: hook wide bros think cage basket king rise fly1 fly2 down q opts."""
import os, sys; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from kit3d import *

world(sky=(0.55, 0.75, 0.96), strength=0.9, sun=3.2)
ground((0.42, 0.6, 0.3), bump=0.2)
cream, gold, glass, roofc = col((0.93, 0.88, 0.76), 0.8), col((0.9, 0.72, 0.2), 0.35, metal=0.3), col((0.28, 0.38, 0.55), 0.3), col((0.35, 0.4, 0.5), 0.7)

# ---- gravel courtyard
cyl(26, 0.04, (0, 4, 0.02), col((0.66, 0.58, 0.42), 0.95), v=48)
# ---- palace (far behind, y=55): centre block + wings, windows, roofs, gold gate fence
def block(x, y, w, d, h, roof_h):
    cube((w, d, h), (x, y, h / 2), cream); prism("pr", w + 1, d + 1, roof_h, (x, y, h), roofc)
    n = int(w // 3.2)
    for r_ in (0.32, 0.7):
        for k in range(n): cube((1.3, 0.2, h * 0.2), (x - w / 2 + (k + 0.5) * w / n, y - d / 2 - 0.05, h * r_), glass)
block(0, 56, 16, 8, 15, 4); block(-24, 60, 24, 7, 10, 3); block(24, 60, 24, 7, 10, 3)
for k in range(-6, 7):
    cube((0.3, 0.3, 2.4), (k * 4.4, 34, 1.2), gold); sph(0.3, (k * 4.4, 34, 2.6), gold, seg=10)
cube((58, 0.2, 0.25), (0, 34, 1.7), gold)
trees([(-26, 28, 1.6), (38, 30, 1.7), (-42, 40, 1.8), (46, 42, 1.7)])

# ---- crowd pawns (simple faceless figures, far behind/side of the balloon; always present)
rnd = random.Random(11); CROWD = empty("crowd", (0, 0, 0))
cols = [(0.7, 0.3, 0.3), (0.3, 0.45, 0.7), (0.85, 0.7, 0.3), (0.35, 0.6, 0.4), (0.6, 0.4, 0.65), (0.9, 0.9, 0.85)]
pts = [(x, y) for x in range(-16, 17, 4) for y in (14, 19)] + [(-9, 8), (9, 8), (-13, 4), (13, 4)]
for x, y in pts:
    c = col(rnd.choice(cols), 0.8); h = rnd.uniform(0.9, 1.15)
    cone(0.55 * h, 0.3 * h, 1.7 * h, (x + rnd.uniform(-0.5, 0.5), y + rnd.uniform(-0.6, 0.6), 0.85 * h), c, CROWD, v=14)
    sph(0.36 * h, (x, y, 1.95 * h), SKIN, CROWD, seg=14)

# ---- balloon: envelope, bands, ropes, wicker cage, animals (root "bal" sits at the cage floor)
bal = empty("bal", HIDE)
blue, wick = col((0.2, 0.36, 0.72), 0.6), col((0.78, 0.58, 0.32), 0.9)
CZ, RZ, RX = 10.3, 5.2, 4.4          # envelope centre height, vertical and horizontal radius
sph(RX, (0, 0, CZ), blue, bal, scale=(1, 1, RZ / RX), seg=40)
for h in (-3.0, -1.0, 1.0, 3.0):
    rr = RX * math.sqrt(1 - (h / RZ) ** 2) + 0.03; torus(rr, 0.11, (0, 0, CZ + h), gold, bal)
def rope(p0, p1, r=0.028):
    a, b = Vector(p0), Vector(p1); mid = (a + b) / 2; d = b - a
    o = cyl(r, d.length, tuple(mid), col((0.35, 0.25, 0.15), 0.9), bal, v=8); o.rotation_mode = "QUATERNION"; o.rotation_quaternion = d.to_track_quat("Z", "Y"); return o
for sx in (-1, 1):
    for sy in (-1, 1): rope((sx * 1.15, sy * 0.85, 0.85), (sx * 1.7, sy * 1.3, CZ - RZ + 0.35))
cube((2.3, 1.7, 0.14), (0, 0.05, 0.07), wick, bal)
for (sz, loc) in (((2.5, 0.12, 0.85), (0, -0.89, 0.5)), ((2.5, 0.12, 0.85), (0, 0.89, 0.5)), ((0.12, 1.7, 0.85), (-1.19, 0.05, 0.5)), ((0.12, 1.7, 0.85), (1.19, 0.05, 0.5))): cube(sz, loc, wick, bal)
rimc = col((0.6, 0.42, 0.22), 0.9)
for (sz, loc) in (((2.6, 0.18, 0.1), (0, -0.89, 0.93)), ((2.6, 0.18, 0.1), (0, 0.89, 0.93)), ((0.18, 2.0, 0.1), (-1.19, 0, 0.93)), ((0.18, 2.0, 0.1), (1.19, 0, 0.93))): cube(sz, loc, rimc, bal)
for x in (-0.8, -0.27, 0.27, 0.8): cube((0.08, 0.04, 0.8), (x, -0.96, 0.5), rimc, bal)

wool, dark, white, orange, red, yel = col((0.97, 0.97, 0.94), 0.95), col((0.25, 0.22, 0.2), 0.8), col((0.98, 0.98, 0.98), 0.7), col((1.0, 0.55, 0.1), 0.6), col((0.8, 0.15, 0.1), 0.6), col((0.95, 0.75, 0.15), 0.6)
sheep = empty("sheep", (0, 0.1, 0.12), bal)
sph(0.62, (0, 0.05, 0.95), wool, sheep, scale=(1.25, 1, 0.95), seg=16)
for dx, dz in ((-0.45, 0.3), (0.45, 0.3), (0, 0.5), (-0.3, -0.3), (0.3, -0.3)): sph(0.33, (dx, 0.15, 0.95 + dz), wool, sheep, seg=10)
sph(0.3, (0, -0.68, 1.15), dark, sheep, scale=(0.9, 1.1, 1), seg=14)
sph(0.34, (0, -0.55, 1.42), wool, sheep, scale=(1, 1, 0.55), seg=12)
for dx in (-0.34, 0.34): sph(0.14, (dx, -0.62, 1.2), dark, sheep, scale=(1.4, 0.6, 0.6), seg=10)
for dx in (-0.11, 0.11): sph(0.045, (dx, -0.93, 1.2), INK, sheep, seg=8)
sph(0.05, (0, -0.98, 1.1), INK, sheep, seg=8)
duck = empty("duck", (-0.8, -0.1, 0.12), bal)
sph(0.34, (0, 0, 0.5), white, duck, scale=(1, 1.3, 1), seg=14); sph(0.2, (0, -0.2, 0.98), col((0.2, 0.5, 0.3), 0.6), duck, seg=12)
sph(0.12, (0, -0.42, 0.92), orange, duck, scale=(1.3, 1.6, 0.5), seg=10)
for dx in (-0.09, 0.09): sph(0.04, (dx, -0.36, 1.04), INK, duck, seg=8)
sph(0.15, (0, 0.38, 0.62), white, duck, scale=(0.8, 1.2, 1), seg=10)
rooster = empty("rooster", (0.8, -0.1, 0.12), bal)
sph(0.34, (0, 0, 0.55), col((0.65, 0.3, 0.12), 0.7), rooster, scale=(1, 1.2, 1.1), seg=14); sph(0.2, (0, -0.2, 1.1), col((0.65, 0.3, 0.12), 0.7), rooster, seg=12)
for k, (dy, dz) in enumerate(((0, 0.27), (-0.07, 0.24), (0.07, 0.24))): sph(0.07, (0, -0.2 + dy, 1.28 + dz - 0.1), red, rooster, seg=8)
sph(0.07, (0, -0.4, 1.06), yel, rooster, scale=(0.7, 1.4, 0.7), seg=8); sph(0.06, (0, -0.37, 0.95), red, rooster, seg=8)
for dx in (-0.09, 0.09): sph(0.035, (dx, -0.34, 1.16), INK, rooster, seg=8)
for k, (dx, c) in enumerate(((-0.1, red), (0, col((0.1, 0.4, 0.3), 0.6)), (0.1, yel))): cone(0.1, 0.0, 0.7, (dx, 0.5, 1.0 + k * 0.03), c, rooster, rot=(R(-20), 0, R(dx * 90)), v=8)
ANIM = [(sheep, (0, 0.1, 0.12)), (duck, (-0.8, -0.1, 0.12)), (rooster, (0.8, -0.1, 0.12))]

# ---- cast
bro_a = person("bro_a", col((0.55, 0.2, 0.25), 0.8), PANTS_BROWN, hair=(0.3, 0.2, 0.1))
bro_b = person("bro_b", col((0.25, 0.4, 0.55), 0.8), PANTS_DARK, hair=(0.12, 0.1, 0.1), moustache=True)
king = person("king", col((0.45, 0.2, 0.55), 0.8), col((0.45, 0.2, 0.55), 0.8), hair=(0.8, 0.8, 0.82))
cyl(0.42, 0.28, (0, 0, 0.98), gold, king["neck"], v=20)
for a in range(5): sph(0.09, (0.4 * math.cos(a * 1.2566), 0.4 * math.sin(a * 1.2566), 1.18), gold, king["neck"], seg=8)
PEOPLE = [bro_a, bro_b, king]

# ---- shots (balloon base starts at the origin on the ground)
SHOTS = {
 "hook":   ((0.9, -4.6, 1.9), (0, 0, 1.15), (0.2, -4.0, 1.9), (0, 0, 1.15)),
 "wide":   ((-3, -27, 5.0), (0, 0, 9.0), (2, -24, 5.0), (0, 0, 9.0)),
 "bros":   ((0, -12.5, 3.2), (0, 0, 3.4), (0, -11.5, 3.2), (0, 0, 3.4)),
 "think":  ((0, -11.5, 2.7), (0, 0, 2.1), (0, -10.5, 2.7), (0, 0, 2.1)),
 "cage":   ((-1.8, -4.8, 2.0), (0, 0, 1.2), (1.4, -4.4, 2.0), (0, 0, 1.2)),
 "basket": ((-0.9, -8.5, 3.0), (-0.9, 0, 2.2), (-0.7, -7.5, 3.0), (-0.7, 0, 2.2)),
 "king":   ((1.4, -11.0, 2.9), (1.4, 0, 2.2), (1.4, -10.0, 2.9), (1.4, 0, 2.2)),
 "rise":   ((0, -30, 3.0), (0, 0, 10), (0, -30, 6.0), (0, 0, 19)),
 "fly1":   ((0, -26, 8.0), (-4, 0, 22), (0, -26, 9.0), (4, 0, 24)),
 "fly2":   ((12, -26, 8.0), (12, 0, 24), (16, -26, 8.0), (20, 0, 23)),
 "down":   ((24, -24, 6.0), (24, 0, 12), (26, -22, 5.0), (26, 0, 10)),
 "q":      ((26.5, -7.5, 4.6), (26.5, 0, 4.4), (26.5, -6.5, 4.4), (26.5, 0, 4.0)),
 "opts":   ((25.5, -6.8, 5.0), (26.5, 0, 4.9), (27.5, -6.2, 4.8), (26.5, 0, 4.7)),
}
BPATH = {"ground": ((0, 0, 0), (0, 0, 0)), "rise": ((0, 0, 0), (0, 0, 15)), "fly1": ((-4, 0, 15), (4, 0, 17)), "fly2": ((12, 0, 17), (20, 0, 16)),
         "down": ((24, 0, 12), (26.5, 0, 3.2)), "q": ((26.5, 0, 3.2), (26.5, 0, 2.8)), "o": ((26.5, 0, 2.8), (26.5, 0, 2.4))}

for i, s in each_scene():
    shot(s["shot"], SHOTS)
    a, b = BPATH[{"low": ("q" if s["shot"] == "q" else "o")}.get(s["bal"], s["bal"])]
    place(bal, S.f0, a, 0); place(bal, S.f1, b, 0)
    for an, loc in ANIM:                       # little hops / sways so something always moves
        for k in range(5):
            f = S.f0 + int(k * (S.n - 1) / 4); amp = 0.14 if s.get("hops") else 0.04
            an.location = (loc[0], loc[1], loc[2] + (amp if (k + ANIM.index((an, loc))) % 2 else 0)); an.rotation_euler = (0, 0, R(6) * (1 if k % 2 else -1)); key(an, f, "location", "rotation_euler")
    w = s.get("who", "none")
    bx = 1.35 if s["shot"] == "think" else 1.9
    lay = {"bros": [(bro_a, (-bx, -3.5), "+x-y", s.get("pa", "stand")), (bro_b, (bx, -3.5), "-x-y", s.get("pb", "stand"))],
           "one": [(bro_a, (-2.3, -1.0), "+x-y", s.get("pa", "stand"))],
           "king": [(king, (3.3, -3.0), "-y", "cheer")],
           "walk": []}.get(w, [])
    used = [p for p, *_ in lay]
    for p in PEOPLE:
        if p not in used: hide(p)
    for p, xy, f_, ps in lay: put_person(p, xy, f_, ps)
finish(linear=("bal", "sheep", "duck", "rooster"))
