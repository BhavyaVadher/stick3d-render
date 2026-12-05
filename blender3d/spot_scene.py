"""FIND 1 DIFFERENCE generator (Blender): one busy 3D cartoon scene, rendered twice (A, then B with exactly ONE small change).

  blender -b -P blender3d/spot_scene.py -- spec.json OUTDIR [--rcyc CPU --samples 32]
  spec.json: {"seed": 123, "theme": "market"|"park"|"beach"|"farm"|"snow", "pick": optional index into the change list}

Writes OUTDIR/A.png, OUTDIR/B.png (1000x840) and OUTDIR/change.json {"label": what changed (for the answer), "kind", "where"}.
Every run with the same spec gives the same images. Check with spot_check.py (exactly one differing region).
"""
import json, math, os, random, sys
_argv = sys.argv[sys.argv.index("--") + 1:]
SPEC = json.load(open(_argv[0])); OUT = _argv[1]; os.makedirs(OUT, exist_ok=True)
json.dump({"starts": [0], "durs": [1], "fps": 24, "voice_lens": [1], "spans": [[]]}, open(os.path.join(OUT, "timing.json"), "w"))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit3d import *

rnd = random.Random(SPEC["seed"]); THEME = SPEC.get("theme", "market")
sc.render.resolution_x, sc.render.resolution_y = 1000, 840
sc.frame_start = sc.frame_end = 1
cam.data.lens = 30
try: sc.eevee.taa_render_samples = 64
except Exception: pass
sc.render.film_transparent = False
if sc.render.engine == "CYCLES": sc.cycles.seed = 1

CANDS = []   # (label, kind, apply_fn) small things that may change
def cand(label, kind, fn): CANDS.append((label, kind, fn))

def recolor_fn(obj, rgb):
    def f(): obj.data.materials.clear(); obj.data.materials.append(col(rgb, 0.6))
    return f
def hide_fn(obj):
    def f(): obj.hide_render = True
    return f
def text_fn(obj, body):
    def f(): obj.data.body = body
    return f

PAL = [(0.85, 0.25, 0.2), (0.95, 0.75, 0.2), (0.3, 0.55, 0.85), (0.35, 0.7, 0.35), (0.9, 0.5, 0.15), (0.7, 0.35, 0.75), (0.95, 0.95, 0.92), (0.2, 0.25, 0.35)]
def other(rgb): return rnd.choice([p for p in PAL if p != rgb])

# ---------------------------------------------------------------- world per theme
G = {"market": (0.55, 0.62, 0.38), "park": (0.35, 0.58, 0.28), "beach": (0.93, 0.84, 0.6), "farm": (0.5, 0.6, 0.3), "snow": (0.93, 0.95, 0.98)}[THEME]
world(sky=(0.5, 0.72, 0.95) if THEME != "snow" else (0.7, 0.8, 0.92), strength=0.6, sun=3.0, sun_rot=(50, 0, -35))
ground(G, bump=0.15)
if THEME == "beach": sea((0.15, 0.5, 0.7), z=0.02).location = (0, 1520, 0.02)
hills((0.45, 0.6, 0.4) if THEME != "snow" else (0.9, 0.92, 0.96), ring=180, n=9, seed=SPEC["seed"])
cube((60, 4, 0.04), (0, -2.5, 0.02), col((0.6, 0.58, 0.55) if THEME != "beach" else (0.85, 0.72, 0.5), 0.9))   # path

# clouds + birds in the sky
for k in range(4):
    x, z = rnd.uniform(-14, 14), rnd.uniform(11, 14)
    for d in range(3): sph(1.0 + 0.3 * d, (x + d * 1.1 - 1.1, 30, z + (0.3 if d == 1 else 0)), col((1, 1, 1), 0.9), scale=(1.3, 0.6, 0.8), seg=14)
for k in range(5):
    b = empty("bird%d" % k, (rnd.uniform(-9, 9), 18, rnd.uniform(8.5, 11)))
    for s_ in (-1, 1): cube((0.5, 0.06, 0.08), (s_ * 0.22, 0, 0.08), col((0.15, 0.15, 0.2)), b, rot=(0, R(-25 * s_), 0))
    cand("one bird in the sky", "missing", (lambda bb=b: [setattr(q, "hide_render", True) for q in bb.children]))

# ---------------------------------------------------------------- buildings / stalls along the back (y 6..10)
NAMES = {"market": ["BAKERY", "FRUITS", "TEA", "TOYS", "BOOKS"], "park": ["ICE CREAM", "PARK", "CAFE", "KIDS", "ZOO"],
         "beach": ["SURF", "JUICE", "HOTEL", "BOATS", "SHELLS"], "farm": ["FARM", "EGGS", "MILK", "BARN", "SEEDS"], "snow": ["HOT TEA", "SKI", "CABIN", "SOUP", "GIFTS"]}[THEME]
rnd.shuffle(NAMES)
xs = [-10.4, -5.2, 0, 5.2, 10.4]
for k, x in enumerate(xs):
    wall = rnd.choice([(0.95, 0.88, 0.75), (0.85, 0.55, 0.45), (0.65, 0.78, 0.9), (0.95, 0.8, 0.55), (0.8, 0.85, 0.7)])
    roofc = rnd.choice([(0.75, 0.3, 0.25), (0.35, 0.4, 0.55), (0.45, 0.3, 0.22), (0.3, 0.5, 0.35)])
    h = rnd.uniform(3.2, 4.4); y = 9.5
    house(x, y, w=4.8, d=3.5, h=h, wall=wall, roof=roofc if THEME != "snow" else (0.95, 0.96, 0.98), name="h%d" % k)
    # 2 upper windows with frames (+ bar) - candidates
    for dx in (-1.6, 1.6):
        bar = cube((0.07, 0.1, 0.8), (x + dx, y - 1.85, h * 0.6), col((0.95, 0.95, 0.95), 0.6))
        cand("the window bar on the %s shop" % NAMES[k].lower(), "missing", hide_fn(bar))
    # sign board with the shop name
    sg = sign("sg%d" % k, NAMES[k], (x, y - 1.85, h - 0.5), w=3.4, h=0.7, post=False, board=rnd.choice([(0.98, 0.95, 0.85), (0.3, 0.3, 0.35)]), ink=(0.12, 0.1, 0.1))
    sg.children[0].data.materials.clear(); sg.children[0].data.materials.append(col((0.98, 0.95, 0.85) if k % 2 == 0 else (0.95, 0.85, 0.5), 0.6))
    txt = [c for c in sg.children if c.type == "FONT"][0]
    nm = NAMES[k]
    if len(nm) >= 4:
        j = rnd.randrange(1, len(nm) - 2); swapped = nm[:j] + nm[j + 1] + nm[j] + nm[j + 2:]
        if swapped != nm: cand('the "%s" sign is spelled "%s"' % (nm, swapped), "text", text_fn(txt, swapped))
    # awning stripes
    stripe_c = rnd.choice([(0.85, 0.25, 0.2), (0.25, 0.5, 0.8), (0.3, 0.6, 0.35), (0.95, 0.65, 0.15)])
    for s in range(6):
        st = cube((0.62, 1.2, 0.08), (x - 1.55 + s * 0.62, y - 2.35, 1.95), col(stripe_c if s % 2 == 0 else (0.97, 0.97, 0.95), 0.7), rot=(R(-25), 0, 0))
        if s % 2 == 0: cand("one awning stripe on the %s shop" % NAMES[k].lower(), "colour", recolor_fn(st, other(stripe_c)))

# ---------------------------------------------------------------- stalls with fruit crates (front, y 2..4)
FRUIT = [("orange", (0.95, 0.55, 0.1)), ("apple", (0.85, 0.15, 0.15)), ("lime", (0.45, 0.75, 0.2)), ("plum", (0.45, 0.2, 0.5)), ("lemon", (0.98, 0.88, 0.2))]
for k, x in enumerate([-8.5, 8.5]):
    table = cube((3.8, 1.6, 0.12), (x, 3.2, 1.05), col((0.55, 0.38, 0.22), 0.8))
    for lx in (-1.7, 1.7):
        for ly in (-0.65, 0.65): cyl(0.07, 1.0, (x + lx, 3.2 + ly, 0.5), col((0.45, 0.3, 0.18), 0.8), v=8)
    for c in range(3):
        name, fc = FRUIT[(k * 3 + c + SPEC["seed"]) % len(FRUIT)]
        cx = x - 1.2 + c * 1.2
        cube((1.05, 1.2, 0.3), (cx, 3.2, 1.25), col((0.7, 0.52, 0.3), 0.8))
        for i in range(3):
            for j in range(3):
                fr_ = sph(0.17, (cx - 0.32 + i * 0.32, 3.2 - 0.36 + j * 0.36, 1.48 + (0.06 if (i + j) % 2 else 0)), col(fc, 0.5), seg=12)
                if j == 0: cand("one %s on the fruit stall" % name, "colour", recolor_fn(fr_, other(fc)))

# ---------------------------------------------------------------- lamp posts, flower pots, trees, bench, cat, balloons
for x in (-14, -2.75, 2.75, 14):
    cyl(0.08, 4.2, (x, 5.2, 2.1), col((0.2, 0.22, 0.25), 0.4), v=10)
    lamp = sph(0.28, (x, 5.2, 4.35), col((1, 0.92, 0.6), 0.3, emit=0.6), seg=14)
    cand("one street lamp is off", "colour", recolor_fn(lamp, (0.35, 0.35, 0.38)))
for k in range(6):
    x = -13 + k * 5.2 + rnd.uniform(-0.4, 0.4)
    cyl(0.32, 0.5, (x, 7.2, 0.25), col((0.75, 0.42, 0.28), 0.8), v=14)
    fl_c = rnd.choice([(0.95, 0.3, 0.45), (0.98, 0.85, 0.2), (0.6, 0.35, 0.85), (1, 1, 1)])
    for f in range(3):
        fl = sph(0.13, (x - 0.15 + f * 0.15, 7.2, 0.72 + (f % 2) * 0.1), col(fl_c, 0.6), seg=10)
        if f == 1: cand("one flower in a pot", "colour", recolor_fn(fl, other(fl_c)))
trees([(-17, 13, 1.1), (17, 13, 1.2), (-20, 24, 1.4), (20, 22, 1.3)], pine=(THEME == "snow"))
bench = empty("bench", (0, 4.2, 0))
cube((2.6, 0.6, 0.1), (0, 0, 0.6), col((0.55, 0.35, 0.2), 0.8), bench); cube((2.6, 0.08, 0.5), (0, 0.3, 0.95), col((0.55, 0.35, 0.2), 0.8), bench)
for lx in (-1.1, 1.1): cube((0.08, 0.5, 0.6), (lx, 0, 0.3), col((0.2, 0.2, 0.22), 0.5), bench)
cat = empty("cat", (1.0, 4.2, 0.65))
catc = rnd.choice([(0.95, 0.6, 0.25), (0.3, 0.3, 0.32), (0.95, 0.95, 0.92)])
sph(0.26, (0, 0, 0.2), col(catc, 0.8), cat, scale=(1.3, 1, 0.9), seg=14); sph(0.19, (-0.32, -0.05, 0.42), col(catc, 0.8), cat, seg=14)
for ex in (-0.4, -0.25): cone(0.06, 0, 0.14, (ex, -0.05, 0.62), col(catc, 0.8), cat, v=8)
tail = cyl(0.04, 0.5, (0.36, 0, 0.35), col(catc, 0.8), cat, rot=(0, R(35), 0), v=8)
cand("the cat's tail", "missing", hide_fn(tail))

# ---------------------------------------------------------------- people (front row, y ~0) with buttons, hats
outfits = [(SHIRT_BLUE, PANTS_DARK, "cap", None), (SHIRT_RED, PANTS_BROWN, None, (0.25, 0.15, 0.08)), (SHIRT_GREEN, PANTS_KHAKI, "straw", None),
           (SHIRT_WHITE, PANTS_DARK, None, (0.1, 0.08, 0.06)), (col((0.95, 0.75, 0.2), 0.8), PANTS_DARK, "beanie", None)]
rnd.shuffle(outfits)
POSES_OK = ["stand", "wave", "point", "think", "cheer", "hold"]
for k, x in enumerate([-5.8, -2.9, 0.0, 2.9, 5.8]):
    sh, pa, hat, hair = outfits[k]
    p = person("p%d" % k, sh, pa, hat=hat, hat_col=rnd.choice([(0.2, 0.25, 0.45), (0.6, 0.2, 0.2), (0.25, 0.45, 0.3)]), hair=hair,
               moustache=(k == 2), bun=(hair is not None and k % 2 == 1), dress=(hair is not None and k % 2 == 1))
    r = p["root"]; r.location = (x + rnd.uniform(-0.25, 0.25), -2.6 + rnd.uniform(-0.5, 0.5), 0); r.rotation_euler = (0, 0, R(rnd.uniform(-20, 20)))
    l, rr, n, m, lift, tilt = POSES[rnd.choice(POSES_OK)]
    for e, v in ((p["sh"]["L"], l), (p["sh"]["R"], rr), (p["neck"], n)): e.rotation_euler = tuple(R(a) for a in v)
    for kk, o in p["mouth"].items(): o.hide_render = kk != m
    for b in range(3):
        bt = sph(0.055, (0, -0.39, 1.45 - b * 0.18), col((0.95, 0.85, 0.3), 0.4), r, scale=(1, 0.5, 1), seg=10)
        if b == 1: cand("a shirt button on one person", "missing", hide_fn(bt))
    if k == 1:   # a kid's balloon
        bl_c = rnd.choice([(0.9, 0.2, 0.3), (0.2, 0.5, 0.9), (0.95, 0.8, 0.2)])
        cyl(0.012, 1.4, (-0.7, 0, 2.3), col((0.9, 0.9, 0.9)), r, v=6)
        bl = sph(0.3, (-0.7, 0, 3.25), col(bl_c, 0.35), r, scale=(1, 1, 1.2), seg=16)
        cand("the balloon colour", "colour", recolor_fn(bl, other(bl_c)))

# ---------------------------------------------------------------- busy foreground row (y ~ -6)
FY = -6.2
_before_fg = set(bpy.data.objects)
# dog
dog = empty("dog", (-4.5, FY + 0.3, 0)); dog.scale = (0.85,) * 3; dc = rnd.choice([(0.75, 0.5, 0.28), (0.95, 0.92, 0.85), (0.25, 0.2, 0.18)])
sph(0.42, (0, 0, 0.75), col(dc, 0.8), dog, scale=(1.5, 0.9, 0.85), seg=16); sph(0.32, (-0.65, -0.05, 1.15), col(dc, 0.8), dog, seg=16)
sph(0.12, (-0.95, -0.12, 1.08), col((0.1, 0.08, 0.08), 0.4), dog, seg=10)
for ex in (-0.5, -0.78): sph(0.1, (ex, 0.05, 1.42), col(dc, 0.8), dog, scale=(0.6, 0.6, 1.6), seg=10)
for lx in (-0.4, 0.4):
    for ly in (-0.22, 0.22): cyl(0.07, 0.55, (lx, ly, 0.28), col(dc, 0.8), dog, v=8)
collar = torus(0.22, 0.04, (-0.5, -0.03, 0.95), col((0.85, 0.15, 0.2), 0.5), dog, rot=(0, R(70), 0))
cand("the dog's collar colour", "colour", recolor_fn(collar, (0.2, 0.45, 0.85)))
dtail = cyl(0.05, 0.45, (0.68, 0, 1.0), col(dc, 0.8), dog, rot=(0, R(35), 0), v=8)
cand("the dog's tail", "missing", hide_fn(dtail))
# bicycle
bike = empty("bike", (-1.5, FY - 0.9, 0)); bc = rnd.choice([(0.85, 0.2, 0.2), (0.2, 0.45, 0.85), (0.3, 0.65, 0.35)])
def tube(p, q, r=0.035, m=None):
    p, q = Vector(p), Vector(q); d = q - p; o = cyl(r, d.length, tuple((p + q) / 2), m or col(bc, 0.4), bike, v=8)
    o.rotation_euler = d.to_track_quat("Z", "Y").to_euler(); return o
for wx in (-0.75, 0.75):
    torus(0.42, 0.05, (wx, 0, 0.47), col((0.1, 0.1, 0.1), 0.5), bike, rot=(R(90), 0, 0)); sph(0.06, (wx, 0, 0.47), col((0.6, 0.6, 0.62), 0.3), bike, seg=8)
S_, BB, HD = (-0.3, 0, 1.0), (0.0, 0, 0.5), (0.55, 0, 1.0)
for p_, q_ in ((S_, BB), (BB, HD), (S_, HD), (BB, (-0.75, 0, 0.47)), (S_, (-0.75, 0, 0.47)), (HD, (0.75, 0, 0.47)), (HD, (0.55, 0, 1.22))): tube(p_, q_)
tube((0.55, -0.32, 1.22), (0.55, 0.32, 1.22), 0.03, col((0.6, 0.6, 0.62), 0.3, metal=0.6))
tube((-0.3, 0, 1.0), (-0.32, 0, 1.12)); seat = cube((0.34, 0.16, 0.08), (-0.34, 0, 1.15), col((0.15, 0.12, 0.1), 0.6), bike)
bell = sph(0.06, (0.55, -0.22, 1.3), col((0.95, 0.8, 0.2), 0.3, metal=0.5), bike, seg=10)
cand("the bell on the bicycle", "missing", hide_fn(bell))
# crate of pumpkins/watermelons
crx = 1.55
cube((1.6, 1.0, 0.55), (crx, FY, 0.28), col((0.7, 0.52, 0.3), 0.8))
for i in range(3):
    pk = sph(0.3, (crx - 0.5 + i * 0.5, FY, 0.72), col((0.95, 0.5, 0.1), 0.7), scale=(1, 1, 0.8), seg=14)
    cyl(0.04, 0.14, (crx - 0.5 + i * 0.5, FY, 1.0), col((0.3, 0.45, 0.2), 0.8), v=6)
    if i == 2: cand("one pumpkin in the front crate", "colour", recolor_fn(pk, (0.35, 0.6, 0.25)))
# ducks
for k, dx in enumerate((3.25, 3.95, 4.65)):
    dk = empty("duck%d" % k, (dx, FY + 0.2 * k, 0))
    sph(0.28, (0, 0, 0.3), col((0.98, 0.95, 0.9), 0.7), dk, scale=(1.3, 1, 0.9), seg=14); sph(0.18, (-0.32, 0, 0.6), col((0.98, 0.95, 0.9), 0.7), dk, seg=14)
    bk = cone(0.08, 0.0, 0.18, (-0.52, 0, 0.58), col((0.98, 0.6, 0.1), 0.6), dk, rot=(0, R(-90), 0), v=8)
    sph(0.035, (-0.42, -0.14, 0.66), INK, dk, seg=8)
    if k == 1: cand("one duck's beak", "colour", recolor_fn(bk, (0.2, 0.2, 0.2)))
# hydrant + basket of eggs
hy = empty("hydrant", (5.3, FY + 1.6, 0)); hc = (0.85, 0.2, 0.15)
cyl(0.22, 0.8, (0, 0, 0.4), col(hc, 0.5), hy, v=14); sph(0.22, (0, 0, 0.82), col(hc, 0.5), hy, seg=12)
cap = cyl(0.09, 0.14, (0.24, 0, 0.5), col(hc, 0.5), hy, rot=(0, R(90), 0), v=10)
cand("the side cap on the fire hydrant", "missing", hide_fn(cap))
bas = empty("basket", (0.25, FY - 0.1, 0)); bas.scale = (0.8,) * 3
cyl(0.45, 0.35, (0, 0, 0.18), col((0.7, 0.5, 0.25), 0.9), bas, v=16); torus(0.45, 0.035, (0, 0, 0.62), col((0.6, 0.42, 0.2), 0.9), bas, rot=(R(90), 0, 0))
for e in range(4):
    eg = sph(0.12, (-0.22 + e * 0.15, (e % 2) * 0.1 - 0.05, 0.42), col((0.98, 0.95, 0.88), 0.6), bas, scale=(1, 1, 1.25), seg=10)
    if e == 2: cand("one egg in the basket", "missing", hide_fn(eg))

# variety per seed: mirror the foreground row (left <-> right) half the time
if rnd.random() < 0.5:
    for o in set(bpy.data.objects) - _before_fg:
        if o.parent is None:
            o.location.x = -o.location.x; o.rotation_euler.z = math.pi - o.rotation_euler.z
# ---------------------------------------------------------------- camera (front, slightly high), render A, change, render B
_cx = rnd.uniform(-1.6, 1.6); cam.location = (_cx, -16.0, 4.4 + rnd.uniform(-0.3, 0.4)); tgt.location = (_cx * 0.4, 4.0, 2.1)
cam.data.lens = 33
import kit3d as _k; _k._fill.data.energy = 60
pick = SPEC.get("pick")
if pick is None: pick = rnd.randrange(len(CANDS))
label, kind, fn = CANDS[pick % len(CANDS)]
for nm in ("A", "B"):
    if nm == "B": fn()
    sc.render.filepath = os.path.join(OUT, nm + ".png"); bpy.ops.render.render(write_still=True)
json.dump({"label": label, "kind": kind, "pick": pick % len(CANDS), "n_candidates": len(CANDS), "all": [c[0] for c in CANDS], "seed": SPEC["seed"], "theme": THEME}, open(os.path.join(OUT, "change.json"), "w"), indent=1)
print("SPOT DONE", label)
