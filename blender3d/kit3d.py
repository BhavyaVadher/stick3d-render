"""Shared 3D kit for true-story Reels (Blender 5.3). A set script imports it and only builds its own props + per-scene logic.

  import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
  from kit3d import *                      # parses argv, sets up the render, gives helpers
  world(); ground((0.35, 0.55, 0.25)); hills(); trees([(x, y, s), ...]); house(x, y)
  bob = person("bob", SHIRT_BLUE, PANTS_DARK, hat="cap")
  SHOTS = {"wide": ((cam pos start), (look-at start), (cam pos end), (look-at end)), ...}
  for i, s in each_scene():                # i, scene dict; S.f0/S.f1/S.n/S.at(x) frames of this scene
      shot(s["shot"], SHOTS)               # keys the camera (a list = several shots in one scene)
      put_person(bob, (0, 0), "-y", "wave") or hide(bob)
  finish(linear=("bob", "car"))            # interpolation fix + renders (stills / --range / full)
  KEY_OBJECTS.append(stone)                # optional: also check that key props are not cut off
Stills mode also writes stills/framing.txt: an automatic check of every visible person (cut by an edge, face in the
caption zone, overlapping) - fix every " BAD " line before asking the visual reviewer.

Command line (same for every set):
  blender -b -P blender3d/sets/<slug>.py -- stories/true/<slug>.json out/3d_<slug> [--res 0.75] [--range A B]
         [--still SCENE,FRACTION ...] [--rcyc CPU --samples 8]
Coordinates: z is up, people face -y by default (the camera usually sits at -y looking +y). 1 unit ~ 1 m; a person is ~2.9 tall
(big round head). Keep every main subject inside the vertical 9:16 frame and away from the bottom 30% (captions live there).
"""
import bpy, bmesh, json, math, os, random, sys
from mathutils import Matrix, Vector

R = math.radians
HIDE = (0, 0, -60)
PEOPLE = []          # every person(...) - used by the automatic framing check in stills mode
KEY_OBJECTS = []     # set scripts may append important props (objects) to check them too
argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
story = json.load(open(argv[0])); out = argv[1]
stills = [tuple(float(x) for x in a.split(",")) for i, a in enumerate(argv) if i > 0 and argv[i - 1] == "--still"]
res = float(argv[argv.index("--res") + 1]) if "--res" in argv else 1.0
tim = json.load(open(os.path.join(out, "timing.json"))); FPS = tim["fps"]; starts, durs = tim["starts"], tim["durs"]
TOTAL = int(round((starts[-1] + durs[-1]) * FPS))
fr = lambda T: int(round(T * FPS)) + 1
random.seed(7)

bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
sc.render.fps = FPS; sc.frame_start = 1; sc.frame_end = TOTAL
sc.render.resolution_x, sc.render.resolution_y = int(1080 * res), int(1920 * res)
for _eng in ("BLENDER_EEVEE", "BLENDER_EEVEE_NEXT"):
    try: sc.render.engine = _eng; break
    except TypeError: pass
try: sc.eevee.taa_render_samples = 24
except Exception: pass
if "--rcyc" in argv:   # cloud path (GitHub runners, no GPU): Cycles + denoise
    sc.render.engine = "CYCLES"; sc.cycles.samples = int(argv[argv.index("--samples") + 1]) if "--samples" in argv else 12; sc.cycles.use_denoising = True
    _dev = argv[argv.index("--rcyc") + 1] if len(argv) > argv.index("--rcyc") + 1 and not argv[argv.index("--rcyc") + 1].startswith("--") else "CPU"
    if _dev != "CPU":
        _pr = bpy.context.preferences.addons["cycles"].preferences; _pr.compute_device_type = _dev; _pr.get_devices()
        for _d in _pr.devices: _d.use = True
        sc.cycles.device = "GPU"
sc.view_settings.view_transform = "Standard"
sc.render.image_settings.file_format = "PNG"


# ---------------------------------------------------------------- primitives
_mats = {}
def mat(name, rgb, rough=0.7, emit=0.0, metal=0.0):
    m = bpy.data.materials.new(name); m.use_nodes = True; b = m.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = (*rgb, 1); b.inputs["Roughness"].default_value = rough; b.inputs["Metallic"].default_value = metal
    if emit: b.inputs["Emission Color"].default_value = (*rgb, 1); b.inputs["Emission Strength"].default_value = emit
    return m

def col(rgb, rough=0.7, emit=0.0, metal=0.0):
    """Cached material by colour (quick way to colour props)."""
    k = (tuple(round(c, 3) for c in rgb), rough, emit, metal)
    if k not in _mats: _mats[k] = mat("c%d" % len(_mats), rgb, rough, emit, metal)
    return _mats[k]

def bumpy(m, scale=6.0, strength=0.3):
    nt = m.node_tree; nz = nt.nodes.new("ShaderNodeTexNoise"); nz.inputs["Scale"].default_value = scale
    bp = nt.nodes.new("ShaderNodeBump"); bp.inputs["Strength"].default_value = strength
    nt.links.new(nz.outputs["Fac"], bp.inputs["Height"]); nt.links.new(bp.outputs["Normal"], nt.nodes["Principled BSDF"].inputs["Normal"])
    return m

def img_mat(name, path, strength=1.0):
    """Emissive picture material (signs, screens, maps). path = PNG made by prep_audio/tex or PIL."""
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree; b = nt.nodes["Principled BSDF"]
    t = nt.nodes.new("ShaderNodeTexImage"); t.image = bpy.data.images.load(os.path.abspath(path))
    nt.links.new(t.outputs["Color"], b.inputs["Base Color"]); nt.links.new(t.outputs["Color"], b.inputs["Emission Color"])
    b.inputs["Emission Strength"].default_value = strength; return m

def put(o, m, smooth=True, parent=None):
    if m: o.data.materials.append(m)
    if smooth and hasattr(o.data, "polygons"):
        for p in o.data.polygons: p.use_smooth = True
    if parent: o.parent = parent
    return o

def cube(size, loc, m, parent=None, rot=(0, 0, 0)):
    bpy.ops.mesh.primitive_cube_add(size=1, location=loc, rotation=rot); o = bpy.context.object; o.scale = size; return put(o, m, False, parent)

def cyl(r, d, loc, m, parent=None, rot=(0, 0, 0), v=20):
    bpy.ops.mesh.primitive_cylinder_add(vertices=v, radius=r, depth=d, location=loc, rotation=rot); return put(bpy.context.object, m, True, parent)

def cone(r1, r2, d, loc, m, parent=None, rot=(0, 0, 0), v=20):
    bpy.ops.mesh.primitive_cone_add(vertices=v, radius1=r1, radius2=r2, depth=d, location=loc, rotation=rot); return put(bpy.context.object, m, True, parent)

def sph(r, loc, m, parent=None, scale=(1, 1, 1), seg=24):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=seg, ring_count=seg // 2, radius=r, location=loc); o = bpy.context.object; o.scale = scale; return put(o, m, True, parent)

def torus(R_, r, loc, m, parent=None, rot=(0, 0, 0)):
    bpy.ops.mesh.primitive_torus_add(major_radius=R_, minor_radius=r, location=loc, rotation=rot); return put(bpy.context.object, m, True, parent)

def empty(name, loc=(0, 0, 0), parent=None):
    e = bpy.data.objects.new(name, None); bpy.context.collection.objects.link(e); e.location = loc
    if parent: e.parent = parent
    return e

def text(body, loc, size, m, parent=None, rot=(R(90), 0, 0)):
    """3D text standing up, readable from -y. Use for signs/labels in the world (on-screen stickers come from compose.py)."""
    bpy.ops.object.text_add(location=loc, rotation=rot); t = bpy.context.object
    t.data.body = body; t.data.size = size; t.data.extrude = 0.02; t.data.align_x = "CENTER"; t.data.materials.append(m)
    if parent: t.parent = parent
    return t

def mesh_obj(name, bm, m):
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free(); o = bpy.data.objects.new(name, me); bpy.context.collection.objects.link(o); o.data.materials.append(m); return o

def prism(name, w, d, h, loc, m, parent=None):
    """Triangular roof/gable: base w (x) by d (y), ridge height h along y."""
    bm = bmesh.new(); x, y = w / 2, d / 2
    vs = [bm.verts.new(v) for v in ((-x, -y, 0), (x, -y, 0), (0, -y, h), (-x, y, 0), (x, y, 0), (0, y, h))]
    for f in ((0, 1, 2), (5, 4, 3), (0, 3, 4, 1), (1, 4, 5, 2), (2, 5, 3, 0)): bm.faces.new([vs[i] for i in f])
    o = mesh_obj(name, bm, m); o.location = loc
    if parent: o.parent = parent
    return o


# ---------------------------------------------------------------- animation
def show(o, f, vis):
    o.hide_render = not vis; o.hide_viewport = not vis; o.keyframe_insert("hide_render", frame=f); o.keyframe_insert("hide_viewport", frame=f)

def showg(o, f, vis):
    """Show/hide an object and all its children from frame f on."""
    for q in [o] + list(o.children_recursive): show(q, f, vis)

def key(o, f, *paths):
    for p in paths: o.keyframe_insert(p, frame=f)

def place(o, f, loc, rz=None):
    o.location = loc; key(o, f, "location")
    if rz is not None: o.rotation_euler = (0, 0, rz); key(o, f, "rotation_euler")

def move(o, a, b, p0, p1, rz=None):
    """Linear move from p0 (frame a) to p1 (frame b). Name the object in finish(linear=...) or it eases."""
    place(o, a, p0, rz); place(o, b, p1, rz)

FACE = {"-y": 0.0, "+y": math.pi, "-x": R(-90), "+x": R(90), "-x-y": R(-45), "+x-y": R(45), "-x+y": R(-135), "+x+y": R(135)}


# ---------------------------------------------------------------- world, ground, scenery
def world(sky=(0.45, 0.68, 0.95), strength=0.6, sun=3.0, sun_rot=(48, 0, -30), sun_col=(1, 0.95, 0.85), night=False):
    w = bpy.data.worlds.new("w"); sc.world = w; w.use_nodes = True; bg = w.node_tree.nodes["Background"]
    if night: sky, strength, sun, sun_col = (0.05, 0.08, 0.2), 0.5, 1.2, (0.7, 0.8, 1)
    bg.inputs["Color"].default_value = (*sky, 1); bg.inputs["Strength"].default_value = strength
    bpy.ops.object.light_add(type="SUN", location=(0, 0, 50), rotation=tuple(R(a) for a in sun_rot)); s = bpy.context.object
    s.data.energy = sun; s.data.color = sun_col
    return bg, s

def ground(rgb=(0.35, 0.55, 0.25), bump=0.25, z=0.0):
    """Big flat ground. grass (0.35,0.55,0.25) | desert (0.56,0.27,0.11) | snow (0.92,0.94,0.97) | city (0.5,0.5,0.52)."""
    bpy.ops.mesh.primitive_plane_add(size=3000, location=(0, 0, z)); return put(bpy.context.object, bumpy(mat("ground", rgb, 0.95), 0.6, bump), False)

def sea(rgb=(0.1, 0.35, 0.55), z=0.0):
    bpy.ops.mesh.primitive_plane_add(size=3000, location=(0, 0, z)); return put(bpy.context.object, bumpy(mat("sea", rgb, 0.15), 1.5, 0.15), False)

def hills(rgb=(0.4, 0.5, 0.33), ring=240, n=10, seed=3):
    rnd = random.Random(seed); m = mat("hill", rgb, 0.95)
    for k in range(n):
        a = k / n * 2 * math.pi + rnd.uniform(-0.2, 0.2); r = rnd.uniform(55, 80); d = ring + rnd.uniform(-20, 30)
        sph(r, (math.cos(a) * d, math.sin(a) * d, -r * 0.55), m, scale=(1.6, 1, 0.6), seg=24)

_TRUNK = _LEAF = None
def tree(x, y, s=1.4, leaf=(0.35, 0.48, 0.3), trunk=(0.55, 0.4, 0.28), pine=False):
    """Round cartoon tree (or pine). Keep trees >12 units from every camera and out of camera sight lines."""
    t = col(trunk, 0.8); l = col(leaf, 0.9)
    cyl(0.25 * s, 5 * s, (x, y, 2.5 * s), t, v=10)
    if pine:
        for k in range(3): cone(2.2 * s * (1 - k * 0.25), 0, 3 * s, (x, y, (3.5 + k * 1.6) * s), l, v=12)
    else:
        for dx, dy, dz in ((0, 0, 5.2), (-1.2, 0.3, 4.4), (1.1, -0.2, 4.6)): sph(1.8 * s, (x + dx * s, y + dy, dz * s), l, scale=(1.2, 1, 0.75), seg=12)

def trees(pts, **kw):
    for p in pts: tree(*p, **kw)

def house(x, y, w=6.0, d=4.5, h=3.0, wall=(0.92, 0.88, 0.8), roof=(0.75, 0.3, 0.25), door=(0.45, 0.3, 0.2), rz=0.0, name="house"):
    """Simple house facing -y (door on the -y side). Returns its root (move/rotate the root)."""
    root = empty(name, (x, y, 0)); root.rotation_euler = (0, 0, rz)
    cube((w, d, h), (0, 0, h / 2), col(wall, 0.8), root)
    prism(name + "roof", w + 0.6, d + 0.6, h * 0.55, (0, 0, h), col(roof, 0.7), root).rotation_euler = (0, 0, R(90)) if w < d else (0, 0, 0)
    cube((1.0, 0.1, 1.9), (0, -d / 2 - 0.03, 0.95), col(door, 0.7), root)
    for dx in (-w / 3, w / 3): cube((0.9, 0.1, 0.8), (dx, -d / 2 - 0.03, h * 0.6), col((0.55, 0.75, 0.9), 0.2), root)
    return root

def car(name, body=(0.7, 0.2, 0.2), rz=0.0):
    """Small car/truck facing +x, ~4.5 long. Returns root; animate with move()/place()."""
    root = empty(name, HIDE); root.rotation_euler = (0, 0, rz); b = col(body, 0.5)
    cube((4.4, 1.9, 0.9), (0, 0, 0.95), b, root); cube((2.2, 1.7, 0.8), (-0.3, 0, 1.8), b, root)
    cube((0.05, 1.5, 0.6), (0.82, 0, 1.8), col((0.6, 0.8, 0.95), 0.1), root)
    for x in (-1.4, 1.4):
        for y in (-0.95, 0.95): cyl(0.45, 0.3, (x, y, 0.45), col((0.08, 0.08, 0.08), 0.6), root, rot=(R(90), 0, 0))
    return root

def sign(name, label, loc, w=2.4, h=1.0, board=(0.95, 0.92, 0.8), ink=(0.1, 0.1, 0.1), post=True, parent=None, rz=0.0):
    """Wooden sign with 3D text, readable from -y."""
    root = empty(name, loc, parent); root.rotation_euler = (0, 0, rz)
    if post: cyl(0.08, 2.0, (0, 0.05, 1.0), col((0.45, 0.32, 0.2), 0.8), root, v=8)
    cube((w, 0.1, h), (0, 0, 2.0 if post else 0), col(board, 0.7), root)
    text(label, (0, -0.07, (2.0 if post else 0) - h * 0.22), h * 0.45, col(ink, 0.5), root)
    return root


# ---------------------------------------------------------------- people (big round head, stick arms), face -y
SKIN, INK = mat("skin", (0.98, 0.76, 0.6), 0.5), mat("ink", (0.02, 0.02, 0.03), 0.3)
BOOT = mat("boot", (0.12, 0.08, 0.06), 0.6)
SHIRT_BLUE, SHIRT_RED, SHIRT_WHITE, SHIRT_GREEN = col((0.3, 0.45, 0.7), 0.8), col((0.7, 0.25, 0.2), 0.8), col((0.92, 0.92, 0.9), 0.8), col((0.3, 0.5, 0.3), 0.8)
KHAKI, NAVY, GREY, BLACK = col((0.55, 0.48, 0.3), 0.8), col((0.15, 0.2, 0.35), 0.8), col((0.5, 0.5, 0.52), 0.8), col((0.1, 0.1, 0.12), 0.7)
PANTS_DARK, PANTS_BROWN, PANTS_KHAKI = col((0.2, 0.22, 0.28), 0.8), col((0.35, 0.28, 0.2), 0.8), col((0.45, 0.4, 0.26), 0.8)

def person(name, shirt, pants, hat=None, hat_col=(0.42, 0.34, 0.2), moustache=False, hair=None, skin=None, bun=False, dress=False):
    """hat: None | 'slouch' (soldier/outback) | 'straw' | 'cap' (officer/peaked) | 'top' (top hat) | 'helmet' | 'beanie'.
    hair: rgb for a hair cap (when no hat); bun=True adds a bun; dress=True = skirt instead of trousers.
    Returns a dict used by put_person/pose_at/hide."""
    sk = SKIN if skin is None else col(skin, 0.5)
    root = empty(name, HIDE)
    if dress: cone(0.62, 0.36, 0.95, (0, 0, 0.62), shirt, root)
    for s_ in (-1, 1):
        cyl(0.13, 0.85, (s_ * 0.16, 0, 0.45), pants if not dress else sk, root, v=12); sph(0.15, (s_ * 0.16, -0.08, 0.05), BOOT, root, scale=(1, 1.5, 0.6), seg=12)
    cyl(0.38, 0.85, (0, 0, 1.25), shirt, root); sph(0.38, (0, 0, 1.66), shirt, root, scale=(1, 0.9, 0.4))
    if not dress: cyl(0.395, 0.09, (0, 0, 0.88), BOOT, root)
    nk = empty(name + "_neck", (0, 0, 1.72), root)
    sph(0.55, (0, 0, 0.45), sk, nk, scale=(1, 0.95, 1))
    for dx in (-0.19, 0.19): sph(0.075, (dx, -0.5, 0.5), INK, nk, seg=12)
    brows = [cube((0.15, 0.03, 0.03), (dx, -0.5, 0.64), INK, nk) for dx in (-0.19, 0.19)]
    for dx in (-0.3, 0.3): sph(0.08, (dx, -0.44, 0.36), col((1, 0.6, 0.55), 0.6), nk, scale=(1, 0.4, 0.7), seg=12)
    smile = torus(0.12, 0.022, (0, -0.5, 0.3), INK, nk, rot=(R(80), 0, 0))
    bm = bmesh.new(); bm.from_mesh(smile.data); bmesh.ops.delete(bm, geom=[v for v in bm.verts if v.co.y > 0.005], context="VERTS"); bm.to_mesh(smile.data); bm.free()
    mo = sph(0.07, (0, -0.51, 0.24), INK, nk, scale=(1, 0.4, 1.25), seg=12); mf = cube((0.18, 0.03, 0.03), (0, -0.51, 0.27), INK, nk)
    if moustache: cube((0.3, 0.06, 0.06), (0, -0.53, 0.36), col((0.3, 0.18, 0.1), 0.7), nk)
    hc = col(hat_col, 0.8)
    if hat == "slouch" or hat == "straw":
        hc = col((0.9, 0.78, 0.45), 0.8) if hat == "straw" else hc
        cyl(0.8, 0.05, (0, 0, 0.88), hc, nk, v=32); cyl(0.44, 0.38, (0, 0, 1.06), hc, nk); cyl(0.45, 0.08, (0, 0, 0.94), BOOT, nk)
    elif hat == "cap":
        cyl(0.5, 0.22, (0, 0, 0.95), hc, nk); cyl(0.56, 0.06, (0, 0, 1.08), hc, nk); sph(0.3, (0, -0.42, 0.86), BLACK, nk, scale=(1, 0.8, 0.15), seg=12)
    elif hat == "top":
        cyl(0.7, 0.05, (0, 0, 0.9), hc, nk, v=32); cyl(0.4, 0.7, (0, 0, 1.25), hc, nk)
    elif hat == "helmet":
        sph(0.6, (0, 0, 0.75), hc, nk, scale=(1, 1, 0.65)); cyl(0.72, 0.04, (0, 0, 0.72), hc, nk, v=32)
    elif hat == "beanie":
        sph(0.57, (0, 0, 0.62), hc, nk, scale=(1, 1, 0.75))
    elif hair is not None:
        hcol = col(hair, 0.8); sph(0.575, (0, 0.04, 0.55), hcol, nk, scale=(1, 0.98, 0.88))
        if bun: sph(0.22, (0, 0.38, 0.95), hcol, nk)
    sh = {}
    for side, dx in (("L", -0.44), ("R", 0.44)):
        e = empty(name + "_sh" + side, (dx, 0, 1.6), root); cyl(0.09, 0.68, (0, 0, -0.34), shirt, e, v=12); sph(0.11, (0, 0, -0.72), sk, e, seg=12); sh[side] = e
    d = {"name": name, "root": root, "neck": nk, "brows": brows, "mouth": {"smile": smile, "o": mo, "flat": mf}, "sh": sh}
    PEOPLE.append(d)
    return d

POSES = {   # (L shoulder deg xyz, R shoulder deg xyz, neck deg xyz, mouth, brow lift, brow tilt)
    "stand":  ((0, 10, 0), (0, -10, 0), (0, 0, 0), "smile", 0, 0),
    "wave":   ((0, 10, 0), (0, -150, 0), (0, 0, 0), "smile", 0.03, 0),
    "cheer":  ((0, 150, 0), (0, -150, 0), (-8, 0, 0), "o", 0.05, 0),
    "brave":  ((0, 35, 0), (0, -35, 0), (-5, 0, 0), "smile", 0.03, 0),
    "no":     ((-25, 40, 0), (-25, -40, 0), (0, 0, 0), "flat", 0.0, -4),
    "think":  ((0, 10, 0), (-140, -25, 0), (6, 0, 8), "flat", 0.02, 6),
    "sad":    ((0, 5, 0), (0, -5, 0), (18, 0, 0), "flat", 0.0, 12),
    "aim":    ((-72, 22, 0), (-72, -22, 0), (10, 0, 0), "flat", 0.0, 8),
    "hold":   ((-60, 15, 0), (-60, -15, 0), (5, 0, 0), "smile", 0, 0),
    "scared": ((-150, 25, 0), (-150, -25, 0), (8, 0, 0), "o", 0.06, 14),
    "shock":  ((-20, 60, 0), (-20, -60, 0), (-6, 0, 0), "o", 0.08, 0),
    "point":  ((0, 10, 0), (-95, -10, 0), (0, 0, 0), "o", 0.04, 0),
    "angry":  ((-30, 30, 0), (-30, -30, 0), (4, 0, 0), "flat", -0.03, -14),
}

def pose_at(p, f, name):
    l, r, n, m, lift, tilt = POSES[name]
    for e, v in ((p["sh"]["L"], l), (p["sh"]["R"], r), (p["neck"], n)):
        e.rotation_euler = tuple(R(a) for a in v); key(e, f, "rotation_euler")
    for b, s_ in zip(p["brows"], (-1, 1)):
        b.location.z = 0.64 + lift; b.rotation_euler = (0, R(tilt * s_), 0); key(b, f, "location", "rotation_euler")
    for k, o in p["mouth"].items(): show(o, f, k == m)

def put_person(p, xy, facing="-y", pose="stand", z=0.0, walk_to=None, scale=1.0):
    """Place a person for the CURRENT scene (inside each_scene). walk_to=(x,y) walks linearly over the scene (+ leg-free bob)."""
    r = p["root"]; r.scale = (scale,) * 3; key(r, S.f0, "scale")
    rz = FACE[facing] if isinstance(facing, str) else facing
    place(r, S.f0, (xy[0], xy[1], z), rz)
    if walk_to is None: place(r, S.f1, (xy[0], xy[1], z), rz)
    else:
        steps = max(2, S.n // 6)
        for k in range(steps + 1):
            t = k / steps; f = S.f0 + int(t * (S.n - 1))
            place(r, f, (xy[0] + (walk_to[0] - xy[0]) * t, xy[1] + (walk_to[1] - xy[1]) * t, z + (0.08 if k % 2 else 0)), rz)
    pose_at(p, S.f0, pose); pose_at(p, S.f1, pose)   # hold the pose all scene (change mid-scene: pose_at(p, S.at(0.5), "x"))

def hide(*objs):
    """Park people (dicts) or objects out of sight for the current scene."""
    for o in objs:
        r = o["root"] if isinstance(o, dict) else o
        place(r, S.f0, HIDE); place(r, S.f1, HIDE)


# ---------------------------------------------------------------- camera
bpy.ops.object.camera_add(); cam = bpy.context.object; sc.camera = cam; cam.data.lens = 26; cam.data.clip_end = 3000
bpy.ops.object.light_add(type="POINT", location=(0, 0, 0)); _fill = bpy.context.object; _fill.parent = cam; _fill.location = (0.6, 0.8, 0); _fill.data.energy = 200; _fill.data.shadow_soft_size = 1.5
tgt = empty("tgt", (0, 0, 2)); _c = cam.constraints.new("TRACK_TO"); _c.target = tgt; _c.track_axis = "TRACK_NEGATIVE_Z"; _c.up_axis = "UP_Y"

def shot(names, SHOTS, a=None, b=None):
    """Key the camera for the current scene. names = one shot name or a list (split evenly).
    Each SHOTS entry: (cam pos start, look-at start, cam pos end, look-at end) -> a slow linear push/drift."""
    names = names if isinstance(names, list) else [names]
    a = S.f0 if a is None else a; b = S.f1 if b is None else b; n = b - a + 1
    for k, nm in enumerate(names):
        p0, t0, p1, t1 = SHOTS[nm]; fa = a + int(k * n / len(names)); fz = a + int((k + 1) * n / len(names)) - 1
        for f, p, t in ((fa, p0, t0), (fz, p1, t1)):
            cam.location = p; tgt.location = t; key(cam, f, "location"); key(tgt, f, "location")

def lens(mm):
    cam.data.lens = mm; cam.data.keyframe_insert("lens", frame=S.f0)


# ---------------------------------------------------------------- per-scene loop + finish
class _S: pass
S = _S()
def each_scene():
    for i, s in enumerate(story["scenes"]):
        S.i, S.s = i, s; S.f0, S.f1 = fr(starts[i]), fr(starts[i] + durs[i]) - 1; S.n = S.f1 - S.f0 + 1
        S.at = lambda x: S.f0 + int(x * S.n)
        yield i, s

_REPORT = []
def _bbox(objs):
    """Screen box (0..1, y up) of all meshes under these objects, seen by the camera; None if behind the camera."""
    from bpy_extras.object_utils import world_to_camera_view
    dg = bpy.context.evaluated_depsgraph_get(); ce = cam.evaluated_get(dg); xs, ys = [], []
    for o in objs:
        for m in [o] + list(o.children_recursive):
            if m.type != "MESH" or m.hide_render: continue
            me = m.evaluated_get(dg)
            for c in me.bound_box:
                v = world_to_camera_view(sc, ce, me.matrix_world @ Vector(c))
                if v.z <= 0: return None
                xs.append(v.x); ys.append(v.y)
    return (min(xs), min(ys), max(xs), max(ys)) if xs else None

def _frame_report(tag):
    """Automatic framing check (stills mode): a visible person/key object cut by the frame edge, a face in the caption zone
    (bottom 30%), or two people overlapping. Writes lines into stills/framing.txt; ' BAD ' lines must be fixed."""
    boxes = []
    for d in PEOPLE + [{"name": o.name, "root": o} for o in KEY_OBJECTS]:
        r = d["root"]
        if r.evaluated_get(bpy.context.evaluated_depsgraph_get()).matrix_world.translation.z < -30: continue   # hidden (parked at HIDE)
        b = _bbox([r])
        if not b or b[2] < 0 or b[0] > 1 or b[3] < 0 or b[1] > 1: continue   # not in this shot at all
        x0, y0, x1, y1 = b; w = x1 - x0; h = y1 - y0; issues = []
        if x0 < 0.02 or x1 > 0.98: issues.append(f"cut by side edge (x {x0:.2f}-{x1:.2f})")
        if y1 > 0.98: issues.append(f"head cut by top edge (top {y1:.2f})")
        if "neck" in d:
            from bpy_extras.object_utils import world_to_camera_view
            dg = bpy.context.evaluated_depsgraph_get()
            fy = world_to_camera_view(sc, cam.evaluated_get(dg), d["neck"].evaluated_get(dg).matrix_world @ Vector((0, 0, 0.45))).y
            if fy < 0.33: issues.append(f"face in caption zone (face y {fy:.2f})")
        if w < 0.04 and h < 0.06: issues.append("too small to read")
        boxes.append((d["name"], b))
        _REPORT.append(f"{tag} {d['name']:<12} {'BAD ' + '; '.join(issues) if issues else 'ok'}")
    for i in range(len(boxes)):
        for j in range(i + 1, len(boxes)):
            (na, a), (nb, b) = boxes[i], boxes[j]
            ix = max(0, min(a[2], b[2]) - max(a[0], b[0])) * max(0, min(a[3], b[3]) - max(a[1], b[1]))
            small = min((a[2] - a[0]) * (a[3] - a[1]), (b[2] - b[0]) * (b[3] - b[1])) or 1
            if ix / small > 0.45 and na in [p["name"] for p in PEOPLE] and nb in [p["name"] for p in PEOPLE]:
                _REPORT.append(f"{tag} {na}+{nb} BAD people overlap {ix / small:.0%}")

def finish(linear=(), constant=()):
    """Visibility keys jump; camera/people/objects named in `linear` (name prefixes) move at constant speed. Then render."""
    lin = ("Camera", "tgt") + tuple(linear)
    objs = list(bpy.data.objects) + ([sc.world.node_tree] if sc.world else []) + [m.node_tree for m in bpy.data.materials if m.node_tree] + [c.data for c in bpy.data.objects if c.type == "CAMERA"]
    for ob in objs:
        ad = getattr(ob, "animation_data", None)
        if not (ad and ad.action): continue
        fcs = getattr(ad.action, "fcurves", None)
        if fcs is None:
            fcs = [fc for l in getattr(ad.action, "layers", []) for st in l.strips for cb in st.channelbags for fc in cb.fcurves]
        nm = getattr(ob, "name", "")
        for fc in fcs:
            if fc.data_path.startswith(("hide_", "nodes")) or nm.startswith(tuple(constant)) and constant:
                for kp in fc.keyframe_points: kp.interpolation = "CONSTANT"
            elif fc.data_path in ("location", "rotation_euler") and nm.startswith(lin):
                for kp in fc.keyframe_points: kp.interpolation = "LINEAR"
    if stills:
        os.makedirs(os.path.join(out, "stills"), exist_ok=True)
        for si, p in stills:
            si = int(si); f = fr(starts[si] + p * durs[si]); sc.frame_set(f)
            sc.render.filepath = os.path.join(out, "stills", f"s{si:02d}_{int(p * 100):02d}.png"); bpy.ops.render.render(write_still=True)
            sc.frame_set(f); bpy.context.view_layer.update()
            _frame_report(f"s{si:02d}_{int(p * 100):02d}")
        with open(os.path.join(out, "stills", "framing.txt"), "w") as fh:
            fh.write("\n".join(_REPORT) + "\nFRAMING: " + ("OK" if not any(" BAD " in l for l in _REPORT) else
                     f"{sum(' BAD ' in l for l in _REPORT)} BAD") + "\n")
    else:
        os.makedirs(os.path.join(out, "frames"), exist_ok=True)
        if "--range" in argv: j = argv.index("--range"); sc.frame_start, sc.frame_end = int(argv[j + 1]), int(argv[j + 2])
        sc.render.filepath = os.path.join(out, "frames", "f_"); bpy.ops.render.render(animation=True)
    print("BLENDER DONE", TOTAL, "frames")
