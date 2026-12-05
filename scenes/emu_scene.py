"""Step 2 of the 3D Reel (Blender): outback farm + wheat field + emu flock + 3 soldiers + Lewis gun + truck for the Emu War Reel.

  /Applications/Blender.app/Contents/MacOS/Blender -b -P blender3d/emu_scene.py -- stories/true/emu_war.json out/3d_emu_war [--still SCENE,FRACTION ...] [--res 0.5]

Scene fields: shot, emus (field|arrive|scatter|drink|flee|watch|none), hero (close|behind|final), soldiers (gun|line|talk|truck|truck_leave|cmd|final|away),
post (field|water), fire [a,b], jam, truck (chase|bump|leave), farmer (house|talk), fpose, spose, ruined, crates.
No killing is shown: the gun fires, dust puffs land on empty ground, emus run.
"""
import bpy, bmesh, json, math, os, random, sys
from mathutils import Matrix, Vector

argv = sys.argv[sys.argv.index("--") + 1:]
story = json.load(open(argv[0])); out = argv[1]
stills = [tuple(float(x) for x in a.split(",")) for i, a in enumerate(argv) if i > 0 and argv[i - 1] == "--still"]
res = float(argv[argv.index("--res") + 1]) if "--res" in argv else 1.0
tim = json.load(open(os.path.join(out, "timing.json"))); FPS = tim["fps"]; starts, durs = tim["starts"], tim["durs"]
TOTAL = int(round((starts[-1] + durs[-1]) * FPS))
fr = lambda T: int(round(T * FPS)) + 1
R = math.radians
random.seed(7)

bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
sc.render.fps = FPS; sc.frame_start = 1; sc.frame_end = TOTAL
sc.render.resolution_x, sc.render.resolution_y = int(1080 * res), int(1920 * res)
for eng in ("BLENDER_EEVEE", "BLENDER_EEVEE_NEXT"):
    try: sc.render.engine = eng; break
    except TypeError: pass
try: sc.eevee.taa_render_samples = 24
except Exception: pass
if "--rcyc" in argv:   # no-GPU / cloud path: Cycles + denoise  (--rcyc CPU|CUDA|OPTIX, --samples N)
    sc.render.engine = "CYCLES"; sc.cycles.samples = int(argv[argv.index("--samples") + 1]) if "--samples" in argv else 12; sc.cycles.use_denoising = True
    dev = argv[argv.index("--rcyc") + 1] if len(argv) > argv.index("--rcyc") + 1 and not argv[argv.index("--rcyc") + 1].startswith("--") else "CPU"
    if dev != "CPU":
        pr = bpy.context.preferences.addons["cycles"].preferences; pr.compute_device_type = dev; pr.get_devices()
        for d in pr.devices: d.use = True
        sc.cycles.device = "GPU"
sc.view_settings.view_transform = "Standard"
sc.render.image_settings.file_format = "PNG"


# ---------------------------------------------------------------- helpers
def mat(name, rgb, rough=0.7, emit=0.0, metal=0.0):
    m = bpy.data.materials.new(name); m.use_nodes = True; b = m.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = (*rgb, 1); b.inputs["Roughness"].default_value = rough; b.inputs["Metallic"].default_value = metal
    if emit: b.inputs["Emission Color"].default_value = (*rgb, 1); b.inputs["Emission Strength"].default_value = emit
    return m

def bumpy(m, scale=6.0, strength=0.3):
    nt = m.node_tree; nz = nt.nodes.new("ShaderNodeTexNoise"); nz.inputs["Scale"].default_value = scale
    bp = nt.nodes.new("ShaderNodeBump"); bp.inputs["Strength"].default_value = strength
    nt.links.new(nz.outputs["Fac"], bp.inputs["Height"]); nt.links.new(bp.outputs["Normal"], nt.nodes["Principled BSDF"].inputs["Normal"])
    return m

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

def empty(name, loc=(0, 0, 0), parent=None):
    e = bpy.data.objects.new(name, None); bpy.context.collection.objects.link(e); e.location = loc
    if parent: e.parent = parent
    return e

def text(body, loc, size, m, parent=None, rot=(R(90), 0, 0)):
    bpy.ops.object.text_add(location=loc, rotation=rot); t = bpy.context.object
    t.data.body = body; t.data.size = size; t.data.extrude = 0.01; t.data.align_x = "CENTER"; t.data.materials.append(m)
    if parent: t.parent = parent
    return t

def show(o, f, vis):
    o.hide_render = not vis; o.hide_viewport = not vis; o.keyframe_insert("hide_render", frame=f); o.keyframe_insert("hide_viewport", frame=f)

def showg(o, f, vis):
    for q in [o] + list(o.children_recursive): show(q, f, vis)

def key(o, f, *paths):
    for p in paths: o.keyframe_insert(p, frame=f)

def place(o, f, loc, rz=None):
    o.location = loc; key(o, f, "location")
    if rz is not None: o.rotation_euler = (0, 0, rz); key(o, f, "rotation_euler")

def mesh_obj(name, bm, m):
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free(); o = bpy.data.objects.new(name, me); bpy.context.collection.objects.link(o); o.data.materials.append(m); return o

def bm_cyl(bm, r1, r2, h, mtx, seg=6):
    bmesh.ops.create_cone(bm, cap_ends=True, cap_tris=False, segments=seg, radius1=r1, radius2=r2, depth=h, matrix=mtx @ Matrix.Translation((0, 0, h / 2)))

def bm_ball(bm, r, mtx, seg=6):
    bmesh.ops.create_uvsphere(bm, u_segments=seg, v_segments=4, radius=r, matrix=mtx)

HIDE = (0, 0, -60)


# ---------------------------------------------------------------- outback ground + sky
GROUND = bumpy(mat("ground", (0.56, 0.27, 0.11), 0.95), 0.6, 0.25)
bpy.ops.mesh.primitive_plane_add(size=3000, location=(0, 0, 0)); put(bpy.context.object, GROUND, False)
w = bpy.data.worlds.new("w"); sc.world = w; w.use_nodes = True; BG = w.node_tree.nodes["Background"]
BG.inputs["Color"].default_value = (0.45, 0.68, 0.95, 1); BG.inputs["Strength"].default_value = 0.6
bpy.ops.object.light_add(type="SUN", location=(0, 0, 50), rotation=(R(48), 0, R(-30))); sun = bpy.context.object
sun.data.energy = 3.0; sun.data.color = (1, 0.95, 0.85)
HILL = mat("hill", (0.55, 0.42, 0.3), 0.95)
for k, (x, y, r) in enumerate([(-160, 230, 60), (-40, 260, 75), (90, 240, 55), (210, 270, 80), (-260, 250, 70), (-150, -240, 70), (-20, -270, 80), (120, -250, 60), (-280, -230, 65)]):
    sph(r, (x, y, -r * 0.55), HILL, scale=(1.6, 1, 0.6), seg=24)
TRUNK, LEAF = mat("trunk", (0.85, 0.8, 0.72), 0.8), bumpy(mat("leaf", (0.35, 0.48, 0.3), 0.9), 3, 0.5)
for (x, y, s_) in [(-30, -82, 1.5), (-12, -90, 1.3), (6, -85, 1.6), (-46, -95, 1.4), (20, -98, 1.5), (-26, 22, 1.3), (-36, 34, 1.6), (22, 28, 1.4), (38, 40, 1.8), (-8, 48, 1.5), (56, 18, 1.3), (-50, 10, 1.4), (70, 45, 1.7), (-70, 40, 1.6)]:
    cyl(0.25 * s_, 5 * s_, (x, y, 2.5 * s_), TRUNK, v=10)
    for dx, dy, dz in ((0, 0, 5.2), (-1.2, 0.3, 4.4), (1.1, -0.2, 4.6)): sph(1.8 * s_, (x + dx * s_, y + dy, dz * s_), LEAF, scale=(1.2, 1, 0.75), seg=12)

# ---------------------------------------------------------------- wheat field (x -10..10, y 1..12) ok + ruined versions, fence at y 0.3
SOIL = mat("soil", (0.6, 0.42, 0.18), 0.95)
cube((20, 11.5, 0.04), (0, 6.6, 0.02), SOIL)
WHEAT = mat("wheat", (0.9, 0.62, 0.14), 0.75)
def field(seed, ruined):
    rnd = random.Random(seed); bm = bmesh.new()
    for k in range(460):
        x, y = rnd.uniform(-9.7, 9.7), rnd.uniform(1.1, 12)
        h = rnd.uniform(0.75, 1.0)
        if ruined and rnd.random() < 0.6:
            if rnd.random() < 0.3: continue
            M = Matrix.Translation((x, y, 0.03)) @ Matrix.Rotation(rnd.uniform(-1, 1) * R(80), 4, "X") @ Matrix.Rotation(rnd.uniform(-1, 1) * R(60), 4, "Y")
        else:
            M = Matrix.Translation((x, y, 0.03)) @ Matrix.Rotation(rnd.uniform(-1, 1) * R(6), 4, "X")
        bm_cyl(bm, 0.035, 0.02, h, M, 5); bm_ball(bm, 0.09, M @ Matrix.Translation((0, 0, h + 0.06)) @ Matrix.Diagonal((0.7, 0.7, 1.6, 1)))
    return mesh_obj("field_bad" if ruined else "field_ok", bm, WHEAT)
field_ok, field_bad = field(11, False), field(11, True)
POST = mat("post", (0.45, 0.32, 0.2), 0.85); WIRE = mat("wire", (0.35, 0.35, 0.37), 0.4, metal=0.6)
def fence(broken):
    bm = bmesh.new(); rnd = random.Random(4)
    for x in range(-10, 11, 2):
        tilt = rnd.uniform(-1, 1) * R(35) if broken and x in (-4, 0, 2, 6) else 0
        bm_cyl(bm, 0.07, 0.07, 1.25, Matrix.Translation((x, 0.3, 0)) @ Matrix.Rotation(tilt, 4, "Y"), 8)
    for z in (0.6, 1.05):
        segs = [(-10, -4.4), (3.4, 10)] if broken else [(-10, 10)]
        for a, b in segs:
            bm_cyl(bm, 0.018, 0.018, b - a, Matrix.Translation((a, 0.3, z)) @ Matrix.Rotation(R(90), 4, "Y"), 6)
    return mesh_obj("fence_bad" if broken else "fence_ok", bm, POST if True else WIRE)
fence_ok, fence_bad = fence(False), fence(True)

# farmhouse (front faces -y) + windmill + water hole
CREAM, ROOF, DOOR, WIN = mat("cream", (0.93, 0.88, 0.76), 0.8), mat("roof", (0.62, 0.22, 0.16), 0.6), mat("door", (0.35, 0.22, 0.14), 0.7), mat("win", (0.55, 0.75, 0.9), 0.2, emit=0.3)
HX, HY = -15, 8
cube((6, 4.5, 2.8), (HX, HY, 1.4), CREAM)
for sgn in (-1, 1): cube((6.6, 3.0, 0.16), (HX, HY + sgn * 1.25, 3.5), ROOF, rot=(R(-30 * sgn), 0, 0))
gb = bmesh.new()
for gx_ in (HX - 2.99, HX + 2.99):
    vs = [gb.verts.new((gx_, HY - 2.25, 2.79)), gb.verts.new((gx_, HY + 2.25, 2.79)), gb.verts.new((gx_, HY, 4.1))]; gb.faces.new(vs)
mesh_obj("gables", gb, CREAM)
cube((1.0, 0.1, 1.8), (HX + 1.2, HY - 2.27, 0.9), DOOR)
for dx in (-1.6,): cube((1.1, 0.1, 0.9), (HX + dx, HY - 2.27, 1.6), WIN)
cube((6.6, 1.8, 0.1), (HX, HY - 3.1, 2.75), ROOF)
for dx in (-3.1, 3.1): cyl(0.07, 2.75, (HX + dx, HY - 3.9, 1.37), POST, v=8)
MILL = mat("mill", (0.75, 0.76, 0.78), 0.4, metal=0.5)
MX, MY = 14, 11
for dx, dy in ((-1, -1), (1, -1), (-1, 1), (1, 1)):
    c = cyl(0.06, 7.2, (MX + dx * 0.5, MY + dy * 0.5, 3.5), MILL, v=6, rot=(R(-8 * dy), R(8 * dx), 0))
fan = empty("fan", (MX, MY - 0.5, 7.3))
cyl(0.18, 0.3, (0, 0, 0), MILL, fan, rot=(R(90), 0, 0))
for k in range(10):
    a = k * 2 * math.pi / 10; b = cube((0.28, 0.03, 1.3), (0.9 * math.sin(a), -0.05, 0.9 * math.cos(a)), MILL, fan); b.rotation_euler = (0, a, 0)
cube((0.05, 1.6, 0.8), (MX, MY + 0.8, 7.3), MILL)
for zb in (1.6, 3.6, 5.4):
    hw = 0.5 + (3.5 - zb) * math.tan(R(8)) + 0.02
    for k in range(4):
        a = k * math.pi / 2
        cyl(0.03, 2 * hw, (MX + hw * math.cos(a), MY + hw * math.sin(a), zb), MILL, v=6, rot=(R(90) if k % 2 == 0 else 0, 0, 0) if False else (0, R(90), R(90) if k % 2 == 0 else 0))
WATER = mat("water", (0.2, 0.42, 0.6), 0.1)
WX, WY = 24, 7
cyl(3.8, 0.05, (WX, WY, 0.02), mat("mud", (0.5, 0.33, 0.2), 0.9), v=40); w_ = cyl(3.2, 0.06, (WX, WY, 0.04), WATER, v=40); w_.scale = (1.3, 1, 1)
cube((60, 3, 0.03), (-12, -20, 0.015), mat("road", (0.74, 0.55, 0.36), 0.95))

# ---------------------------------------------------------------- Lewis gun (points +y) - one on the sandbag post, one on the truck
GUNM, WOODG = mat("gunmetal", (0.12, 0.13, 0.12), 0.35, metal=0.7), mat("gunwood", (0.4, 0.25, 0.14), 0.6)
FIRE, DUST, SMOKE = mat("flash", (1, 0.45, 0.05), emit=7), mat("dust", (0.8, 0.62, 0.42), 0.9), mat("smoke", (0.55, 0.55, 0.55), 0.9)
def lewis(parent, loc):
    g = empty("gun", loc, parent)
    cyl(0.1, 1.2, (0, 0.25, 0), GUNM, g, rot=(R(90), 0, 0)); cyl(0.035, 0.35, (0, 1.0, 0), GUNM, g, rot=(R(90), 0, 0))
    cyl(0.28, 0.08, (0, -0.15, 0.15), GUNM, g); cyl(0.08, 0.1, (0, -0.15, 0.2), GUNM, g)
    cube((0.09, 0.55, 0.16), (0, -0.7, -0.04), WOODG, g)
    for s_ in (-1, 1): cyl(0.025, 0.75, (s_ * 0.18, 0.7, -0.33), GUNM, g, rot=(R(10), R(-18 * s_), 0), v=6)
    fl = sph(0.18, (0, 1.4, 0), FIRE, g, scale=(1.2, 2.0, 1.2), seg=12)
    g.scale = (1.5, 1.5, 1.5)
    return g, fl
post = empty("post")
BAG = mat("sandbag", (0.62, 0.52, 0.32), 0.95)
for k in range(5): sph(0.5, (-1.6 + k * 0.8, 0.4, 0.25), BAG, post, scale=(0.85, 0.5, 0.32), seg=12)
for k in range(4): sph(0.5, (-1.2 + k * 0.8, 0.4, 0.55), BAG, post, scale=(0.85, 0.5, 0.32), seg=12)
gunA, flashA = lewis(post, (0, 0.35, 1.05))
POSTS = {"field": (0, -4.5, 0), "water": (WX, -2.5, 0), "line": (-5.4, -5.6, 0)}
puffs = [sph(0.5, HIDE, DUST, scale=(1, 1, 0.7), seg=10) for _ in range(10)]
smokes = [sph(0.1 + 0.03 * k, HIDE, SMOKE, seg=12) for k in range(5)]

# ammo crates (shown with the line-up)
CRATE = mat("crate", (0.33, 0.36, 0.2), 0.8); STEN = mat("stencil", (0.95, 0.92, 0.8), 0.6, emit=0.2)
crates = empty("crates", (5.6, -6.0, 0))
for k, (x, y, z) in enumerate([(-0.65, 0, 0.3), (0.65, 0, 0.3), (0, 0, 0.9), (-0.65, 0.9, 0.3), (0.65, 0.9, 0.3)]):
    cube((1.2, 0.8, 0.6), (x, y, z), CRATE, crates)
    if y == 0: text("AMMO", (x, -0.41, z - 0.1), 0.24, STEN, crates)

disp = empty("dispguns", HIDE)
for dx in (-1.2, 1.2):
    gd, fd = lewis(disp, (dx, 0, 0.62)); gd.rotation_euler = (0, 0, R(-90)); fd.hide_render = True; fd.hide_viewport = True

# ---------------------------------------------------------------- 1930s truck (faces +x), gun on the bed
TRK, TYRE, CHROME = mat("truck", (0.24, 0.32, 0.22), 0.6), mat("tyre", (0.05, 0.05, 0.05), 0.8), mat("chrome", (0.8, 0.8, 0.8), 0.25, metal=0.9)
truck = empty("truck", HIDE)
cube((5.2, 2.0, 0.25), (0, 0, 0.75), TRK, truck)
cube((1.6, 1.9, 0.8), (1.0, 0, 1.25), TRK, truck); cube((1.5, 1.6, 0.9), (2.5, 0, 1.25), TRK, truck)
cube((0.06, 1.7, 0.08), (1.78, 0, 2.3), TRK, truck); cube((0.04, 1.6, 0.6), (1.78, 0, 1.95), mat("glass", (0.75, 0.88, 0.95), 0.1, emit=0.15), truck)
cube((0.1, 1.4, 0.7), (3.27, 0, 1.2), CHROME, truck)
for s_ in (-1, 1): sph(0.15, (3.3, s_ * 0.6, 1.55), mat("lamp" + str(s_), (1, 0.95, 0.7), 0.3, emit=0.5), truck)
BEDM = mat("bedside", (0.45, 0.33, 0.2), 0.8)
cube((2.9, 2.1, 0.12), (-1.15, 0, 1.06), BEDM, truck)
for s_ in (-1, 1): cube((2.9, 0.08, 0.5), (-1.15, s_ * 1.03, 1.35), BEDM, truck)
cube((0.08, 2.1, 0.5), (-2.58, 0, 1.35), BEDM, truck)
wheels = []
for x in (-1.6, 2.2):
    for s_ in (-1, 1):
        wh = empty("wheel", (x, s_ * 1.0, 0.5), truck); wheels.append(wh)
        cyl(0.5, 0.3, (0, 0, 0), TYRE, wh, rot=(R(90), 0, 0)); cyl(0.22, 0.32, (0, 0, 0), CHROME, wh, rot=(R(90), 0, 0))
        cube((0.08, 0.34, 0.7), (0, 0, 0), CHROME, wh)
gunB, flashB = lewis(truck, (-1.0, 0, 1.75)); gunB.rotation_euler = (0, 0, R(-90))       # points +x (forward over the cab)
cyl(0.06, 0.8, (-1.0, 0, 1.3), GUNM, truck)

# ---------------------------------------------------------------- emus (face +x): body group bobs, legs swing, neck pecks
BODYE = bumpy(mat("emubody", (0.3, 0.22, 0.15), 0.95), 18, 0.8)
NECKE, HEADE, LEGE = mat("emuneck", (0.42, 0.45, 0.55), 0.7), mat("emuhead", (0.22, 0.2, 0.2), 0.8), mat("emuleg", (0.32, 0.32, 0.34), 0.7)
BEAK, EYEW, EYEB = mat("beak", (0.15, 0.14, 0.13), 0.5), mat("eyew", (0.97, 0.97, 0.95), 0.4), mat("eyeb", (0.02, 0.02, 0.02), 0.3)
def make_emu(i):
    root = empty("emu%d" % i, HIDE); body = empty("ebody", (0, 0, 0), root)
    sph(1, (0, 0, 1.28), BODYE, body, scale=(0.66, 0.44, 0.47)); sph(0.3, (-0.58, 0, 1.38), BODYE, body, scale=(1, 0.9, 0.8), seg=12)
    nk = empty("eneck", (0.48, 0, 1.5), body)
    cyl(0.085, 0.95, (0.1, 0, 0.45), NECKE, nk, rot=(0, R(12), 0), v=12)
    sph(0.21, (0.22, 0, 0.98), HEADE, nk, scale=(1.25, 0.92, 0.95), seg=16)
    cone(0.075, 0.01, 0.28, (0.48, 0, 0.95), BEAK, nk, rot=(0, R(95), 0), v=10)
    for s_ in (-1, 1):
        sph(0.095, (0.28, s_ * 0.15, 1.05), EYEW, nk, seg=12); sph(0.048, (0.32, s_ * 0.22, 1.06), EYEB, nk, seg=10)
    legs = []
    for s_ in (-1, 1):
        hp = empty("hip", (0, s_ * 0.17, 1.02), root); legs.append(hp)
        cyl(0.055, 1.0, (0, 0, -0.5), LEGE, hp, v=10); sph(0.08, (0, 0, -0.5), LEGE, hp, scale=(1.3, 1.3, 1.3), seg=10)
        sph(1, (0.1, 0, -0.98), LEGE, hp, scale=(0.2, 0.09, 0.04), seg=10)
    return {"root": root, "body": body, "neck": nk, "legs": legs}
NE = 26
emus = [make_emu(i) for i in range(NE)]

def emu_run(e, f0, f1, p0, p1, speed_phase=0):
    hd = math.atan2(p1[1] - p0[1], p1[0] - p0[0])
    place(e["root"], f0, p0, hd); place(e["root"], f1, p1, hd)
    for k, f in enumerate(range(f0, f1 + 1, 3)):
        ph = 1 if (k + speed_phase) % 2 else -1
        e["legs"][0].rotation_euler = (0, R(38 * ph), 0); e["legs"][1].rotation_euler = (0, R(-38 * ph), 0); key(e["legs"][0], f, "rotation_euler"); key(e["legs"][1], f, "rotation_euler")
        e["body"].location = (0, 0, 0.08 if k % 2 else 0); key(e["body"], f, "location")
    e["neck"].rotation_euler = (0, R(28), 0); key(e["neck"], f0, "rotation_euler"); key(e["neck"], f1, "rotation_euler")

def emu_idle(e, f0, f1, p, hd, peck=True, seed=0):
    place(e["root"], f0, p, hd); place(e["root"], f1, p, hd)
    for L in e["legs"]: L.rotation_euler = (0, 0, 0); key(L, f0, "rotation_euler"); key(L, f1, "rotation_euler")
    e["body"].location = (0, 0, 0); key(e["body"], f0, "location"); key(e["body"], f1, "location")
    e["neck"].rotation_euler = (0, 0, 0); key(e["neck"], f0, "rotation_euler")
    if peck:
        rnd = random.Random(seed); f = f0 + rnd.randint(2, 14)
        while f + 14 < f1:
            e["neck"].rotation_euler = (0, R(85), 0); key(e["neck"], f + 5, "rotation_euler")
            e["neck"].rotation_euler = (0, R(80), 0); key(e["neck"], f + 8, "rotation_euler")
            e["neck"].rotation_euler = (0, 0, 0); key(e["neck"], f + 13, "rotation_euler"); f += rnd.randint(18, 34)
    key(e["neck"], f1, "rotation_euler")

rnd = random.Random(21); HOME = []
while len(HOME) < NE:
    p = (rnd.uniform(-8.5, 8.5), rnd.uniform(2.2, 11.5))
    if all((p[0] - q[0]) ** 2 + (p[1] - q[1]) ** 2 > 2.1 ** 2 for q in HOME): HOME.append(p)
HEAD = [rnd.uniform(-math.pi, math.pi) for _ in range(NE)]

# ---------------------------------------------------------------- people (face -y): soldiers x3 (slouch hats), farmer
SKIN, INK = mat("skin", (0.98, 0.76, 0.6), 0.5), mat("ink", (0.02, 0.02, 0.03), 0.3)
KHAKI, KHAKI2, HATK = mat("khaki", (0.55, 0.48, 0.3), 0.8), mat("khaki2", (0.45, 0.4, 0.26), 0.8), mat("hatk", (0.42, 0.34, 0.2), 0.8)
BLUE, JEANS, STRAW, BOOT = mat("shirt", (0.3, 0.45, 0.7), 0.8), mat("pants", (0.35, 0.28, 0.2), 0.8), mat("straw", (0.9, 0.78, 0.45), 0.8), mat("boot", (0.12, 0.08, 0.06), 0.6)
BROWN = mat("moust", (0.3, 0.18, 0.1), 0.7)
def person(name, shirt, pants, hat, moustache=False):
    root = empty(name, HIDE)
    for s_ in (-1, 1):
        cyl(0.13, 0.85, (s_ * 0.16, 0, 0.45), pants, root, v=12); sph(0.15, (s_ * 0.16, -0.08, 0.05), BOOT, root, scale=(1, 1.5, 0.6), seg=12)
    cyl(0.38, 0.85, (0, 0, 1.25), shirt, root); sph(0.38, (0, 0, 1.66), shirt, root, scale=(1, 0.9, 0.4))
    cube((0.78, 0.78, 0.09), (0, 0, 0.88), BOOT, root)
    nk = empty("pneck", (0, 0, 1.72), root)
    sph(0.55, (0, 0, 0.45), SKIN, nk, scale=(1, 0.95, 1))
    for dx in (-0.19, 0.19): sph(0.075, (dx, -0.5, 0.5), INK, nk, seg=12)
    brows = [cube((0.15, 0.03, 0.03), (dx, -0.5, 0.64), INK, nk) for dx in (-0.19, 0.19)]
    for dx in (-0.3, 0.3): sph(0.08, (dx, -0.44, 0.36), mat("ck" + name + str(dx), (1, 0.6, 0.55), 0.6), nk, scale=(1, 0.4, 0.7), seg=12)
    bpy.ops.mesh.primitive_torus_add(major_radius=0.12, minor_radius=0.022, location=(0, -0.5, 0.3), rotation=(R(80), 0, 0)); smile = put(bpy.context.object, INK, True, nk)
    bm = bmesh.new(); bm.from_mesh(smile.data); bmesh.ops.delete(bm, geom=[v for v in bm.verts if v.co.y > 0.005], context="VERTS"); bm.to_mesh(smile.data); bm.free()
    mo = sph(0.07, (0, -0.51, 0.24), INK, nk, scale=(1, 0.4, 1.25), seg=12); mf = cube((0.18, 0.03, 0.03), (0, -0.51, 0.27), INK, nk)
    if moustache: cube((0.3, 0.06, 0.06), (0, -0.53, 0.36), BROWN, nk)
    cyl(0.8 if hat is HATK else 0.75, 0.05, (0, 0, 0.88), hat, nk, v=32); cyl(0.44, 0.38, (0, 0, 1.06), hat, nk); cyl(0.45, 0.08, (0, 0, 0.94), BOOT if hat is HATK else mat("band" + name, (0.6, 0.2, 0.15)), nk)
    sh = {}
    for side, dx in (("L", -0.44), ("R", 0.44)):
        e = empty("psh" + side, (dx, 0, 1.6), root); cyl(0.09, 0.68, (0, 0, -0.34), shirt, e, v=12); sph(0.11, (0, 0, -0.72), SKIN, e, seg=12); sh[side] = e
    return {"root": root, "neck": nk, "brows": brows, "mouth": {"smile": smile, "o": mo, "flat": mf}, "sh": sh}
POSES = {   # (L shoulder deg xyz, R shoulder deg xyz, neck deg xyz, mouth, brow lift, brow tilt)
    "stand":  ((0, 10, 0), (0, -10, 0), (0, 0, 0), "smile", 0, 0),
    "wave":   ((0, 10, 0), (0, -150, 0), (0, 0, 0), "smile", 0.03, 0),
    "brave":  ((0, 35, 0), (0, -35, 0), (-5, 0, 0), "smile", 0.03, 0),
    "no":     ((-25, 40, 0), (-25, -40, 0), (0, 0, 0), "flat", 0.0, -4),
    "aim":    ((-72, 22, 0), (-72, -22, 0), (10, 0, 0), "flat", 0.0, 8),
    "scared": ((-150, 25, 0), (-150, -25, 0), (8, 0, 0), "o", 0.06, 14),
    "point":  ((0, 10, 0), (-95, -10, 0), (0, 0, 0), "o", 0.04, 0),
}
def pose_at(p, f, name):
    l, r, n, m, lift, tilt = POSES[name]
    for e, v in ((p["sh"]["L"], l), (p["sh"]["R"], r), (p["neck"], n)):
        e.rotation_euler = tuple(R(a) for a in v); key(e, f, "rotation_euler")
    for b, s_ in zip(p["brows"], (-1, 1)):
        b.location.z = 0.64 + lift; b.rotation_euler = (0, R(tilt * s_), 0); key(b, f, "location", "rotation_euler")
    for k, o in p["mouth"].items(): show(o, f, k == m)
cmdr = person("cmdr", KHAKI, KHAKI2, HATK, moustache=True)
sgt = person("sgt", KHAKI, KHAKI2, HATK)
gnr = person("gnr", KHAKI, KHAKI2, HATK)
farmer = person("farmer", BLUE, JEANS, STRAW)
PEOPLE = [cmdr, sgt, gnr, farmer]
face = lambda d: {"-y": 0.0, "+y": math.pi, "-x": R(-90), "+x": R(90)}[d]   # rotation z so the person faces that way

# ---------------------------------------------------------------- camera shots: (pos0, target0, pos1, target1)
E1 = (-30, -25)
SHOTS = {
    "battle_wide": ((8.5, -12.0, 3.8), (-0.8, -2.5, 1.3), (7.9, -11.3, 3.6), (-0.8, -1.9, 1.3)),
    "gun_back":    ((3.0, -11.5, 3.4), (-1.0, 4, 1.2), (2.8, -10.7, 3.3), (-1.0, 5, 1.2)),
    "emu_close":   ((E1[0] + 0.9, E1[1] - 4.6, 2.6), (E1[0], E1[1], 2.0), (E1[0] + 0.7, E1[1] - 4.0, 2.5), (E1[0], E1[1], 2.05)),
    "farm":        ((-11.0, -6.0, 3.6), (-14.4, 4.0, 2.0), (-11.4, -5.1, 3.5), (-14.4, 4.0, 2.0)),
    "arrive":      ((-3, -7, 3.2), (5, 6, 1.3), (-2.5, -6.4, 3.0), (3, 6, 1.3)),
    "field_low":   ((3.0, -4.2, 1.9), (0, 6, 1.4), (2.4, -3.4, 1.9), (0, 6, 1.4)),
    "talk":        ((-13.4, -3.9, 2.7), (-12.8, 2.2, 1.9), (-13.4, -3.3, 2.6), (-12.8, 2.2, 1.9)),
    "line":        ((0, -17.8, 2.5), (0, -7.5, 1.5), (0, -17.0, 2.45), (0, -7.5, 1.5)),
    "crates":      ((9.8, -11.5, 2.8), (6.1, -6.0, 1.1), (9.5, -10.8, 2.7), (6.1, -6.0, 1.1)),
    "waterhole":   ((30.0, -13.0, 5.0), (WX, 3.0, 1.0), (29.6, -12.2, 4.8), (WX, 3.5, 1.0)),
    "jam_close":   ((WX + 5.4, -0.2, 2.6), (WX - 0.1, -2.9, 1.2), (WX + 5.1, -0.4, 2.55), (WX - 0.1, -2.9, 1.2)),
    "leave":       ((3.0, -1.0, 8.0), (-8, -20, 0.9), (2.6, -1.5, 7.9), (-14, -20, 0.9)),
    "talk_cmd":    ((E1[0] - 0.2, E1[1] - 4.8, 2.7), (E1[0] + 0.5, E1[1] + 0.5, 2.1), (E1[0] - 0.2, E1[1] - 4.3, 2.65), (E1[0] + 0.5, E1[1] + 0.5, 2.1)),
    "final":       ((E1[0], E1[1] - 7.4, 2.4), (E1[0], E1[1], 1.8), (E1[0], E1[1] - 6.7, 2.35), (E1[0], E1[1], 1.8)),
}
bpy.ops.object.camera_add(); cam = bpy.context.object; sc.camera = cam; cam.data.lens = 26; cam.data.clip_end = 3000
bpy.ops.object.light_add(type="POINT", location=(0, 0, 0)); fill = bpy.context.object; fill.parent = cam; fill.location = (0.6, 0.8, 0); fill.data.energy = 200; fill.data.shadow_soft_size = 1.5
tgt = empty("tgt", (0, 0, 2)); c = cam.constraints.new("TRACK_TO"); c.target = tgt; c.track_axis = "TRACK_NEGATIVE_Z"; c.up_axis = "UP_Y"

# ---------------------------------------------------------------- per scene
TY = -40          # chase road
for o in [flashA, flashB, crates, field_bad, fence_bad] + puffs + smokes: showg(o, 1, False)
CONST_LOC = puffs + smokes
prevpose = {id(p): "stand" for p in PEOPLE}
fan.rotation_euler = (0, 0, 0); key(fan, 1, "rotation_euler"); fan.rotation_euler = (0, R(-90 * TOTAL / FPS), 0); key(fan, TOTAL, "rotation_euler")
truck_pos = {}

def truck_path(f0, f1, a, b, bump=False, heading=0.0):
    """truck moves a->b; returns list of (frame, (x,y,z), pitch) keys used for riders too"""
    keys = []
    step = 3 if bump else max(1, f1 - f0)
    for k, f in enumerate(list(range(f0, f1, step)) + [f1]):
        t = (f - f0) / max(1, f1 - f0); p = [a[i] + (b[i] - a[i]) * t for i in range(3)]
        pitch = 0.0
        if bump:
            p[2] = 0.35 * abs(math.sin(k * 1.7)) ; pitch = R(7) * math.sin(k * 2.3)
        keys.append((f, tuple(p), pitch))
        truck.location = p; truck.rotation_euler = (pitch * 0.6, pitch, heading); key(truck, f, "location", "rotation_euler")
    dist = math.dist(a, b)
    for wh in wheels:
        wh.rotation_euler = (0, 0, 0); key(wh, f0, "rotation_euler"); wh.rotation_euler = (0, dist / 0.5, 0); key(wh, f1, "rotation_euler")
    return keys

def ride(p, keys, off, heading, rz):
    for f, loc, pitch in keys:
        c_, s__ = math.cos(heading), math.sin(heading)
        wx, wy = loc[0] + off[0] * c_ - off[1] * s__, loc[1] + off[0] * s__ + off[1] * c_
        place(p["root"], f, (wx, wy, loc[2] + off[2]), rz)

for i, s in enumerate(story["scenes"]):
    f0, f1 = fr(starts[i]), fr(starts[i] + durs[i]) - 1; n = f1 - f0 + 1
    at = lambda x: f0 + int(x * n)
    shots = s["shot"] if isinstance(s["shot"], list) else [s["shot"]]
    for k, name in enumerate(shots):
        a = f0 + int(k * n / len(shots)); z = f0 + int((k + 1) * n / len(shots)) - 1
        p0, t0, p1, t1 = SHOTS.get(name, (None,) * 4)
        if name in ("truck_side", "truck_chase", "truck_bump"):
            continue   # set after the truck path below
        for f, p, t in ((a, p0, t0), (z, p1, t1)):
            cam.location = p; tgt.location = t; key(cam, f, "location"); key(tgt, f, "location")
    ruined = bool(s.get("ruined"))
    show(field_ok, f0, not ruined); show(field_bad, f0, ruined); show(fence_ok, f0, not ruined); show(fence_bad, f0, ruined)
    showg(crates, f0, bool(s.get("crates")))
    place(disp, f0, (0, -9.0, 0) if s.get("crates") else HIDE); place(disp, f1, (0, -9.0, 0) if s.get("crates") else HIDE)
    for o in [flashA, flashB] + puffs + smokes: show(o, f0, False)

    # --- truck
    tm = s.get("truck"); keys = None
    if tm == "chase": keys = truck_path(f0, f1, (0, TY, 0), (24, TY, 0))
    elif tm == "bump": keys = truck_path(f0, f1, (24, TY, 0), (40, TY, 0), bump=True)
    elif tm == "leave": keys = truck_path(f0, f1, (-2, -20, 0), (-26, -20, 0), heading=math.pi)
    elif False: pass
    else: place(truck, f0, HIDE, 0.0); place(truck, f1, HIDE, 0.0)
    if tm in ("chase", "bump"):
        for k, name in enumerate(shots):
            a = f0 + int(k * n / len(shots)); z = f0 + int((k + 1) * n / len(shots)) - 1
            tx = lambda f: [kk for kk in keys if kk[0] <= f][-1][1][0] if f > keys[0][0] else keys[0][1][0]
            for f in (a, z):
                x = 0 + (24 * (f - f0) / max(1, f1 - f0) if tm == "chase" else 24 + 16 * (f - f0) / max(1, f1 - f0))
                if name == "truck_side": cam.location = (x + 2.0, TY - 14, 3.4); tgt.location = (x + 2.0, TY, 1.4)
                elif name == "truck_chase": cam.location = (x - 10, TY - 7, 7.0); tgt.location = (x + 8, TY + 3, 1.2)
                else: cam.location = (x + 0.5, TY - 9.5, 2.6); tgt.location = (x + 0.2, TY, 1.5)
                key(cam, f, "location"); key(tgt, f, "location")

    # --- gun post
    pm = s.get("post"); pp = POSTS.get(pm) if pm else (POSTS["line"] if s.get("soldiers") == "line" else HIDE)
    place(post, f0, pp, 0.0); place(post, f1, pp, 0.0)
    fire = s.get("fire"); jamf = at(s.get("sfx_at", 0.5)) if s.get("jam") else None
    if fire:
        fa, fb = at(fire[0]), at(fire[1])
        if jamf: fb = jamf
        fl = flashA
        for f in range(fa, fb, 4): show(fl, f, True); show(fl, f + 3, False)
        rnd2 = random.Random(i)
        cx, cy = (0, 7) if pm == "field" else (WX, WY + 4.5)
        for k, f in enumerate(range(fa + 1, fb, 5)):
            pf = puffs[k % len(puffs)]
            if pm == "field": loc = (rnd2.uniform(-9, 9), rnd2.uniform(1.5, 4.0), 0.3)
            else: loc = (WX + rnd2.uniform(-6, 6), WY + rnd2.uniform(5, 8), 0.25)
            pf.location = loc; key(pf, f, "location"); show(pf, f, True); show(pf, f + 4, False)
    if jamf:
        gx, gy, _ = POSTS[pm]
        for k, sm in enumerate(smokes):
            pass
            sm.location = (gx + 0.4 * math.sin(k), gy + 0.4, 3.0 + 0.35 * k); key(sm, min(f1, jamf + k * 3 + 30), "location")

    # --- emus
    em = s.get("emus", "none"); hero = s.get("hero")
    for j, e in enumerate(emus):
        if j == 0 and hero:
            if hero == "close": emu_idle(e, f0, f1, (E1[0], E1[1], 0), R(-35), peck=False)
            elif hero == "behind": emu_idle(e, f0, f1, (E1[0] + 2.1, E1[1] + 1.6, 0), R(195), peck=False)
            elif hero == "final": emu_idle(e, f0, f1, (E1[0] + 1.0, E1[1], 0), R(150), peck=False)
            if hero in ("close", "final"):     # proud little bob
                for k, f in enumerate(range(f0 + 4, f1, 8)):
                    e["body"].location = (0, 0, 0.07 if k % 2 else 0); key(e["body"], f, "location")
                    e["neck"].rotation_euler = (0, R(-8 if k % 2 else 4), 0); key(e["neck"], f, "rotation_euler")
            continue
        hx, hy = HOME[j]
        if em == "field": emu_idle(e, f0, f1, (hx, hy, 0), HEAD[j], seed=j * 31 + i)
        elif em == "watch": emu_idle(e, f0, f1, (hx * 1.0 - 2, -9.0 - (hy - 2.2) * 0.62, 0), R(-115) + HEAD[j] * 0.15, peck=False)
        elif em == "arrive":
            d0 = f0 + (j % 6) * 3
            emu_run(e, f0, d0, (hx + 30, hy, 0), (hx + 30, hy, 0)); emu_run(e, d0, f1, (hx + 30, hy, 0), (hx + 0.5, hy, 0), j)
        elif em == "scatter":
            g = j % 5; ang = R((-12, 35, 90, 145, 192)[g]) + random.uniform(-0.15, 0.15)
            c0 = (0.35 * hx, 6.5 + 0.35 * (hy - 6), 0)
            dd = random.uniform(15, 20)
            c1 = (c0[0] + math.cos(ang) * dd, max(2.0, c0[1] + math.sin(ang) * dd), 0)
            emu_run(e, f0, f1, c0, c1, j)
        elif em == "drink":
            if j >= 15: place(e["root"], f0, HIDE); place(e["root"], f1, HIDE); continue
            a_ = j * 2 * math.pi / 15 + 0.2; p = (WX + 5.8 * math.cos(a_), WY + 4.6 * math.sin(a_), 0)
            emu_idle(e, f0, f1, p, a_ + math.pi, seed=j + 99)
        elif em == "flee":
            rr = random.Random(j * 7 + i); grp = j % 4
            y = TY + (2.6, 4.0, 5.4, 6.8)[grp] + rr.uniform(-0.4, 0.4); x0 = (4 if s.get("truck") == "chase" else 30) + grp * 2.0 + rr.uniform(0, 6)
            emu_run(e, f0, f1, (x0, y, 0), (x0 + (32 if s.get("truck") == "chase" else 30) + rr.uniform(-4, 4), y + rr.uniform(-0.5, 0.5), 0), j)
        else: place(e["root"], f0, HIDE); place(e["root"], f1, HIDE)

    # --- people
    sm_ = s.get("soldiers", "away"); spose = s.get("spose", "stand")
    want = {}
    if sm_ == "gun":
        gx, gy, _ = POSTS[pm]
        want = {"gnr": ((gx, gy - 1.6, -0.85), face("+y"), "aim"), "cmdr": ((gx + 1.8, gy - 1.2, 0) if pm == "field" else HIDE, face("+y"), "point")}
    elif sm_ == "line":
        want = {"cmdr": ((-2.3, -7, 0), face("-y"), spose), "sgt": ((0, -7, 0), face("-y"), spose), "gnr": ((2.3, -7, 0), face("-y"), spose)}
    elif sm_ == "talk":
        want = {"cmdr": ((-11.1, 2.2, 0), R(-60), spose)}
    elif sm_ == "cmd":
        want = {"cmdr": ((E1[0], E1[1], 0), face("-y"), spose)}
    elif sm_ == "final":
        want = {"cmdr": ((E1[0] - 1.1, E1[1], 0), R(60), spose)}
    fm = s.get("farmer")
    if fm == "house": want["farmer"] = ((-13.4, 2.4, 0), face("-y"), s.get("fpose", "wave"))
    elif fm == "talk": want["farmer"] = ((-13.9, 2.2, 0), R(60), s.get("fpose", "no"))
    for nm, p in (("cmdr", cmdr), ("sgt", sgt), ("gnr", gnr), ("farmer", farmer)):
        if sm_ in ("truck", "truck_leave") and nm == "sgt" and keys:
            hd = 0.0 if tm != "leave" else math.pi
            ride(p, keys, (0.9, -0.4, 0.65), hd, R(90) + hd); pose_at(p, f0, "stand"); prevpose[id(p)] = "stand"; continue
        if sm_ in ("truck", "truck_leave") and nm in ("gnr", "cmdr") and keys:
            hd = 0.0 if tm != "leave" else math.pi
            off = (-1.9, 0.6, 0.7)
            if nm == "cmdr" and sm_ == "truck": place(p["root"], f0, HIDE); place(p["root"], f1, HIDE); continue
            if nm == "cmdr": off = (-0.8, -0.6, 0.7)
            if nm == "gnr" and sm_ == "truck_leave": off = (-2.2, 0.6, 0.7)
            rz = face("-y") if sm_ == "truck" else face("+y")
            ride(p, keys, off, hd, rz)
            pz = "aim" if sm_ == "truck" and s.get("truck") == "chase" else ("scared" if s.get("truck") == "bump" else "stand")
            pose_at(p, f0, prevpose[id(p)]); pose_at(p, min(f1, f0 + 5), pz); prevpose[id(p)] = pz
            continue
        if nm in want:
            loc, rz, pz = want[nm]
            place(p["root"], f0, loc, rz); place(p["root"], f1, loc, rz)
            if nm == "gnr" and s.get("jam"):
                pose_at(p, f0, "aim"); pose_at(p, jamf, "aim"); pose_at(p, jamf + 6, "scared"); prevpose[id(p)] = "scared"; continue
            if nm == "cmdr" and s.get("jam"):
                pose_at(p, f0, "point"); pose_at(p, jamf, "point"); pose_at(p, jamf + 6, "no"); prevpose[id(p)] = "no"; continue
            pose_at(p, f0, prevpose[id(p)]); pose_at(p, min(f1, f0 + 5), pz)
            if pz == "wave":
                for k, fk in enumerate(range(f0 + 8, f1, 6)):
                    p["sh"]["R"].rotation_euler = (0, R(-150 + (14 if k % 2 else -6)), 0); key(p["sh"]["R"], fk, "rotation_euler")
            if pz == "no":
                for k, fk in enumerate(range(f0 + 6, f0 + int(0.7 * n), 5)):
                    p["neck"].rotation_euler = (0, 0, R(14 if k % 2 else -14)); key(p["neck"], fk, "rotation_euler")
                p["neck"].rotation_euler = (0, 0, 0); key(p["neck"], f0 + int(0.7 * n) + 4, "rotation_euler")
            prevpose[id(p)] = pz
        else:
            place(p["root"], f0, HIDE); place(p["root"], f1, HIDE)

# visibility/colour keys jump; travel keys are linear
for ob in list(bpy.data.objects) + [w.node_tree] + [m.node_tree for m in bpy.data.materials if m.node_tree]:
    ad = getattr(ob, "animation_data", None)
    if ad and ad.action:
        fcs = getattr(ad.action, "fcurves", None)
        if fcs is None:
            fcs = [fc for l in getattr(ad.action, "layers", []) for st in l.strips for cb in st.channelbags for fc in cb.fcurves]
        for fc in fcs:
            if fc.data_path.startswith(("hide_", "nodes")) or (ob in CONST_LOC and fc.data_path == "location"):
                for kp in fc.keyframe_points: kp.interpolation = "CONSTANT"
            elif fc.data_path == "location" and (ob.name.startswith(("emu", "truck", "cmdr", "sgt", "gnr", "farmer", "Camera", "tgt"))):
                for kp in fc.keyframe_points: kp.interpolation = "LINEAR"
            elif ob.name.startswith(("ebody", "hip", "wheel", "fan")):
                for kp in fc.keyframe_points: kp.interpolation = "LINEAR"

if stills:
    os.makedirs(os.path.join(out, "stills"), exist_ok=True)
    for si, p in stills:
        si = int(si); f = fr(starts[si] + p * durs[si]); sc.frame_set(f)
        sc.render.filepath = os.path.join(out, "stills", f"s{si:02d}_{int(p * 100):02d}.png"); bpy.ops.render.render(write_still=True)
else:
    os.makedirs(os.path.join(out, "frames"), exist_ok=True)
    if "--range" in argv: j = argv.index("--range"); sc.frame_start, sc.frame_end = int(argv[j + 1]), int(argv[j + 2])
    sc.render.filepath = os.path.join(out, "frames", "f_"); bpy.ops.render.render(animation=True)
print("BLENDER DONE", TOTAL, "frames")
