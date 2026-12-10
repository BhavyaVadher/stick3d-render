"""FIND 1 DIFFERENCE generator (Blender): one busy 3D cartoon scene, rendered twice (A, then B with exactly ONE small change).

  blender -b -P blender3d/spot_scene.py -- spec.json OUTDIR [--rcyc CPU --samples 32]
  spec.json: {"seed": 123, "theme": one of THEMES, "pick": optional index into the change list}

THEMES (each is a different place with its own layout, not a recolour):
  market (shop street), kitchen (indoor), beach, farm, snow (winter village), camp (night campsite),
  playground (park), toyroom (kid's bedroom).
The seed also moves things around (positions, colours, counts, camera angle), so two scenes of the same theme look different.
Changes are ONLY small visual ones (a colour, a missing part, an extra small thing, a turned part). No text/spelling changes.

Writes OUTDIR/A.png, OUTDIR/B.png (1000x840) and OUTDIR/change.json {"label", "kind", "pick", "all", "seed", "theme"}.
Every run with the same spec gives the same images. Check with spot_check.py (exactly one differing region).
"""
import json, math, os, random, sys
_argv = sys.argv[sys.argv.index("--") + 1:]
SPEC = json.load(open(_argv[0])); OUT = _argv[1]; os.makedirs(OUT, exist_ok=True)
json.dump({"starts": [0], "durs": [1], "fps": 24, "voice_lens": [1], "spans": [[]]}, open(os.path.join(OUT, "timing.json"), "w"))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit3d import *
import kit3d as _k

THEMES = ["market", "kitchen", "beach", "farm", "snow", "camp", "playground", "toyroom"]
rnd = random.Random(SPEC["seed"]); THEME = SPEC.get("theme", "market")
assert THEME in THEMES, "unknown theme %s (use one of %s)" % (THEME, THEMES)
sc.render.resolution_x, sc.render.resolution_y = 1000, 840
sc.frame_start = sc.frame_end = 1
try: sc.eevee.taa_render_samples = 64
except Exception: pass
sc.render.film_transparent = False
if sc.render.engine == "CYCLES": sc.cycles.seed = 1

CANDS = []   # (label, kind, apply_fn)
def cand(label, kind, fn): CANDS.append((label, kind, fn))
def recolor_fn(obj, rgb, emit=0.0):
    def f(): obj.data.materials.clear(); obj.data.materials.append(col(rgb, 0.6, emit=emit))
    return f
def hide_fn(*objs):
    def f():
        for o in objs:
            o.hide_render = True
            for c in o.children_recursive: c.hide_render = True
    return f
def appear_fn(*objs):   # hidden in A, shows up in B
    for o in objs:
        o.hide_render = True
        for c in o.children_recursive: c.hide_render = True
    def f():
        for o in objs:
            o.hide_render = False
            for c in o.children_recursive: c.hide_render = False
    return f
def rot_fn(obj, axis, deg):
    def f():
        r = list(obj.rotation_euler); r[axis] += R(deg); obj.rotation_euler = r
    return f

PAL = [(0.85, 0.25, 0.2), (0.95, 0.75, 0.2), (0.3, 0.55, 0.85), (0.35, 0.7, 0.35), (0.9, 0.5, 0.15), (0.7, 0.35, 0.75), (0.95, 0.95, 0.92), (0.2, 0.25, 0.35)]
def pc(): return rnd.choice(PAL)
def other(rgb): return rnd.choice([p for p in PAL if p != rgb])
def j(a): return rnd.uniform(-a, a)
WOOD, DARKWOOD, METAL = (0.62, 0.43, 0.25), (0.42, 0.28, 0.17), (0.55, 0.56, 0.6)

def view(cam_pos, look, lens_mm=33, fill=60):
    cam.location = cam_pos; tgt.location = look; cam.data.lens = lens_mm; _k._fill.data.energy = fill

def sky_bits(night=False, n_clouds=4, n_birds=5, y=30):
    if not night:
        for k in range(n_clouds):
            x, z = rnd.uniform(-16, 16), rnd.uniform(11, 14)
            for d in range(3): sph(1.0 + 0.3 * d, (x + d * 1.1 - 1.1, y, z + (0.3 if d == 1 else 0)), col((1, 1, 1), 0.9), scale=(1.3, 0.6, 0.8), seg=14)
    for k in range(n_birds):
        b = empty("bird%d" % k, (rnd.uniform(-10, 10), 18, rnd.uniform(8.5, 11)))
        for s_ in (-1, 1): cube((0.5, 0.06, 0.08), (s_ * 0.22, 0, 0.08), col((0.15, 0.15, 0.2)), b, rot=(0, R(-25 * s_), 0))
        if k < 2: cand("one bird in the sky", "missing", hide_fn(b))

def crowd(xs, y, hats=("cap", None, "straw", None, "beanie"), skin_mix=True, poses=("stand", "wave", "point", "think", "cheer", "hold"), buttons=True):
    """A row of cartoon people with small details (buttons, hat colour)."""
    outfits = [SHIRT_BLUE, SHIRT_RED, SHIRT_GREEN, SHIRT_WHITE, col((0.95, 0.75, 0.2), 0.8), col((0.7, 0.35, 0.75), 0.8)]
    rnd.shuffle(outfits); people = []
    skins = [None, (0.85, 0.62, 0.45), (0.62, 0.42, 0.3), None, (0.95, 0.72, 0.58)]
    for k, x in enumerate(xs):
        hat = hats[k % len(hats)]; hair = None if hat else rnd.choice([(0.25, 0.15, 0.08), (0.1, 0.08, 0.06), (0.55, 0.35, 0.15)])
        hc = rnd.choice([(0.2, 0.25, 0.45), (0.6, 0.2, 0.2), (0.25, 0.45, 0.3), (0.95, 0.95, 0.92)])
        p = person("p%d" % k, outfits[k % len(outfits)], rnd.choice([PANTS_DARK, PANTS_BROWN, PANTS_KHAKI]), hat=hat, hat_col=hc, hair=hair,
                   moustache=(k == 2 and hat is not None), bun=(hair is not None and k % 2 == 1), dress=(hair is not None and k % 2 == 1),
                   skin=skins[k % len(skins)] if skin_mix else None)
        r = p["root"]; r.location = (x + j(0.25), y + j(0.4), 0); r.rotation_euler = (0, 0, R(j(20)))
        l, rr, n, m, lift, tilt = POSES[rnd.choice(poses)]
        for e, v in ((p["sh"]["L"], l), (p["sh"]["R"], rr), (p["neck"], n)): e.rotation_euler = tuple(R(a) for a in v)
        for kk, o in p["mouth"].items(): o.hide_render = kk != m
        if buttons:
            bc = rnd.choice([(0.95, 0.85, 0.3), (0.95, 0.95, 0.95), (0.15, 0.15, 0.18)])
            for b in range(3):
                bt = sph(0.055, (0, -0.39, 1.45 - b * 0.18), col(bc, 0.4), r, scale=(1, 0.5, 1), seg=10)
                if b == 1 and k % 2 == 0: cand("a shirt button on one person", "missing", hide_fn(bt))
        people.append(p)
    return people

def pot_plant(x, y, z=0, s=1.0, parent=None, flower=True, tag="plant"):
    root = empty(tag, (x, y, z), parent); root.scale = (s,) * 3
    cyl(0.32, 0.5, (0, 0, 0.25), col((0.75, 0.42, 0.28), 0.8), root, v=14)
    if flower:
        fl_c = rnd.choice([(0.95, 0.3, 0.45), (0.98, 0.85, 0.2), (0.6, 0.35, 0.85), (1, 1, 1)])
        for f in range(3):
            fl = sph(0.13, (-0.15 + f * 0.15, 0, 0.72 + (f % 2) * 0.1), col(fl_c, 0.6), root, seg=10)
            if f == 1: cand("one flower in a pot", "colour", recolor_fn(fl, other(fl_c)))
    else:
        for f in range(5):
            lf = sph(0.16, (j(0.18), j(0.1), 0.6 + f * 0.12), col((0.3, 0.6, 0.3), 0.8), root, scale=(1, 0.5, 1.6), seg=10)
            lf.rotation_euler = (0, R(-40 + f * 20), 0)
            if f == 2: cand("one leaf on a pot plant", "missing", hide_fn(lf))
    return root

def cat_at(x, y, z=0.0, rz=0):
    cat = empty("cat", (x, y, z)); cat.rotation_euler = (0, 0, R(rz))
    catc = rnd.choice([(0.95, 0.6, 0.25), (0.3, 0.3, 0.32), (0.95, 0.95, 0.92)])
    sph(0.26, (0, 0, 0.2), col(catc, 0.8), cat, scale=(1.3, 1, 0.9), seg=14); sph(0.19, (-0.32, -0.05, 0.42), col(catc, 0.8), cat, seg=14)
    ears = [cone(0.06, 0, 0.14, (ex, -0.05, 0.62), col(catc, 0.8), cat, v=8) for ex in (-0.4, -0.25)]
    for ex in (-0.38, -0.26): sph(0.03, (ex, -0.22, 0.45), INK, cat, seg=8)
    tail = cyl(0.04, 0.5, (0.36, 0, 0.35), col(catc, 0.8), cat, rot=(0, R(35), 0), v=8)
    cand("the cat's tail", "missing", hide_fn(tail)); cand("one cat ear", "missing", hide_fn(ears[1]))
    return cat

def dog_at(x, y, rz=0):
    dog = empty("dog", (x, y, 0)); dog.scale = (0.85,) * 3; dog.rotation_euler = (0, 0, R(rz))
    dc = rnd.choice([(0.75, 0.5, 0.28), (0.95, 0.92, 0.85), (0.25, 0.2, 0.18)])
    sph(0.42, (0, 0, 0.75), col(dc, 0.8), dog, scale=(1.5, 0.9, 0.85), seg=16); sph(0.32, (-0.65, -0.05, 1.15), col(dc, 0.8), dog, seg=16)
    sph(0.12, (-0.95, -0.12, 1.08), col((0.1, 0.08, 0.08), 0.4), dog, seg=10)
    for ex in (-0.5, -0.78): sph(0.1, (ex, 0.05, 1.42), col(dc, 0.8), dog, scale=(0.6, 0.6, 1.6), seg=10)
    for lx in (-0.4, 0.4):
        for ly in (-0.22, 0.22): cyl(0.07, 0.55, (lx, ly, 0.28), col(dc, 0.8), dog, v=8)
    cc = rnd.choice([(0.85, 0.15, 0.2), (0.2, 0.45, 0.85), (0.95, 0.75, 0.15)])
    collar = torus(0.22, 0.04, (-0.5, -0.03, 0.95), col(cc, 0.5), dog, rot=(0, R(70), 0))
    cand("the dog's collar colour", "colour", recolor_fn(collar, other(cc)))
    dtail = cyl(0.05, 0.45, (0.68, 0, 1.0), col(dc, 0.8), dog, rot=(0, R(35), 0), v=8)
    cand("the dog's tail", "missing", hide_fn(dtail))
    return dog

def bird_small(x, y, z, c=(0.95, 0.85, 0.2), tag="bird"):
    b = empty(tag, (x, y, z)); sph(0.2, (0, 0, 0.2), col(c, 0.7), b, scale=(1.3, 1, 1), seg=12); sph(0.13, (-0.22, 0, 0.38), col(c, 0.7), b, seg=12)
    bk = cone(0.05, 0, 0.12, (-0.38, 0, 0.38), col((0.95, 0.55, 0.1), 0.6), b, rot=(0, R(-90), 0), v=8)
    sph(0.025, (-0.27, -0.11, 0.42), INK, b, seg=8)
    return b, bk

# =========================================================================================== MARKET (shop street)
def build_market():
    G = (0.55, 0.62, 0.38)
    world(sky=(0.5, 0.72, 0.95), strength=0.6, sun=3.0, sun_rot=(50, 0, rnd.choice([-35, 35])))
    ground(G, bump=0.15); hills((0.45, 0.6, 0.4), ring=180, n=9, seed=SPEC["seed"])
    cube((60, 4, 0.04), (0, -2.5, 0.02), col((0.6, 0.58, 0.55), 0.9)); sky_bits()
    n_shop = rnd.choice([4, 5]); xs = [(-10.4, -5.2, 0, 5.2, 10.4), (-7.8, -2.6, 2.6, 7.8)][n_shop == 4]
    for k, x in enumerate(xs):
        wall = rnd.choice([(0.95, 0.88, 0.75), (0.85, 0.55, 0.45), (0.65, 0.78, 0.9), (0.95, 0.8, 0.55), (0.8, 0.85, 0.7)])
        roofc = rnd.choice([(0.75, 0.3, 0.25), (0.35, 0.4, 0.55), (0.45, 0.3, 0.22), (0.3, 0.5, 0.35)])
        h = rnd.uniform(3.2, 4.6); y = 9.5
        house(x, y, w=4.8, d=3.5, h=h, wall=wall, roof=roofc, name="h%d" % k)
        for dx in (-1.6, 1.6):
            bar = cube((0.07, 0.1, 0.8), (x + dx, y - 1.85, h * 0.6), col((0.95, 0.95, 0.95), 0.6))
            if dx < 0: cand("the window bar on one shop", "missing", hide_fn(bar))
        stripe_c = rnd.choice([(0.85, 0.25, 0.2), (0.25, 0.5, 0.8), (0.3, 0.6, 0.35), (0.95, 0.65, 0.15)])
        for s in range(6):
            st = cube((0.62, 1.2, 0.08), (x - 1.55 + s * 0.62, y - 2.35, 1.95), col(stripe_c if s % 2 == 0 else (0.97, 0.97, 0.95), 0.7), rot=(R(-25), 0, 0))
            if s == 2: cand("one awning stripe", "colour", recolor_fn(st, other(stripe_c)))
        if rnd.random() < 0.6:   # a shop cat / plant on the roof edge
            pot_plant(x + j(1.5), y - 1.9, h, 0.7, tag="roofplant%d" % k, flower=rnd.random() < 0.5)
    FRUIT = [("orange", (0.95, 0.55, 0.1)), ("apple", (0.85, 0.15, 0.15)), ("lime", (0.45, 0.75, 0.2)), ("plum", (0.45, 0.2, 0.5)), ("lemon", (0.98, 0.88, 0.2))]
    rnd.shuffle(FRUIT)
    for k, x in enumerate([-8.5, 8.5]):
        cube((3.8, 1.6, 0.12), (x, 3.2, 1.05), col(WOOD, 0.8))
        for lx in (-1.7, 1.7):
            for ly in (-0.65, 0.65): cyl(0.07, 1.0, (x + lx, 3.2 + ly, 0.5), col(DARKWOOD, 0.8), v=8)
        for c in range(3):
            name, fc = FRUIT[(k * 3 + c) % len(FRUIT)]; cx = x - 1.2 + c * 1.2
            cube((1.05, 1.2, 0.3), (cx, 3.2, 1.25), col((0.7, 0.52, 0.3), 0.8))
            for i in range(3):
                for jj in range(3):
                    fr_ = sph(0.17, (cx - 0.32 + i * 0.32, 3.2 - 0.36 + jj * 0.36, 1.48 + (0.06 if (i + jj) % 2 else 0)), col(fc, 0.5), seg=12)
                    if jj == 0 and i == c % 3: cand("one %s on the fruit stall" % name, "colour", recolor_fn(fr_, other(fc)))
    for x in (-14, -2.75, 2.75, 14):
        cyl(0.08, 4.2, (x, 5.2, 2.1), col((0.2, 0.22, 0.25), 0.4), v=10)
        lamp = sph(0.28, (x, 5.2, 4.35), col((1, 0.92, 0.6), 0.3, emit=0.6), seg=14)
        cand("one street lamp is off", "colour", recolor_fn(lamp, (0.35, 0.35, 0.38)))
    trees([(-17, 13, 1.1), (17, 13, 1.2), (-20, 24, 1.4), (20, 22, 1.3)])
    crowd([-5.8, -2.9, 0.0, 2.9, 5.8], -2.6)
    FY = -6.2
    dog_at(rnd.choice([-4.5, 4.5]), FY + 0.3, rz=rnd.choice([0, 180]))
    crx = rnd.choice([-1.6, 1.6]); cube((1.6, 1.0, 0.55), (crx, FY, 0.28), col((0.7, 0.52, 0.3), 0.8))
    pkc = rnd.choice([(0.95, 0.5, 0.1), (0.35, 0.6, 0.25)])
    for i in range(3):
        pk = sph(0.3, (crx - 0.5 + i * 0.5, FY, 0.72), col(pkc, 0.7), scale=(1, 1, 0.8), seg=14)
        st = cyl(0.04, 0.14, (crx - 0.5 + i * 0.5, FY, 1.0), col((0.3, 0.45, 0.2), 0.8), v=6)
        if i == 2: cand("one pumpkin in the front crate", "colour", recolor_fn(pk, other(pkc)))
        if i == 0: cand("a pumpkin stem", "missing", hide_fn(st))
    cat_at(-crx * 0.6, FY + 0.5, rz=rnd.choice([0, 180]))
    view((j(1.6), -16.0, 4.4 + rnd.uniform(-0.3, 0.4)), (0, 4.0, 2.1), 33)

# =========================================================================================== KITCHEN (indoor)
def build_kitchen():
    world(sky=(0.9, 0.88, 0.85), strength=0.4, sun=1.5, sun_rot=(55, 0, 25))
    ground((0.72, 0.55, 0.38), bump=0.05)
    wallc = rnd.choice([(0.95, 0.9, 0.78), (0.78, 0.88, 0.85), (0.98, 0.85, 0.8), (0.85, 0.88, 0.95)])
    cube((30, 0.4, 10), (0, 6.2, 5), col(wallc, 0.9)); cube((0.4, 20, 10), (-11, -2, 5), col(wallc, 0.9)); cube((0.4, 20, 10), (11, -2, 5), col(wallc, 0.9))
    for t in range(14):   # tile row behind the counter
        tc = (0.96, 0.96, 0.94) if t % 2 else rnd.choice([(0.3, 0.55, 0.75), (0.85, 0.35, 0.3), (0.35, 0.6, 0.4)])
        tl = cube((0.95, 0.05, 0.95), (-6.5 + t * 1.0, 5.98, 2.9), col(tc, 0.3))
        if t == 5: cand("one wall tile colour", "colour", recolor_fn(tl, other(tc)))
    # window
    wx = rnd.choice([-3.2, 3.2])
    cube((3.0, 0.1, 2.4), (wx, 5.95, 5.4), col((0.6, 0.82, 0.95), 0.1, emit=0.4))
    for dx in (-1.55, 1.55): cube((0.12, 0.15, 2.6), (wx + dx, 5.9, 5.4), col((0.97, 0.97, 0.97), 0.5))
    for dz in (-1.25, 1.25): cube((3.2, 0.15, 0.12), (wx, 5.9, 5.4 + dz), col((0.97, 0.97, 0.97), 0.5))
    cross = cube((0.08, 0.12, 2.4), (wx, 5.88, 5.4), col((0.97, 0.97, 0.97), 0.5)); cand("the window cross bar", "missing", hide_fn(cross))
    cc = rnd.choice([(0.85, 0.3, 0.3), (0.3, 0.5, 0.8), (0.95, 0.75, 0.25), (0.4, 0.65, 0.4)])
    for dx in (-1.9, 1.9):
        cu = cube((0.7, 0.12, 2.9), (wx + dx, 5.8, 5.3), col(cc, 0.8))
        if dx > 0: cand("one curtain colour", "colour", recolor_fn(cu, other(cc)))
    pot_plant(wx + j(0.8), 5.6, 4.1, 0.6, flower=rnd.random() < 0.5)
    # counter + drawers + knobs
    counter = (0.92, 0.92, 0.9) if rnd.random() < 0.5 else (0.45, 0.6, 0.75)
    cube((14, 1.6, 2.0), (0, 5.1, 1.0), col(counter, 0.6)); cube((14.3, 1.8, 0.15), (0, 5.0, 2.07), col((0.3, 0.3, 0.32), 0.3))
    for d in range(6):
        x = -5.8 + d * 2.3
        cube((2.0, 0.06, 1.5), (x, 4.28, 1.0), col(counter, 0.5))
        kn = sph(0.08, (x, 4.2, 1.45), col(METAL, 0.3, metal=0.6), seg=10)
        if d in (1, 4): cand("a drawer knob", "missing", hide_fn(kn))
    # stove pots
    for k, x in enumerate((-4.6, -2.6)):
        pcol = rnd.choice([(0.85, 0.25, 0.2), (0.25, 0.45, 0.75), (0.25, 0.25, 0.28)])
        pot = cyl(0.55, 0.6, (x, 5.0, 2.45), col(pcol, 0.4)); lid = cyl(0.57, 0.06, (x, 5.0, 2.78), col(pcol, 0.4))
        lk = sph(0.09, (x, 5.0, 2.86), col((0.15, 0.15, 0.15), 0.4), seg=10)
        for s_ in (-1, 1):
            hd = cube((0.3, 0.1, 0.08), (x + s_ * 0.7, 5.0, 2.6), col((0.15, 0.15, 0.15), 0.4))
            if s_ == 1 and k == 0: cand("a pot handle", "missing", hide_fn(hd))
        if k == 1: cand("the knob on a pot lid", "colour", recolor_fn(lk, (0.95, 0.75, 0.2)))
    # fruit bowl + kettle on counter
    bx = rnd.uniform(0.5, 2.5); torus(0.6, 0.12, (bx, 5.0, 2.35), col((0.95, 0.95, 0.92), 0.4)); cyl(0.55, 0.2, (bx, 5.0, 2.25), col((0.95, 0.95, 0.92), 0.4))
    frs = [(0.95, 0.55, 0.1), (0.85, 0.15, 0.15), (0.98, 0.88, 0.2), (0.45, 0.75, 0.2)]
    for i in range(5):
        fc = frs[i % 4]; f_ = sph(0.2, (bx - 0.4 + i * 0.2, 5.0 + (0.15 if i % 2 else -0.1), 2.5 + (0.12 if i == 2 else 0)), col(fc, 0.5), seg=12)
        if i == 3: cand("one fruit in the bowl", "colour", recolor_fn(f_, other(fc)))
    kt = empty("kettle", (rnd.uniform(3.8, 5.2), 5.0, 2.15)); kc = pc()
    sph(0.5, (0, 0, 0.4), col(kc, 0.3, metal=0.3), kt, scale=(1, 1, 0.85)); spout = cyl(0.07, 0.5, (-0.55, 0, 0.55), col(kc, 0.3), kt, rot=(0, R(-50), 0), v=8)
    torus(0.28, 0.05, (0, 0, 0.9), col((0.15, 0.15, 0.15), 0.4), kt, rot=(R(90), 0, 0))
    cand("the kettle spout", "missing", hide_fn(spout))
    # shelves with jars + hanging cups
    for sy, sz in ((5.8, 7.1),):
        cube((8, 0.7, 0.12), (j(1.5) - 1, sy, sz), col(WOOD, 0.8))
    jx0 = -4.5
    for i in range(6):
        jc = rnd.choice([(0.85, 0.3, 0.25), (0.95, 0.8, 0.25), (0.35, 0.6, 0.85), (0.4, 0.7, 0.4)])
        jar = cyl(0.28, 0.65, (jx0 + i * 0.75, 5.8, 7.5), col((0.85, 0.92, 0.95), 0.1)); lid = cyl(0.3, 0.12, (jx0 + i * 0.75, 5.8, 7.88), col(jc, 0.5))
        if i == 2: cand("one jar lid colour", "colour", recolor_fn(lid, other(jc)))
        if i == 4: cand("one jar on the shelf", "missing", hide_fn(jar, lid))
    for i in range(4):
        ucol = pc(); cx = -4.2 + i * 1.0
        cyl(0.02, 0.3, (cx, 5.7, 6.85), col(METAL, 0.3), v=6)
        cup = cyl(0.22, 0.38, (cx, 5.65, 6.45), col(ucol, 0.5)); torus(0.12, 0.035, (cx + 0.25, 5.65, 6.45), col(ucol, 0.5), rot=(R(90), 0, 0))
        if i == 1: cand("one hanging cup colour", "colour", recolor_fn(cup, other(ucol)))
    # fridge with magnets
    fx = rnd.choice([-8.6, 8.6]); fz = 0
    cube((2.4, 1.8, 5.6), (fx, 5.0, 2.8), col((0.95, 0.95, 0.96), 0.3)); cube((2.42, 1.82, 0.05), (fx, 5.0, 3.8), col((0.7, 0.7, 0.72), 0.3))
    hnd = cube((0.1, 0.12, 1.2), (fx + (0.9 if fx < 0 else -0.9), 4.05, 4.7), col(METAL, 0.3, metal=0.6))
    cand("the fridge door handle", "missing", hide_fn(hnd))
    for i in range(5):
        mc = pc(); mg = sph(0.12, (fx - 0.7 + (i % 3) * 0.6, 4.08, 4.6 + (i // 3) * 0.7 - 1.3 * (i % 2) * 0), col(mc, 0.5), scale=(1, 0.4, 1), seg=10)
        if i == 2: cand("one fridge magnet colour", "colour", recolor_fn(mg, other(mc)))
        if i == 4: cand("one fridge magnet", "missing", hide_fn(mg))
    # wall clock
    ck = empty("clock", (-fx * 0.75, 5.95, 7.4)); ckc = pc()
    cyl(0.75, 0.1, (0, 0, 0), col(ckc, 0.5), ck, rot=(R(90), 0, 0)); cyl(0.65, 0.12, (0, -0.02, 0), col((0.98, 0.98, 0.96), 0.5), ck, rot=(R(90), 0, 0))
    hh = empty("hourhand", (0, -0.1, 0), ck); cube((0.06, 0.03, 0.35), (0, 0, 0.15), INK, hh); hh.rotation_euler = (0, R(rnd.choice([60, 120, 210, 300])), 0)
    mh = empty("minhand", (0, -0.11, 0), ck); cube((0.04, 0.03, 0.5), (0, 0, 0.22), INK, mh)
    cand("the clock's hour hand points somewhere else", "turned", rot_fn(hh, 1, 90))
    # table in front with plates, teapot, chairs
    tx = j(1.0); cyl(2.2, 0.12, (tx, 0.5, 1.6), col(WOOD, 0.7)); cyl(0.18, 1.55, (tx, 0.5, 0.8), col(DARKWOOD, 0.7))
    clothc = rnd.choice([(0.85, 0.25, 0.25), (0.25, 0.45, 0.8), (0.35, 0.65, 0.4)])
    cyl(2.25, 0.03, (tx, 0.5, 1.67), col((0.97, 0.97, 0.95), 0.8))
    for a in range(4):
        ang = a * math.pi / 2 + 0.5; px, py = tx + math.cos(ang) * 1.4, 0.5 + math.sin(ang) * 1.4
        cyl(0.42, 0.05, (px, py, 1.71), col((0.98, 0.98, 0.98), 0.3)); rim = torus(0.34, 0.03, (px, py, 1.74), col(clothc, 0.5))
        if a == 1: cand("the coloured rim on one plate", "colour", recolor_fn(rim, other(clothc)))
    tp = empty("teapot", (tx + 0.2, 0.4, 1.7)); tpc = pc()
    sph(0.45, (0, 0, 0.38), col(tpc, 0.4), tp, scale=(1.1, 1, 0.85)); tlid = sph(0.12, (0, 0, 0.8), col(other(tpc), 0.4), tp, seg=10)
    cyl(0.07, 0.45, (-0.55, 0, 0.45), col(tpc, 0.4), tp, rot=(0, R(-45), 0), v=8); torus(0.22, 0.05, (0.5, 0, 0.45), col(tpc, 0.4), tp, rot=(R(90), 0, 0))
    cand("the teapot lid knob", "missing", hide_fn(tlid))
    for a in (0, 1):
        chx = tx + (-2.9 if a == 0 else 2.9); chc = pc()
        cube((1.0, 1.0, 0.12), (chx, 0.5, 1.0), col(chc, 0.7)); cube((0.12, 1.0, 1.4), (chx + (-0.5 if a == 0 else 0.5), 0.5, 1.7), col(chc, 0.7))
        for lx in (-0.4, 0.4):
            for ly in (-0.4, 0.4): cyl(0.05, 1.0, (chx + lx, 0.5 + ly, 0.5), col(DARKWOOD, 0.7), v=6)
    # rug, cat, people
    rugc = [pc(), (0.97, 0.95, 0.9)]
    for s in range(7):
        rs = cube((0.8, 2.4, 0.02), (tx - 2.4 + s * 0.8, -2.2, 0.02), col(rugc[s % 2], 0.9))
        if s == 2: cand("one rug stripe colour", "colour", recolor_fn(rs, other(rugc[0])))
    cat_at(tx + rnd.choice([-1.5, 1.5]), -2.4, 0.03, rz=rnd.choice([20, 160]))
    crowd([tx - 4.6, tx + 4.6], 1.6, hats=(None, "beanie"), poses=("hold", "wave", "think"))
    dog_at(-tx * 0.5 + rnd.choice([-4.5, 4.5]), -2.0, rz=rnd.choice([0, 180]))
    view((j(0.8), -8.0, 4.8 + j(0.3)), (0, 3.5, 3.0), 24, fill=50)

# =========================================================================================== BEACH
def build_beach():
    world(sky=(0.45, 0.72, 0.98), strength=0.7, sun=3.4, sun_rot=(45, 0, rnd.choice([-40, 40])))
    ground((0.93, 0.84, 0.6), bump=0.2)
    cube((400, 200, 0.2), (0, 108, 0.05), bumpy(mat("seaw", (0.1, 0.5, 0.72), 0.15), 1.5, 0.15))
    cube((400, 0.6, 0.06), (0, 8.2, 0.12), col((0.97, 0.98, 1.0), 0.6))   # foam line
    sky_bits(n_birds=6)
    # boat with sail + island
    bx = rnd.uniform(-10, 10); boat = empty("boat", (bx, 22, 0.1)); bc = pc()
    cube((3.2, 1.0, 0.6), (0, 0, 0.3), col(bc, 0.6), boat); cyl(0.06, 3.2, (0, 0, 2.0), col(WOOD, 0.7), boat, v=8)
    sail_c = rnd.choice([(0.97, 0.97, 0.95), (0.95, 0.4, 0.3), (0.95, 0.85, 0.3)])
    sail = prism("sail", 0.05, 1.8, 2.6, (0.15, 0, 0.7), col(sail_c, 0.7), boat); sail.rotation_euler = (R(90), 0, R(90))
    cand("the boat's sail colour", "colour", recolor_fn(sail, other(sail_c)))
    flag = cube((0.5, 0.03, 0.3), (0.28, 0, 3.45), col((0.85, 0.2, 0.2), 0.6), boat); cand("the flag on the boat", "missing", hide_fn(flag))
    sph(9, (-bx * 1.4 + j(4), 70, -5), col((0.35, 0.6, 0.3), 0.9), scale=(2.2, 1, 0.8), seg=20)
    # palm trees
    for k, (px, py) in enumerate([(rnd.choice([-12, 12]), 6.0), (rnd.uniform(-8, 8), 12)]):
        pt = empty("palm%d" % k, (px, py, 0)); lean = j(10)
        for s in range(6): cyl(0.28 - s * 0.02, 1.1, (s * 0.12, 0, 0.55 + s * 1.0), col((0.6, 0.45, 0.3), 0.9), pt, rot=(0, R(lean), 0), v=10)
        for l in range(6):
            a = l / 6 * 2 * math.pi; lf = sph(1.3, (0.7 + math.cos(a) * 1.2, math.sin(a) * 1.2, 6.2), col((0.3, 0.6, 0.3), 0.8), pt, scale=(1.4, 0.4, 0.12), seg=12)
            lf.rotation_euler = (R(-20 * math.sin(a)), R(20 * math.cos(a)), a)
        for c in range(3):
            co = sph(0.22, (0.5 + (c - 1) * 0.35, -0.2, 5.75), col((0.45, 0.3, 0.15), 0.8), pt, seg=10)
            if c == 1 and k == 0: cand("one coconut on the palm tree", "missing", hide_fn(co))
    # umbrellas + towels
    xs = sorted(rnd.sample([-9.0, -5.5, -2.0, 2.0, 5.5, 9.0], 4))
    for k, x in enumerate(xs):
        y = rnd.uniform(2.5, 5.0); uc = rnd.choice([(0.9, 0.25, 0.25), (0.25, 0.5, 0.85), (0.95, 0.75, 0.2), (0.4, 0.7, 0.4)])
        cyl(0.05, 3.0, (x, y, 1.5), col((0.95, 0.95, 0.95), 0.4), v=8)
        cone(1.6, 0.05, 0.7, (x, y, 3.1), col(uc, 0.6), v=16)
        top = sph(0.1, (x, y, 3.48), col(other(uc), 0.5), seg=10)
        if k == 1: cand("the ball on top of an umbrella", "colour", recolor_fn(top, other(uc)))
        tc = [pc(), (0.97, 0.97, 0.95)]
        for s in range(4):
            ts = cube((0.45, 2.0, 0.03), (x + 1.1 + s * 0.45, y - 0.6, 0.03), col(tc[s % 2], 0.9))
            if s == 2 and k == 2: cand("one towel stripe colour", "colour", recolor_fn(ts, other(tc[0])))
    # sandcastle
    sx = rnd.uniform(-3, 3); sand = (0.88, 0.75, 0.48)
    cube((2.2, 1.6, 0.8), (sx, -3.6, 0.4), col(sand, 0.95))
    for k, dx in enumerate((-1.0, 1.0)):
        cyl(0.4, 1.4, (sx + dx, -3.6, 0.7), col(sand, 0.95)); cone(0.45, 0, 0.6, (sx + dx, -3.6, 1.7), col(sand, 0.95))
        cyl(0.02, 0.8, (sx + dx, -3.6, 2.3), col(WOOD, 0.7), v=6)
        fc = rnd.choice([(0.9, 0.2, 0.2), (0.2, 0.45, 0.85)]); fl = cube((0.35, 0.02, 0.22), (sx + dx + 0.18, -3.6, 2.55), col(fc, 0.6))
        if k == 0: cand("one sandcastle flag colour", "colour", recolor_fn(fl, other(fc)))
        else: cand("one sandcastle flag", "missing", hide_fn(fl))
    door = cube((0.4, 0.05, 0.45), (sx, -4.42, 0.25), col((0.6, 0.48, 0.3), 0.9)); cand("the sandcastle door", "missing", hide_fn(door))
    # buckets, ball, crabs, starfish, shells
    for k in range(2):
        bkc = pc(); bx2 = sx + (2.2 if k == 0 else -2.4)
        cone(0.32, 0.25, 0.5, (bx2, -4.2, 0.25), col(bkc, 0.5)); hd = torus(0.3, 0.025, (bx2, -4.2, 0.5), col(bkc, 0.5), rot=(R(90), 0, 0))
        if k == 0: cand("a bucket handle", "missing", hide_fn(hd))
    ball = empty("ball", (rnd.choice([-5.5, 5.5]), -4.8, 0.45))
    bcs = [pc(), (0.97, 0.97, 0.95), pc()]
    sph(0.45, (0, 0, 0), col(bcs[1], 0.4), ball, seg=16)
    for s_ in (-1, 1): sph(0.2, (0, s_ * 0.36, 0), col(bcs[0], 0.4), ball, scale=(1, 0.3, 1), seg=12)
    band = torus(0.45, 0.06, (0, 0, 0), col(bcs[2], 0.4), ball, rot=(R(90), 0, 0)); cand("the stripe on the beach ball", "colour", recolor_fn(band, other(bcs[2])))
    for k in range(3):
        cx = rnd.uniform(-7, 7); crab = empty("crab%d" % k, (cx, rnd.uniform(-6.5, -5.0), 0)); cc = (0.9, 0.25, 0.15)
        sph(0.3, (0, 0, 0.2), col(cc, 0.5), crab, scale=(1.3, 1, 0.6), seg=12)
        eyes = [sph(0.06, (dx, -0.2, 0.45), (col((1, 1, 1), 0.3)), crab, seg=8) for dx in (-0.12, 0.12)]
        for dx in (-0.12, 0.12): cyl(0.02, 0.2, (dx, -0.15, 0.35), col(cc, 0.5), crab, v=6)
        for s_ in (-1, 1): sph(0.12, (s_ * 0.5, -0.15, 0.25), col(cc, 0.5), crab, scale=(1.3, 1, 0.8), seg=10)
        if k == 0: cand("one crab eye", "missing", hide_fn(eyes[1]))
        if k == 1: cand("one crab claw colour", "colour", recolor_fn(crab.children[-1], (0.95, 0.75, 0.2)))
    for k in range(2):
        st = empty("star%d" % k, (rnd.uniform(-6, 6), rnd.uniform(-6, -2), 0.03)); stc = rnd.choice([(0.95, 0.55, 0.3), (0.9, 0.35, 0.5)])
        for a in range(5): cube((0.5, 0.14, 0.06), (math.cos(a * 1.2566) * 0.22, math.sin(a * 1.2566) * 0.22, 0), col(stc, 0.7), st, rot=(0, 0, a * 1.2566))
        if k == 0: cand("one starfish colour", "colour", (lambda st=st, c=other(stc): [recolor_fn(q, c)() for q in st.children]))
    shell = sph(0.18, (rnd.uniform(-4, 4), -5.6, 0.08), col((0.98, 0.85, 0.8), 0.5), scale=(1, 0.8, 0.5), seg=10)
    cand("a seashell on the sand", "appeared", appear_fn(shell))
    crowd(rnd.sample([-7.5, -4.5, 4.5, 7.5], 3), rnd.uniform(-0.5, 1.0), hats=("straw", None, "cap"), poses=("wave", "cheer", "stand", "point"))
    view((j(1.6), -15.0, 4.6 + j(0.4)), (0, 4.0, 2.0), 32)

# =========================================================================================== FARM
def build_farm():
    world(sky=(0.55, 0.75, 0.95), strength=0.6, sun=3.0, sun_rot=(50, 0, rnd.choice([-30, 30])))
    ground((0.45, 0.62, 0.3), bump=0.2); hills((0.42, 0.58, 0.35), ring=170, n=10, seed=SPEC["seed"]); sky_bits()
    cube((60, 3, 0.04), (0, -1.0, 0.02), col((0.65, 0.52, 0.35), 0.95))   # dirt path
    # barn
    bx = rnd.choice([-6.5, 6.5]); barn = empty("barn", (bx, 11, 0)); red = rnd.choice([(0.72, 0.2, 0.17), (0.75, 0.3, 0.2)])
    cube((6.5, 5, 4.2), (0, 0, 2.1), col(red, 0.8), barn); prism("barnroof", 7.1, 5.6, 2.4, (0, 0, 4.2), col((0.35, 0.3, 0.3), 0.7), barn)
    cube((2.4, 0.1, 2.8), (0, -2.53, 1.4), col((0.95, 0.95, 0.92), 0.7), barn)
    for d in (1, -1): cube((0.14, 0.12, 3.4), (0, -2.6, 1.4), col((0.95, 0.95, 0.92), 0.7), barn, rot=(0, R(d * 40), 0))
    loft = cube((1.0, 0.1, 0.9), (0, -2.55, 4.6), col((0.25, 0.2, 0.18), 0.8), barn)
    cand("the small loft window on the barn", "missing", hide_fn(loft))
    # silo + windmill
    sx = -bx * 0.3 + j(1); cyl(1.2, 7, (sx, 14, 3.5), col((0.75, 0.78, 0.8), 0.5, metal=0.3)); sph(1.2, (sx, 14, 7), col((0.6, 0.62, 0.66), 0.4), scale=(1, 1, 0.6))
    wm = empty("windmill", (-bx * 1.3, 16, 0)); cone(1.0, 0.5, 8, (0, 0, 4), col((0.9, 0.88, 0.85), 0.7), wm)
    hub = empty("hub", (0, -0.7, 7.6), wm); hub.rotation_euler = (0, R(rnd.uniform(0, 90)), 0)
    for a in range(4): cube((0.4, 0.06, 2.8), (0, 0, 1.4), col((0.95, 0.95, 0.95), 0.6), empty("bl%d" % a, (0, 0, 0), hub)).parent.rotation_euler = (0, R(a * 90), 0)
    cand("the windmill blades are turned", "turned", rot_fn(hub, 1, 45))
    # fence
    for k in range(14):
        x = -13 + k * 2.0
        post = cube((0.18, 0.18, 1.3), (x, 4.5, 0.65), col((0.92, 0.9, 0.85), 0.7))
        if k == 9: cand("one fence post", "missing", hide_fn(post))
    for z in (0.5, 1.0): cube((26, 0.08, 0.14), (0, 4.5, z), col((0.92, 0.9, 0.85), 0.7))
    # cows (spots) + sheep + chickens behind/in front of the fence
    for k in range(2):
        cw = empty("cow%d" % k, (rnd.uniform(-9, 9), rnd.uniform(6.5, 8.5), 0)); cw.rotation_euler = (0, 0, R(rnd.choice([0, 180]) + j(15)))
        sph(0.8, (0, 0, 1.4), col((0.97, 0.96, 0.94), 0.8), cw, scale=(1.5, 0.85, 0.8), seg=16); sph(0.45, (-1.25, 0, 1.75), col((0.97, 0.96, 0.94), 0.8), cw, seg=14)
        sph(0.25, (-1.55, -0.05, 1.6), col((0.95, 0.7, 0.7), 0.6), cw, seg=10)
        for hx in (-0.2, 0.2): cone(0.06, 0, 0.25, (-1.25, hx, 2.25), col((0.95, 0.92, 0.8), 0.5), cw, v=8)
        for lx in (-0.7, 0.7):
            for ly in (-0.35, 0.35): cyl(0.13, 1.0, (lx, ly, 0.5), col((0.97, 0.96, 0.94), 0.8), cw, v=8)
        for s in range(3):
            sp = sph(0.28, (j(0.6), -0.62, 1.4 + j(0.2)), col((0.12, 0.1, 0.1), 0.8), cw, scale=(1, 0.3, 0.8), seg=10)
            if s == 1 and k == 0: cand("a black spot on a cow", "missing", hide_fn(sp))
        bell = sph(0.12, (-1.0, -0.1, 1.2), col((0.95, 0.8, 0.2), 0.3, metal=0.5), cw, seg=10)
        if k == 1: cand("the bell on a cow", "missing", hide_fn(bell))
    for k in range(3):
        sh_ = empty("sheep%d" % k, (rnd.uniform(-11, 11), rnd.uniform(1.6, 2.8), 0)); sh_.rotation_euler = (0, 0, R(rnd.choice([0, 180])))
        for c in range(6): sph(0.35, (j(0.35), j(0.2), 0.9 + j(0.15)), col((0.97, 0.97, 0.95), 0.95), sh_, seg=12)
        face = sph(0.24, (-0.6, 0, 1.0), col((0.15, 0.13, 0.12), 0.7), sh_, scale=(1.1, 0.9, 1), seg=12)
        for lx in (-0.3, 0.3): cyl(0.06, 0.6, (lx, 0, 0.3), col((0.15, 0.13, 0.12), 0.7), sh_, v=6)
        if k == 0: cand("one sheep's face colour", "colour", recolor_fn(face, (0.97, 0.95, 0.9)))
    for k in range(4):
        b, bk = bird_small(rnd.uniform(-8, 8), rnd.uniform(-5.5, -3.0), 0, c=rnd.choice([(0.97, 0.95, 0.9), (0.75, 0.45, 0.25)]), tag="hen%d" % k)
        b.scale = (1.4,) * 3; b.rotation_euler = (0, 0, R(rnd.choice([0, 180])))
        comb = sph(0.06, (-0.22, 0, 0.53), col((0.9, 0.15, 0.15), 0.6), b, scale=(1.4, 0.6, 1), seg=8)
        if k == 0: cand("the red comb on a hen", "missing", hide_fn(comb))
        if k == 2: cand("a hen's beak colour", "colour", recolor_fn(bk, (0.2, 0.2, 0.2)))
    # haystacks, tractor, sunflowers, scarecrow, well
    for k in range(2): cyl(0.9, 1.3, (bx * 0.4 + k * 2.1 - 1, 8.5, 0.65), col((0.92, 0.78, 0.35), 0.95), rot=(R(90), 0, 0))
    tr = empty("tractor", (rnd.choice([-5, 5]), -1.0, 0)); tc = rnd.choice([(0.25, 0.55, 0.3), (0.85, 0.25, 0.2), (0.3, 0.45, 0.8)])
    cube((2.4, 1.4, 1.0), (0, 0, 1.2), col(tc, 0.5), tr); cube((1.1, 1.3, 1.3), (0.6, 0, 2.3), col(tc, 0.5), tr)
    cube((0.05, 1.1, 0.9), (0.05, 0, 2.35), col((0.6, 0.8, 0.95), 0.1), tr)
    for wx, r in ((-0.8, 0.55), (0.8, 0.85)):
        for wy in (-0.8, 0.8): cyl(r, 0.4, (wx, wy, r), col((0.1, 0.1, 0.1), 0.7), tr, rot=(R(90), 0, 0)); cyl(r * 0.45, 0.42, (wx, wy, r), col((0.95, 0.8, 0.2), 0.5), tr, rot=(R(90), 0, 0))
    pipe = cyl(0.08, 1.0, (-0.8, 0, 2.2), col((0.2, 0.2, 0.2), 0.4), tr, v=8); cand("the exhaust pipe on the tractor", "missing", hide_fn(pipe))
    lamp = sph(0.14, (-1.22, -0.45, 1.4), col((1, 0.95, 0.7), 0.3, emit=0.5), tr, seg=10); cand("a tractor headlight", "colour", recolor_fn(lamp, (0.2, 0.2, 0.2)))
    for k in range(5):
        x = -tr.location.x * 1.3 + (k - 2) * 0.9; h = rnd.uniform(1.6, 2.4)
        cyl(0.05, h, (x, -3.0, h / 2), col((0.3, 0.55, 0.25), 0.8), v=6)
        pet = cyl(0.38, 0.06, (x, -3.06, h), col((0.98, 0.8, 0.15), 0.6), rot=(R(80), 0, 0), v=14)
        ctr = cyl(0.18, 0.08, (x, -3.12, h), col((0.4, 0.25, 0.12), 0.8), rot=(R(80), 0, 0), v=12)
        if k == 3: cand("the centre of one sunflower", "colour", recolor_fn(ctr, (0.98, 0.8, 0.15)))
    sc_ = empty("scarecrow", (bx * -0.9, 7.0, 0)); cyl(0.08, 3, (0, 0, 1.5), col(WOOD, 0.8), sc_, v=8); cube((2.0, 0.12, 0.12), (0, 0, 2.2), col(WOOD, 0.8), sc_)
    cube((0.9, 0.5, 1.0), (0, 0, 2.0), col((0.35, 0.5, 0.75), 0.9), sc_); sph(0.35, (0, 0, 2.9), col((0.92, 0.82, 0.55), 0.9), sc_, seg=12)
    sch = cyl(0.55, 0.05, (0, 0, 3.15), col((0.85, 0.72, 0.4), 0.9), sc_); cyl(0.3, 0.35, (0, 0, 3.32), col((0.85, 0.72, 0.4), 0.9), sc_)
    cand("the scarecrow's hat", "missing", hide_fn(sch, sc_.children[-1]))
    cr = bird_small(0.6, 0, 2.3, c=(0.12, 0.12, 0.14), tag="crow")[0]; cr.parent = sc_; cand("a crow on the scarecrow", "appeared", appear_fn(cr))
    crowd(rnd.sample([-7.5, -2.5, 2.5, 7.5], 2), -1.2, hats=("straw", "cap"), poses=("wave", "hold", "point"))
    if rnd.random() < 0.7: dog_at(rnd.uniform(-2, 2), -5.0, rz=rnd.choice([0, 180]))
    view((j(1.6), -15.5, 4.6 + j(0.4)), (0, 4.5, 2.2), 32)

# =========================================================================================== SNOW (winter village)
def build_snow():
    world(sky=(0.55, 0.68, 0.88), strength=0.5, sun=1.9, sun_rot=(50, 0, rnd.choice([-30, 30])))
    ground((0.86, 0.89, 0.95), bump=0.25); hills((0.9, 0.92, 0.96), ring=170, n=10, seed=SPEC["seed"])
    for k in range(rnd.choice([3, 4])):
        x = -10 + k * (20 / 3) + j(0.8); h = rnd.uniform(3.0, 3.8); wall = rnd.choice([(0.7, 0.45, 0.3), (0.55, 0.35, 0.25), (0.85, 0.75, 0.6), (0.6, 0.3, 0.25)])
        house(x, 10.5, w=4.6, d=3.6, h=h, wall=wall, roof=(0.95, 0.96, 0.98), door=(0.35, 0.2, 0.12), name="cab%d" % k)
        for dx in (-1.53, 1.53):
            wl = cube((0.88, 0.08, 0.78), (x + dx, 8.66, h * 0.6), col((1, 0.85, 0.45), 0.3, emit=0.8))
            if dx > 0 and k == 1: cand("a window light is off", "colour", recolor_fn(wl, (0.25, 0.28, 0.35)))
        ch = cube((0.6, 0.6, 1.4), (x + 1.2, 11, h + 1.2), col((0.55, 0.3, 0.25), 0.8))
        if k == 0:
            smoke = [sph(0.35 + s * 0.12, (x + 1.2 + s * 0.3, 11, h + 2.3 + s * 0.6), col((0.85, 0.85, 0.88), 0.9), seg=12) for s in range(3)]
            cand("the smoke from a chimney", "missing", hide_fn(*smoke))
        wr = torus(0.35, 0.1, (x, 8.64, 1.6 + 0.85), col((0.2, 0.5, 0.25), 0.8), rot=(R(90), 0, 0))
        if k == 2: cand("the wreath on a door", "missing", hide_fn(wr))
    # string lights between two poles
    for x in (-12.5, 12.5): cyl(0.08, 4.5, (x, 6.5, 2.25), col((0.25, 0.2, 0.18), 0.7), v=8)
    bulbs = [(0.95, 0.25, 0.25), (0.25, 0.75, 0.35), (0.25, 0.5, 0.95), (0.98, 0.8, 0.2)]
    for b in range(24):
        x = -12 + b * (24 / 23); z = 4.3 - 0.9 * math.sin(math.pi * b / 23)
        bl = sph(0.13, (x, 6.5, z), col(bulbs[b % 4], 0.3, emit=1.2), seg=10)
        if b == 13: cand("one light bulb colour", "colour", recolor_fn(bl, bulbs[(b + 1) % 4], emit=1.2))
    # pine trees with ornaments
    for k, (tx, ty, s) in enumerate([(-14, 4, 0.9), (14, 4.5, 1.0), (rnd.uniform(-4, 4), 15, 1.1)]):
        tree(tx, ty, s, leaf=(0.2, 0.42, 0.3), pine=True)
        for o in range(6):
            a = o * 1.05 + k; rr = 1.6 * s * (1 - (o % 3) * 0.25); zz = (3.6 + (o % 3) * 1.5) * s
            oc = bulbs[(o + k) % 4]; orn = sph(0.18 * s, (tx + math.cos(a) * rr, ty + math.sin(a) * rr - 0.3, zz - 0.5), col(oc, 0.3, metal=0.3), seg=10)
            if k == 0 and o == 2: cand("one ornament on a tree", "colour", recolor_fn(orn, bulbs[(o + k + 2) % 4]))
            if k == 1 and o == 4: cand("one ornament on a tree", "missing", hide_fn(orn))
    # snowmen
    for k, x in enumerate(rnd.sample([-6.0, -2.5, 2.5, 6.0], 2)):
        sm = empty("snowman%d" % k, (x, rnd.uniform(-0.5, 1.5), 0)); w = col((0.98, 0.98, 1.0), 0.7)
        sph(0.9, (0, 0, 0.8), w, sm); sph(0.65, (0, 0, 2.0), w, sm); sph(0.45, (0, 0, 2.95), w, sm)
        nose = cone(0.08, 0, 0.5, (0, -0.65, 2.95), col((0.95, 0.5, 0.1), 0.6), sm, rot=(R(90), 0, 0), v=8)
        for dx in (-0.15, 0.15): sph(0.05, (dx, -0.4, 3.1), INK, sm, seg=8)
        bts = [sph(0.07, (0, -0.63 + abs(b - 1) * 0.03, 2.25 - b * 0.25), INK, sm, seg=8) for b in range(3)]
        scc = rnd.choice([(0.85, 0.2, 0.2), (0.2, 0.45, 0.85), (0.3, 0.65, 0.35)]); scarf = torus(0.48, 0.1, (0, 0, 2.55), col(scc, 0.8), sm)
        hat = rnd.random() < 0.5
        if hat: cyl(0.5, 0.05, (0, 0, 3.35), BLACK, sm); cyl(0.32, 0.55, (0, 0, 3.65), BLACK, sm)
        for s_ in (-1, 1): cyl(0.04, 1.1, (s_ * 0.9, 0, 2.2), col(DARKWOOD, 0.8), sm, rot=(0, R(s_ * 55), 0), v=6)
        if k == 0: cand("the snowman's carrot nose", "missing", hide_fn(nose)); cand("a snowman button", "missing", hide_fn(bts[1]))
        else: cand("the snowman's scarf colour", "colour", recolor_fn(scarf, other(scc)))
    # presents + sled
    for k in range(3):
        gx = rnd.uniform(-2, 2) + (k - 1) * 0.9; gc = pc(); rc = other(gc); s = rnd.uniform(0.5, 0.75)
        cube((s, s, s), (gx, -3.0 + j(0.2), s / 2), col(gc, 0.6))
        rb = cube((s + 0.02, 0.12, s + 0.02), (gx, -3.0, s / 2), col(rc, 0.5))
        if k == 1: cand("the ribbon colour on a present", "colour", recolor_fn(rb, other(rc)))
    sl = empty("sled", (rnd.choice([-3.8, 3.8]), -4.0, 0)); slc = pc()
    for dy in (-0.45, 0.45): cube((2.2, 0.08, 0.08), (0, dy, 0.08), col(METAL, 0.3, metal=0.6), sl)
    cube((1.8, 1.0, 0.1), (0, 0, 0.35), col(slc, 0.6), sl); rope = torus(0.3, 0.03, (-1.3, 0, 0.3), col((0.9, 0.8, 0.5), 0.8), sl)
    cand("the sled's rope", "missing", hide_fn(rope))
    crowd(rnd.sample([-8.5, -4.2, 4.2, 8.5], 3), 3.0, hats=("beanie", "beanie", None), poses=("cheer", "wave", "point"))
    dog_at(rnd.uniform(-1.5, 1.5), -5.2, rz=rnd.choice([0, 180]))
    for k in range(2): tree(rnd.choice([-1, 1]) * rnd.uniform(9, 12), rnd.uniform(-1, 1), 0.6, leaf=(0.2, 0.42, 0.3), pine=True)
    view((j(1.2), -13.0, 4.2 + j(0.3)), (0, 4.0, 2.2), 30)

# =========================================================================================== CAMP (night)
def build_camp():
    world(sky=(0.08, 0.12, 0.28), strength=0.9, sun=1.6, sun_rot=(55, 0, rnd.choice([-30, 30])), sun_col=(0.75, 0.82, 1.0))
    ground((0.25, 0.38, 0.22), bump=0.25); hills((0.12, 0.2, 0.18), ring=150, n=10, seed=SPEC["seed"])
    moon = sph(2.2, (rnd.choice([-12, 12]), 60, 18), col((1, 0.97, 0.85), 0.5, emit=2.0), seg=24)
    for k in range(28):
        st = sph(0.13, (rnd.uniform(-30, 30), 59, rnd.uniform(9, 22)), col((1, 1, 0.95), 0.3, emit=3.0), seg=8)
        if k == 5: cand("one star in the sky", "missing", hide_fn(st))
    sh_star = sph(0.18, (rnd.uniform(-15, 15), 59, rnd.uniform(15, 20)), col((1, 1, 0.95), 0.3, emit=3.0), seg=8)
    cand("an extra star in the sky", "appeared", appear_fn(sh_star))
    # lake with canoe
    cube((40, 14, 0.1), (j(4), 20, 0.05), col((0.12, 0.2, 0.38), 0.1))
    ca = empty("canoe", (rnd.uniform(-8, 8), 18, 0.1)); cac = rnd.choice([(0.85, 0.35, 0.2), (0.85, 0.75, 0.25)])
    sph(0.6, (0, 0, 0.2), col(cac, 0.6), ca, scale=(4, 1, 0.5), seg=16); pad = cube((0.12, 0.1, 2.0), (0.8, 0, 0.9), col(WOOD, 0.7), ca, rot=(0, R(35), 0))
    cand("the paddle in the canoe", "missing", hide_fn(pad))
    trees([(-16, 9, 1.0), (16, 10, 1.1), (-10, 14, 1.2), (11, 15, 0.9), (0, 28, 1.3)], leaf=(0.12, 0.28, 0.2), pine=True)
    # owl on a stump
    ow = empty("owl", (rnd.choice([-11, 11]), 5.5, 0)); cyl(0.6, 1.2, (0, 0, 0.6), col((0.45, 0.32, 0.2), 0.9), ow)
    owc = (0.55, 0.42, 0.3); sph(0.45, (0, 0, 1.6), col(owc, 0.8), ow, scale=(1, 0.9, 1.2), seg=14)
    eyes = [sph(0.14, (dx, -0.38, 1.85), col((1, 0.85, 0.2), 0.3, emit=0.6), ow, seg=10) for dx in (-0.17, 0.17)]
    for dx in (-0.17, 0.17): sph(0.06, (dx, -0.5, 1.85), INK, ow, seg=8)
    for dx in (-0.25, 0.25): cone(0.08, 0, 0.2, (dx, 0, 2.25), col(owc, 0.8), ow, v=8)
    cand("one of the owl's eyes", "colour", recolor_fn(eyes[0], owc))
    # tents
    for k, x in enumerate(rnd.sample([-8, -4, 4, 8], 2)):
        tc = rnd.choice([(0.9, 0.5, 0.15), (0.25, 0.5, 0.8), (0.3, 0.6, 0.35), (0.85, 0.25, 0.25)])
        tent = prism("tent%d" % k, 3.0, 3.2, 2.3, (x, 7.0, 0), col(tc, 0.8)); tent.rotation_euler = (0, 0, R(90 + j(15)))
        door = prism("tdoor%d" % k, 1.2, 0.05, 1.5, (x, 5.38, 0.01), col((0.15, 0.12, 0.1), 0.8))
        flag = cube((0.4, 0.03, 0.25), (x + 0.2, 7.0, 2.75), col(other(tc), 0.6)); cyl(0.02, 0.6, (x, 7.0, 2.6), col(WOOD, 0.7), v=6)
        if k == 0: cand("the flag on a tent", "missing", hide_fn(flag))
        else: cand("one tent colour", "colour", recolor_fn(tent, other(tc)))
    # campfire with logs + flames + light
    fx = j(1.5); fire = empty("fire", (fx, 1.5, 0))
    for a in range(5): cyl(0.13, 1.4, (math.cos(a * 1.26) * 0.3, math.sin(a * 1.26) * 0.3, 0.2), col((0.4, 0.26, 0.15), 0.9), fire, rot=(R(75), 0, a * 1.26), v=8)
    for k, (dx, h) in enumerate(((0, 1.2), (-0.25, 0.8), (0.25, 0.9))):
        cone(0.35 - k * 0.07, 0, h, (dx, 0, 0.4 + h / 2), col((1, 0.55 if k else 0.8, 0.1), 0.5, emit=4.0), fire, v=12)
    for a in range(8): sph(0.25, (math.cos(a * 0.785) * 1.0, math.sin(a * 0.785) * 1.0, 0.12), col((0.5, 0.5, 0.52), 0.9), fire, scale=(1, 1, 0.6), seg=10)
    bpy.ops.object.light_add(type="POINT", location=(fx, 1.5, 1.6)); L = bpy.context.object; L.data.energy = 900; L.data.color = (1, 0.6, 0.3); L.data.shadow_soft_size = 0.6
    # lanterns + people + marshmallows
    for k, x in enumerate((fx - 3.5, fx + 3.8)):
        ln = empty("lantern%d" % k, (x, rnd.uniform(-0.5, 0.5), 0)); cyl(0.25, 0.08, (0, 0, 0.04), col((0.2, 0.2, 0.22), 0.4), ln)
        glow = cyl(0.2, 0.45, (0, 0, 0.3), col((1, 0.85, 0.45), 0.3, emit=3.0), ln); cone(0.27, 0.05, 0.2, (0, 0, 0.62), col((0.2, 0.2, 0.22), 0.4), ln)
        torus(0.12, 0.02, (0, 0, 0.8), col((0.2, 0.2, 0.22), 0.4), ln, rot=(R(90), 0, 0))
        if k == 0: cand("one lantern is off", "colour", recolor_fn(glow, (0.3, 0.3, 0.32)))
    ppl = crowd([fx - 2.2, fx + 2.2, fx + rnd.choice([-5.8, 5.8])], 1.3, hats=("beanie", None, "cap"), poses=("hold", "hold", "wave"))
    for k, p in enumerate(ppl[:2]):
        stk = cyl(0.025, 1.6, (0.3 * (1 if k == 0 else -1), -0.9, 1.0), col(WOOD, 0.7), p["root"], rot=(R(-60), R(20 * (1 if k == 0 else -1)), 0), v=6)
        mm = sph(0.1, (0.55 * (1 if k == 0 else -1), -1.55, 1.38), col((0.98, 0.97, 0.93), 0.6), p["root"], scale=(1, 1, 1.3), seg=10)
        if k == 0: cand("a marshmallow on a stick", "missing", hide_fn(mm))
    # guitar + backpack in front
    g = empty("guitar", (rnd.choice([-3, 3]), -3.8, 0.1)); g.rotation_euler = (0, R(-90), R(j(30)))
    gc = rnd.choice([(0.75, 0.45, 0.2), (0.6, 0.2, 0.2)]); sph(0.45, (0, 0, 0), col(gc, 0.5), g, scale=(1, 0.3, 1), seg=14); sph(0.35, (0, 0, 0.6), col(gc, 0.5), g, scale=(1, 0.3, 1), seg=14)
    hole = cyl(0.14, 0.05, (0, -0.15, 0.25), INK, g, rot=(R(90), 0, 0)); cube((0.14, 0.1, 1.2), (0, 0, 1.4), col(DARKWOOD, 0.6), g)
    cand("the sound hole on the guitar", "missing", hide_fn(hole))
    bp = empty("backpack", (-g.location.x * 1.6, -3.5, 0)); bpc = pc()
    cube((0.8, 0.5, 1.0), (0, 0, 0.5), col(bpc, 0.8), bp); pk = cube((0.6, 0.12, 0.45), (0, -0.3, 0.35), col(other(bpc), 0.8), bp)
    cand("the pocket on the backpack", "colour", recolor_fn(pk, bpc))
    view((j(1.4), -13.5, 4.4 + j(0.4)), (0, 4.0, 2.0), 30, fill=140)

# =========================================================================================== PLAYGROUND (park)
def build_playground():
    world(sky=(0.5, 0.75, 0.98), strength=0.65, sun=3.0, sun_rot=(50, 0, rnd.choice([-35, 35])))
    ground((0.38, 0.62, 0.3), bump=0.2); hills((0.4, 0.6, 0.38), ring=170, n=9, seed=SPEC["seed"]); sky_bits(n_birds=3)
    trees([(-15, 12, 1.1), (15, 12, 1.2), (-8, 20, 1.3), (9, 22, 1.2), (0, 30, 1.5)])
    # kites
    for k in range(2):
        kx, kz = rnd.uniform(-9, 9), rnd.uniform(9, 12); kc = pc()
        kite = cube((1.2, 0.05, 1.2), (kx, 16, kz), col(kc, 0.6), rot=(0, R(45), 0))
        cube((0.05, 0.06, 1.65), (kx, 15.95, kz), col(other(kc), 0.6), rot=(0, R(45), 0))
        for b in range(3):
            bw = cube((0.3, 0.05, 0.12), (kx + 0.2 * b, 16, kz - 1.1 - b * 0.55), col((0.95, 0.3, 0.3) if b % 2 else (0.98, 0.85, 0.2), 0.6), rot=(0, R(30 * (-1) ** b), 0))
            if b == 1 and k == 0: cand("one bow on a kite tail", "missing", hide_fn(bw))
        if k == 1: cand("one kite colour", "colour", recolor_fn(kite, other(kc)))
    # slide
    sx = rnd.choice([-7, 7]); sl = empty("slide", (sx, 8, 0)); slc = rnd.choice([(0.95, 0.35, 0.3), (0.3, 0.55, 0.9), (0.98, 0.75, 0.2)])
    for lx in (-0.6, 0.6): cyl(0.07, 3.4, (lx, 1.2, 1.7), col(METAL, 0.3, metal=0.5), sl, v=8)
    for r in range(5):
        rung = cube((1.2, 0.08, 0.08), (0, 1.2, 0.5 + r * 0.6), col(METAL, 0.3, metal=0.5), sl)
        if r == 2: cand("a rung on the slide ladder", "missing", hide_fn(rung))
    cube((1.4, 1.2, 0.12), (0, 0.6, 3.2), col(slc, 0.5), sl); ch = cube((1.2, 4.2, 0.1), (0, -1.6, 1.6), col(slc, 0.4), sl, rot=(R(-42), 0, 0))
    roof = prism("sroof", 1.6, 1.4, 0.8, (0, 0.6, 4.6), col(other(slc), 0.6), sl)
    for lx in (-0.65, 0.65):
        for ly in (0.05, 1.15): cyl(0.05, 1.4, (lx, ly, 3.9), col(METAL, 0.3, metal=0.5), sl, v=6)
    cand("the roof colour on the slide", "colour", recolor_fn(roof, slc))
    # swings
    sw = empty("swings", (-sx * 0.35, 9, 0))
    for lx in (-2.4, 2.4):
        for d in (-1, 1): cyl(0.08, 3.8, (lx + d * 0.6, 0, 1.8), col(METAL, 0.3, metal=0.5), sw, rot=(0, R(d * 10), 0), v=8)
    cyl(0.08, 4.8, (0, 0, 3.6), col(METAL, 0.3, metal=0.5), sw, rot=(0, R(90), 0), v=8)
    for k, lx in enumerate((-1.2, 1.2)):
        for d in (-0.3, 0.3): cyl(0.02, 2.4, (lx + d, 0, 2.4), col((0.3, 0.3, 0.32), 0.4), sw, v=6)
        scc = pc(); seat = cube((0.8, 0.4, 0.08), (lx, 0, 1.2), col(scc, 0.5), sw)
        if k == 1: cand("one swing seat colour", "colour", recolor_fn(seat, other(scc)))
    # fountain + pond with ducks
    fx = j(2); ft = empty("fountain", (fx, 4.2, 0))
    cyl(2.0, 0.6, (0, 0, 0.3), col((0.75, 0.75, 0.78), 0.6), ft); cyl(1.8, 0.1, (0, 0, 0.58), col((0.35, 0.6, 0.85), 0.1), ft)
    cyl(0.25, 1.5, (0, 0, 1.2), col((0.75, 0.75, 0.78), 0.6), ft); cyl(0.9, 0.25, (0, 0, 1.9), col((0.75, 0.75, 0.78), 0.6), ft)
    spray = cone(0.35, 0.05, 0.8, (0, 0, 2.4), col((0.7, 0.85, 1.0), 0.1), ft); cand("the water spray on top of the fountain", "missing", hide_fn(spray))
    for k in range(2):
        b, bk = bird_small(math.cos(k * 2.5) * 1.2, math.sin(k * 2.5) * 1.2 - 0.3, 0.6, c=(0.98, 0.95, 0.9), tag="duck%d" % k); b.parent = ft; b.location = (math.cos(k * 2.5) * 1.2, math.sin(k * 2.5) * 1.2 - 0.3, 0.6)
        if k == 0: cand("one duck's beak colour", "colour", recolor_fn(bk, (0.2, 0.2, 0.2)))
    # ice-cream cart
    ix = rnd.choice([-4.5, 4.5]); ic = empty("cart", (ix, 0.5, 0)); icc = rnd.choice([(0.98, 0.92, 0.8), (0.75, 0.88, 0.98)])
    cube((2.2, 1.2, 1.2), (0, 0, 1.0), col(icc, 0.6), ic)
    for wx in (-0.8, 0.8): cyl(0.35, 0.15, (wx, -0.62, 0.35), col((0.15, 0.15, 0.15), 0.7), ic, rot=(R(90), 0, 0))
    cyl(0.04, 2.0, (0, 0, 2.6), col(METAL, 0.3), ic, v=6); umc = pc(); cone(1.4, 0.05, 0.5, (0, 0, 3.7), col(umc, 0.6), ic, v=16)
    scoops = [(0.95, 0.6, 0.7), (0.55, 0.35, 0.2), (0.98, 0.95, 0.85)]
    for s in range(3):
        cone(0.12, 0.02, 0.4, (-0.6 + s * 0.6, -0.1, 1.8), col((0.85, 0.65, 0.35), 0.8), ic, rot=(R(180), 0, 0), v=10)
        scp = sph(0.15, (-0.6 + s * 0.6, -0.1, 2.06), col(scoops[s], 0.6), ic, seg=10)
        if s == 1: cand("one ice-cream scoop colour", "colour", recolor_fn(scp, (0.5, 0.75, 0.4)))
    stripe = cube((2.22, 1.22, 0.18), (0, 0, 1.3), col(umc, 0.6), ic); cand("the stripe on the ice-cream cart", "missing", hide_fn(stripe))
    # balloons, benches, flowers, people
    bx = -ix * 0.6; bcs = []
    for b in range(4):
        bc = pc(); a = b * 0.6 - 0.9
        cyl(0.01, 1.6, (bx + math.sin(a) * 0.3, 0.6, 2.4), col((0.9, 0.9, 0.9)), v=6)
        bl = sph(0.3, (bx + math.sin(a) * 0.6, 0.6, 3.3 + (b % 2) * 0.35), col(bc, 0.35), scale=(1, 1, 1.2), seg=14)
        if b == 2: cand("one balloon colour", "colour", recolor_fn(bl, other(bc)))
    for k in range(5):
        pot_plant(-10 + k * 5 + j(0.8), 6.2, 0, 1.0, flower=True, tag="bed%d" % k)
    crowd(rnd.sample([-8.5, -6.0, -1.8, 1.8, 6.0, 8.5], 4), -2.4, hats=("cap", None, "straw", None), poses=("cheer", "wave", "point", "stand"))
    dog_at(rnd.uniform(-3, 3), -5.8, rz=rnd.choice([0, 180]))
    view((j(1.6), -15.5, 4.6 + j(0.4)), (0, 4.0, 2.2), 32)

# =========================================================================================== TOY ROOM (kid's bedroom)
def build_toyroom():
    world(sky=(0.9, 0.88, 0.85), strength=0.4, sun=1.5, sun_rot=(55, 0, -25))
    ground((0.75, 0.58, 0.4), bump=0.05)
    wallc = rnd.choice([(0.75, 0.85, 0.95), (0.98, 0.88, 0.82), (0.85, 0.95, 0.85), (0.95, 0.92, 0.75)])
    cube((30, 0.4, 10), (0, 6.2, 5), col(wallc, 0.9)); cube((0.4, 20, 10), (-11, -2, 5), col(wallc, 0.9)); cube((0.4, 20, 10), (11, -2, 5), col(wallc, 0.9))
    # wall stars/shapes (paper decorations)
    for k in range(6):
        dc = pc(); sx_, sz_ = rnd.uniform(-9, 9), rnd.uniform(6.8, 8.8)
        dec = cyl(0.25, 0.05, (sx_, 5.97, sz_), col(dc, 0.6), rot=(R(90), 0, 0), v=5 if k % 2 else 3)
        if k == 2: cand("one paper shape on the wall", "colour", recolor_fn(dec, other(dc)))
        if k == 4: cand("one paper shape on the wall", "missing", hide_fn(dec))
    # window (night outside) with moon
    wx = rnd.choice([-3.5, 3.5])
    cube((2.8, 0.1, 2.2), (wx, 5.95, 5.4), col((0.12, 0.18, 0.4), 0.2, emit=0.4))
    sph(0.35, (wx + 0.6, 5.9, 5.9), col((1, 0.97, 0.8), 0.4, emit=2.0), scale=(1, 0.2, 1), seg=14)
    for dx in (-1.45, 1.45): cube((0.12, 0.15, 2.4), (wx + dx, 5.9, 5.4), col((0.97, 0.97, 0.97), 0.5))
    for dz in (-1.15, 1.15): cube((3.0, 0.15, 0.12), (wx, 5.9, 5.4 + dz), col((0.97, 0.97, 0.97), 0.5))
    ws = sph(0.08, (wx - 0.7, 5.88, 6.0), col((1, 1, 0.9), 0.3, emit=3.0), scale=(1, 0.3, 1), seg=8); cand("a star outside the window", "missing", hide_fn(ws))
    # bookshelf with many coloured books
    bsx = -wx * 1.3; cube((3.6, 1.0, 5.2), (bsx, 5.5, 2.6), col(WOOD, 0.8))
    for r in range(4):
        cube((3.3, 0.9, 0.08), (bsx, 5.2, 0.4 + r * 1.25), col(DARKWOOD, 0.8))
        x0 = bsx - 1.5
        for b in range(9):
            bc = pc(); h = rnd.uniform(0.7, 1.05)
            bk = cube((0.3, 0.7, h), (x0 + b * 0.34, 5.1, 0.45 + r * 1.25 + h / 2), col(bc, 0.6))
            if r == 1 and b == 4: cand("one book colour on the shelf", "colour", recolor_fn(bk, other(bc)))
            if r == 2 and b == 6: cand("one book on the shelf", "missing", hide_fn(bk))
    # bed with pillow + blanket pattern
    bdx = wx * 1.7; cube((3.4, 5.0, 0.9), (bdx, 3.2, 0.6), col((0.97, 0.97, 0.95), 0.8)); cube((3.6, 0.3, 2.0), (bdx, 5.7, 1.0), col(DARKWOOD, 0.8))
    blc = pc(); cube((3.5, 3.3, 0.2), (bdx, 2.4, 1.15), col(blc, 0.8))
    for d in range(3):
        dot = cyl(0.22, 0.04, (bdx - 1.0 + d * 1.0, 2.0, 1.27), col((0.97, 0.97, 0.95), 0.7), v=14)
        if d == 1: cand("one dot on the blanket", "missing", hide_fn(dot))
    pil = sph(0.6, (bdx, 4.9, 1.25), col((0.98, 0.98, 0.98), 0.8), scale=(1.6, 0.8, 0.45), seg=14)
    # teddy bear on the bed
    td = empty("teddy", (bdx + 0.6, 4.4, 1.1)); tc = rnd.choice([(0.7, 0.48, 0.28), (0.85, 0.75, 0.55)])
    sph(0.45, (0, 0, 0.5), col(tc, 0.9), td, scale=(1, 0.9, 1.1), seg=14); sph(0.33, (0, 0, 1.15), col(tc, 0.9), td, seg=14)
    ears = [sph(0.12, (dx, 0, 1.42), col(tc, 0.9), td, seg=10) for dx in (-0.25, 0.25)]
    sph(0.12, (0, -0.28, 1.1), col((0.95, 0.88, 0.75), 0.8), td, seg=10); sph(0.04, (0, -0.39, 1.14), INK, td, seg=8)
    for dx in (-0.12, 0.12): sph(0.035, (dx, -0.29, 1.25), INK, td, seg=8)
    btc = rnd.choice([(0.85, 0.2, 0.25), (0.25, 0.45, 0.85)]); bow = sph(0.1, (0, -0.33, 0.85), col(btc, 0.6), td, scale=(2, 0.6, 1), seg=10)
    cand("the teddy bear's bow tie colour", "colour", recolor_fn(bow, other(btc))); cand("one teddy bear ear", "missing", hide_fn(ears[0]))
    # rug + block tower + train + ball + rocket + drum
    rugc = pc(); cyl(3.4, 0.03, (0, -1.5, 0.02), col(rugc, 0.9), v=40); cyl(2.4, 0.035, (0, -1.5, 0.03), col((0.97, 0.95, 0.9), 0.9), v=40)
    ring = cyl(1.4, 0.04, (0, -1.5, 0.04), col(other(rugc), 0.9), v=40); cand("the inner ring of the round rug", "colour", recolor_fn(ring, rugc))
    tx = rnd.uniform(-1.8, -0.8)
    for lvl, n in enumerate((3, 2, 1)):
        for b in range(n):
            bc = pc(); blk = cube((0.55, 0.55, 0.55), (tx - (n - 1) * 0.3 + b * 0.6, -1.0, 0.3 + lvl * 0.56), col(bc, 0.5))
            if lvl == 1 and b == 0: cand("one toy block colour", "colour", recolor_fn(blk, other(bc)))
    trn = empty("train", (rnd.uniform(0.8, 2.0), -2.2, 0)); trc = pc()
    cube((1.0, 0.6, 0.6), (0, 0, 0.45), col(trc, 0.5), trn); cube((0.5, 0.6, 0.5), (0.35, 0, 1.0), col(trc, 0.5), trn)
    chim = cyl(0.12, 0.4, (-0.3, 0, 0.95), col((0.15, 0.15, 0.15), 0.5), trn, v=10); cand("the chimney on the toy train", "missing", hide_fn(chim))
    for wx2 in (-0.3, 0.3):
        for wy in (-0.32, 0.32):
            wh = cyl(0.18, 0.08, (wx2, wy, 0.18), col((0.95, 0.8, 0.2), 0.5), trn, rot=(R(90), 0, 0))
            if wx2 > 0 and wy < 0: cand("one wheel colour on the toy train", "colour", recolor_fn(wh, (0.85, 0.2, 0.2)))
    car_ = empty("wagon", (trn.location.x + 1.3, -2.2, 0)); cube((0.9, 0.55, 0.45), (0, 0, 0.4), col(other(trc), 0.5), car_)
    for wx2 in (-0.28, 0.28):
        for wy in (-0.3, 0.3): cyl(0.15, 0.08, (wx2, wy, 0.16), col((0.15, 0.15, 0.15), 0.5), car_, rot=(R(90), 0, 0))
    ball = sph(0.4, (rnd.choice([-4.2, 4.2]), -3.6, 0.4), col(pc(), 0.4), seg=16); cand("a ball on the floor", "appeared", appear_fn(ball))
    rk = empty("rocket", (rnd.choice([-5.5, 5.5]), 0.5, 0)); rkc = pc()
    cyl(0.3, 1.4, (0, 0, 0.9), col((0.95, 0.95, 0.95), 0.4), rk); cone(0.3, 0, 0.6, (0, 0, 1.9), col(rkc, 0.5), rk)
    for a in range(3): cube((0.05, 0.45, 0.5), (math.cos(a * 2.09) * 0.32, math.sin(a * 2.09) * 0.32, 0.4), col(rkc, 0.5), rk, rot=(0, 0, a * 2.09 + R(90)))
    win = cyl(0.12, 0.05, (0, -0.3, 1.2), col((0.4, 0.75, 0.95), 0.2), rk, rot=(R(90), 0, 0)); cand("the round window on the toy rocket", "missing", hide_fn(win))
    dr = empty("drum", (-rk.location.x * 0.75, -3.5, 0)); drc = pc()
    cyl(0.5, 0.6, (0, 0, 0.3), col(drc, 0.5), dr); cyl(0.52, 0.04, (0, 0, 0.62), col((0.97, 0.95, 0.9), 0.6), dr)
    for s_ in (-1, 1): cyl(0.03, 0.8, (s_ * 0.3, -0.1, 0.72), col(WOOD, 0.6), dr, rot=(R(80), R(s_ * 30), 0), v=6)
    zig = torus(0.5, 0.04, (0, 0, 0.3), col(other(drc), 0.5), dr); cand("the band around the drum", "colour", recolor_fn(zig, drc))
    lamp = empty("lamp", (bdx - 2.4 * (1 if bdx > 0 else -1), 5.2, 0)); cube((0.8, 0.8, 1.2), (0, 0, 0.6), col(WOOD, 0.8), lamp)
    cyl(0.05, 0.8, (0, 0, 1.6), col(METAL, 0.3), lamp, v=6); shade = cone(0.45, 0.25, 0.5, (0, 0, 2.15), col((1, 0.9, 0.6), 0.5, emit=1.0), lamp)
    cand("the lamp is off", "colour", recolor_fn(shade, (0.6, 0.55, 0.45)))
    tb = empty("toybox", (rk.location.x * 0.55, 3.0, 0)); tbc = pc()
    cube((1.8, 1.1, 1.0), (0, 0, 0.5), col(tbc, 0.6), tb); lidb = cube((1.9, 1.2, 0.12), (0, 0, 1.06), col(other(tbc), 0.6), tb)
    cand("the toy box lid colour", "colour", recolor_fn(lidb, tbc))
    for k in range(3): sph(0.2, (-0.5 + k * 0.5, 0, 1.3), col(pc(), 0.5), tb, seg=10)
    for k in range(4):
        bkc = pc(); fb = cube((0.8, 0.6, 0.15), (rk.location.x * 0.55 + j(0.06), 0.9, 0.08 + k * 0.16), col(bkc, 0.6), rot=(0, 0, R(j(12))))
        if k == 2: cand("one book in the pile on the floor", "colour", recolor_fn(fb, other(bkc)))
    crowd([rnd.choice([-6.0, 6.0]), rnd.choice([-1.2, 1.2]) + 0.0], 0.8, hats=(None, "cap"), poses=("cheer", "wave", "point"))
    cat_at(rnd.uniform(-2, 2) + 3.0, -4.3, rz=rnd.choice([20, 160]))
    view((j(0.8), -7.5, 4.6 + j(0.3)), (0, 3.0, 2.2), 24, fill=50)

{"market": build_market, "kitchen": build_kitchen, "beach": build_beach, "farm": build_farm, "snow": build_snow,
 "camp": build_camp, "playground": build_playground, "toyroom": build_toyroom}[THEME]()

# ---------------------------------------------------------------- render A, apply ONE change, render B
pick = SPEC.get("pick")
if pick is None: pick = rnd.randrange(len(CANDS))
label, kind, fn = CANDS[pick % len(CANDS)]
for nm in ("A", "B"):
    if nm == "B": fn()
    sc.render.filepath = os.path.join(OUT, nm + ".png"); bpy.ops.render.render(write_still=True)
json.dump({"label": label, "kind": kind, "pick": pick % len(CANDS), "n_candidates": len(CANDS), "all": [c[0] for c in CANDS], "seed": SPEC["seed"], "theme": THEME},
          open(os.path.join(OUT, "change.json"), "w"), indent=1)
print("SPOT DONE", label)
