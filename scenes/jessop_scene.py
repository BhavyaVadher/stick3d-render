"""Step 2 of the 3D Reel (Blender): build the sea + 3 liners + deck + lifeboat sets for the Violet Jessop Reel and render every frame.

  /Applications/Blender.app/Contents/MacOS/Blender -b -P blender3d/jessop_scene.py -- stories/true/jessop_unsinkable.json out/3d_jessop [--still SCENE,FRACTION ...] [--res 0.5]

Reads <out>/timing.json + <out>/tex/*.png from prep_audio.py. Writes <out>/frames/f_####.png (or <out>/stills/*.png with --still).
"""
import bpy, json, math, os, random, sys

argv = sys.argv[sys.argv.index("--") + 1:]
story = json.load(open(argv[0])); out = argv[1]
stills = [tuple(float(x) for x in a.split(",")) for i, a in enumerate(argv) if i > 0 and argv[i - 1] == "--still"]
res = float(argv[argv.index("--res") + 1]) if "--res" in argv else 1.0
tim = json.load(open(os.path.join(out, "timing.json"))); FPS = tim["fps"]; starts, durs = tim["starts"], tim["durs"]
TOTAL = int(round((starts[-1] + durs[-1]) * FPS))
fr = lambda T: int(round(T * FPS)) + 1
random.seed(3)

bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
sc.render.fps = FPS; sc.frame_start = 1; sc.frame_end = TOTAL
sc.render.resolution_x, sc.render.resolution_y = int(1080 * res), int(1920 * res)
for eng in ("BLENDER_EEVEE", "BLENDER_EEVEE_NEXT"):
    try: sc.render.engine = eng; break
    except TypeError: pass
try: sc.eevee.taa_render_samples = 24
except Exception: pass
if "--rcyc" in argv:   # GPU-less / cloud GPU path (Kaggle): Cycles + denoise
    sc.render.engine = "CYCLES"; sc.cycles.samples = 24; sc.cycles.use_denoising = True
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

def img_mat(name, path, strength=2.2):
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree; nt.nodes.clear()
    tex = nt.nodes.new("ShaderNodeTexImage"); tex.image = bpy.data.images.load(path)
    em = nt.nodes.new("ShaderNodeEmission"); em.inputs["Strength"].default_value = strength
    o = nt.nodes.new("ShaderNodeOutputMaterial"); nt.links.new(tex.outputs["Color"], em.inputs["Color"]); nt.links.new(em.outputs[0], o.inputs["Surface"])
    return m

def put(o, m, smooth=True, parent=None):
    if m: o.data.materials.append(m)
    if smooth and hasattr(o.data, "polygons"):
        for p in o.data.polygons: p.use_smooth = True
    if parent: o.parent = parent
    return o

def cube(size, loc, m, parent=None, rot=(0, 0, 0)):
    bpy.ops.mesh.primitive_cube_add(size=1, location=loc, rotation=rot); o = bpy.context.object; o.scale = size; return put(o, m, False, parent)

def cyl(r, d, loc, m, parent=None, rot=(0, 0, 0), v=24):
    bpy.ops.mesh.primitive_cylinder_add(vertices=v, radius=r, depth=d, location=loc, rotation=rot); return put(bpy.context.object, m, True, parent)

def sph(r, loc, m, parent=None, scale=(1, 1, 1), seg=32):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=seg, ring_count=seg // 2, radius=r, location=loc); o = bpy.context.object; o.scale = scale; return put(o, m, True, parent)

def empty(name, loc, parent=None):
    e = bpy.data.objects.new(name, None); bpy.context.collection.objects.link(e); e.location = loc
    if parent: e.parent = parent
    return e

def show(o, f, vis):
    o.hide_render = not vis; o.hide_viewport = not vis; o.keyframe_insert("hide_render", frame=f); o.keyframe_insert("hide_viewport", frame=f)


def showg(o, f, vis):
    for q in [o] + list(o.children_recursive): show(q, f, vis)

def key(o, f, *paths):
    for p in paths: o.keyframe_insert(p, frame=f)

def mat_color_key(m, f, rgb):
    b = m.node_tree.nodes["Principled BSDF"].inputs["Base Color"]; b.default_value = (*rgb, 1); b.keyframe_insert("default_value", frame=f)

def emit_key(m, f, v):
    b = m.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]; b.default_value = v; b.keyframe_insert("default_value", frame=f)


# ---------------------------------------------------------------- sea + sky (shared by every set)
SEA = mat("sea", (0.03, 0.2, 0.42), 0.22)
nt = SEA.node_tree; nz = nt.nodes.new("ShaderNodeTexNoise"); nz.inputs["Scale"].default_value = 3.0
bump = nt.nodes.new("ShaderNodeBump"); bump.inputs["Strength"].default_value = 0.25
nt.links.new(nz.outputs["Fac"], bump.inputs["Height"]); nt.links.new(bump.outputs["Normal"], nt.nodes["Principled BSDF"].inputs["Normal"])
bpy.ops.mesh.primitive_plane_add(size=4000, location=(300, 0, 0)); put(bpy.context.object, SEA, False)
w = bpy.data.worlds.new("w"); sc.world = w; w.use_nodes = True; BG = w.node_tree.nodes["Background"]
STAR = mat("star", (1, 1, 1), emit=8); stars = []
for k in range(220):
    stars.append(sph(random.uniform(1.2, 2.6), (random.uniform(-700, 1300), 900, random.uniform(30, 600)), STAR, seg=8))
bpy.ops.object.light_add(type="SUN", location=(300, 0, 50), rotation=(math.radians(50), 0, math.radians(-25))); sun = bpy.context.object

# ---------------------------------------------------------------- liner at the origin (bow +x), parented to "ship"
ship = empty("ship", (0, 0, 0))
HULL, BAND, WHITE, BUFF, BLACK = mat("hull", (0.03, 0.03, 0.035), 0.4), mat("band", (0.95, 0.95, 0.92), 0.5), mat("white", (0.95, 0.95, 0.92), 0.5), mat("buff", (0.85, 0.6, 0.25), 0.5), mat("black", (0.02, 0.02, 0.02), 0.3)
RED = mat("antifoul", (0.6, 0.1, 0.08), 0.6)
cube((17, 2.2, 1.6), (-0.5, 0, 0.8), HULL, ship); cube((17.02, 2.22, 0.5), (-0.5, 0, -0.2), RED, ship)
bpy.ops.mesh.primitive_cylinder_add(vertices=3, radius=1.27, depth=1.6, location=(8.6, 0, 0.8)); bow = put(bpy.context.object, HULL, False, ship); bow.scale = (1.6, 1, 1)
cube((17.04, 2.24, 0.18), (-0.5, 0, 1.55), BAND, ship)
bpy.ops.mesh.primitive_cylinder_add(vertices=3, radius=1.29, depth=0.18, location=(8.6, 0, 1.55)); put(bpy.context.object, BAND, False, ship).scale = (1.6, 1, 1)                               # hull top band (white / green)
cube((13, 1.9, 1.1), (-0.8, 0, 2.15), WHITE, ship); cube((10, 1.6, 0.8), (-0.8, 0, 3.1), WHITE, ship)
for x in (-4.6, -1.6, 1.4, 4.4):
    cyl(0.42, 2.0, (x - 0.8, 0, 4.4), BUFF, ship, rot=(0, math.radians(-8), 0)); cyl(0.43, 0.35, (x - 0.8 + 0.2, 0, 5.35), BLACK, ship, rot=(0, math.radians(-8), 0))
for x in (7.2, -8.0): cyl(0.05, 4.5, (x, 0, 3.6), BLACK, ship)
PORT = mat("port", (1, 0.85, 0.45), emit=0.01)
for side in (-1, 1):
    for x in range(-8, 8):
        for z in (0.8, 1.2): sph(0.08, (x + 0.3, side * 1.11, z), PORT, ship, seg=8)
    for x in range(-7, 5): sph(0.08, (x, side * 0.96, 2.2), PORT, ship, seg=8)
names = {}
for nm in ("OLYMPIC", "TITANIC", "BRITANNIC"):
    bpy.ops.object.text_add(location=(5.4, -1.13, 1.05), rotation=(math.radians(90), 0, 0)); t = bpy.context.object
    t.data.body = nm; t.data.size = 0.42; t.data.extrude = 0.01; t.data.align_x = "CENTER"; t.parent = ship
    t.data.materials.append(mat("name" + nm, (0.95, 0.9, 0.7) if nm != "BRITANNIC" else (0.05, 0.35, 0.12), emit=0.3)); names[nm] = t
GASH = mat("gash", (0.01, 0.01, 0.01), 0.9)
gash = cube((0.9, 0.06, 1.0), (-5.6, -1.13, 0.75), GASH, ship, rot=(0, math.radians(12), 0))
LIVERY = {"olympic": ((0.03, 0.03, 0.035), (0.95, 0.95, 0.92)), "titanic": ((0.03, 0.03, 0.035), (0.95, 0.95, 0.92)), "britannic": ((0.93, 0.93, 0.9), (0.05, 0.45, 0.15))}

# warship (HMS Hawke): grey, bow +x of its own; turned to point +y at the Olympic's starboard (-y) side aft
GREY, DGREY = mat("grey", (0.45, 0.47, 0.5), 0.6), mat("dgrey", (0.25, 0.26, 0.28), 0.6)
war = empty("war", (-5.5, -16, 0)); war.rotation_euler = (0, 0, math.radians(90))
cube((6.5, 1.3, 1.1), (0, 0, 0.45), GREY, war)
bpy.ops.mesh.primitive_cylinder_add(vertices=3, radius=0.75, depth=1.1, location=(3.6, 0, 0.45)); put(bpy.context.object, GREY, False, war).scale = (1.5, 1, 1)
cube((2.5, 0.9, 0.7), (-0.3, 0, 1.35), DGREY, war); cube((0.8, 0.6, 0.6), (1.2, 0, 1.6), DGREY, war)
for x in (-0.8, 0.2): cyl(0.22, 1.2, (x, 0, 2.2), DGREY, war)
cyl(0.04, 2.5, (1.8, 0, 2.4), BLACK, war)

# iceberg (starboard bow) + mine + blast
ICE = mat("ice", (0.85, 0.95, 1.0), 0.35, emit=0.45)
bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=2, radius=1, location=(9.5, -4.6, 0.5)); berg = put(bpy.context.object, ICE, False); berg.scale = (2.6, 2.0, 3.0)
random.seed(5)
for v in berg.data.vertices: v.co *= random.uniform(0.85, 1.15)
MINE = mat("mine", (0.08, 0.08, 0.09), 0.4, metal=0.6)
mine = empty("mine", (7.6, -2.2, 0.05)); sph(0.45, (0, 0, 0), MINE, mine)
for k in range(10):
    a, b = k * 2.4, (k % 3 - 1) * 0.6; d = (math.cos(a) * math.cos(b), math.sin(a) * math.cos(b), math.sin(b))
    cyl(0.04, 0.3, tuple(0.5 * c for c in d), MINE, mine, rot=(0, math.acos(max(-1, min(1, d[2]))), math.atan2(d[1], d[0])))
FIRE, SPRAY = mat("fire", (1, 0.55, 0.15), emit=10), mat("spray", (0.95, 0.97, 1), 0.6, emit=0.6)
blast = sph(1, (7.2, -1.6, 0.8), FIRE, scale=(1, 1, 1))
spray = [sph(random.uniform(0.3, 0.6), (7.2 + random.uniform(-1, 1), -1.8 + random.uniform(-0.6, 0.6), random.uniform(0.5, 4.5)), SPRAY, seg=12) for _ in range(14)]
spray_home = [tuple(sp.location) for sp in spray]

# ---------------------------------------------------------------- deck set at x=300 (Violet faces -y, sea behind her)
DX = 300
WOOD, RAIL = mat("wood", (0.62, 0.45, 0.28), 0.6), mat("rail", (0.95, 0.95, 0.92), 0.4)
cube((12, 7, 0.2), (DX, 0, 2.9), WOOD)
for k in range(-6, 7): cube((0.02, 7, 0.01), (DX + k * 0.6, 0, 3.005), mat("plank" + str(k), (0.45, 0.32, 0.2)))
for x in range(-5, 6): cyl(0.04, 1.1, (DX + x, 2.6, 3.55), RAIL)
for z in (3.6, 4.1): cyl(0.035, 10.2, (DX, 2.6, z), RAIL, rot=(0, math.radians(90), 0))
bpy.ops.mesh.primitive_torus_add(major_radius=0.38, minor_radius=0.09, location=(DX + 1.6, 2.55, 3.85), rotation=(math.radians(90), 0, 0))
ring = put(bpy.context.object, mat("buoy", (0.95, 0.2, 0.15), 0.5))
cube((0.3, 7, 3), (DX - 4.8, 0, 4.4), WHITE)                                      # cabin wall at the left with portholes
for y in (-1.5, 0, 1.5): cyl(0.22, 0.05, (DX - 4.64, y, 4.6), mat("pw" + str(y), (0.6, 0.8, 0.95), 0.2, emit=0.4), rot=(0, math.radians(90), 0))
cyl(0.5, 3.0, (DX - 2.5, 4.6, 5.8), BUFF); cyl(0.51, 0.5, (DX - 2.5, 4.6, 7.2), BLACK)    # a funnel behind

# ---------------------------------------------------------------- lifeboat set at x=600 (+ Britannic stern + propellers behind)
BX = 600
boat = empty("boat", (BX, 0, 0))
LB, LBIN = mat("lifeboat", (0.95, 0.95, 0.9), 0.5), mat("lbin", (0.55, 0.38, 0.22), 0.6)
sph(1, (0, 0, 0.15), LB, boat, scale=(2.6, 1.0, 0.55)); cube((3.6, 0.9, 0.05), (0, 0, 0.55), LBIN, boat)
INK0 = mat("ink0", (0.02, 0.02, 0.03), 0.3)
for k, x in enumerate((-1.6, -0.6, 1.4)):                                          # other survivors (simple, coats + hats)
    c = (0.22, 0.25, 0.35) if k != 1 else (0.4, 0.3, 0.25)
    cyl(0.28, 0.8, (x, 0.25, 0.95), mat("coat" + str(k), c), boat); sph(0.3, (x, 0.25, 1.6), mat("pskin" + str(k), (0.95, 0.85, 0.75), 0.5), boat)
    cyl(0.3, 0.12, (x, 0.25, 1.85), mat("hat" + str(k), (0.12, 0.1, 0.1)), boat)
    for ex in (-0.1, 0.1): sph(0.045, (x + ex, -0.03, 1.64), INK0, boat, seg=10)
for s_ in (-1, 1): cyl(0.04, 2.6, (0.3, s_ * 1.3, 0.6), LBIN, boat, rot=(math.radians(70 * s_), 0, 0))
stern = empty("stern", (BX, 9, -1.5))
SW, SG = mat("sternwhite", (0.93, 0.93, 0.9), 0.5), mat("sterngreen", (0.05, 0.45, 0.15), 0.5)
cube((9, 6, 9), (0, 3.2, 4.0), SW, stern); cube((9.05, 6.05, 0.4), (0, 3.2, 7.2), SG, stern)
cube((9.05, 6.05, 3.2), (0, 3.2, 0.9), RED, stern); cube((0.5, 2.2, 3.2), (0, 0.9, 1.6), RED, stern)   # red lower hull + rudder
props = []
for x in (-3, -1.5, 0, 1.5, 3): sph(0.16, (x, 0.18, 6.2), mat("sp" + str(x), (0.25, 0.3, 0.35), 0.3), stern, scale=(1, 0.3, 1))
for x in (-3.0, 3.0):
    pe = empty("prop", (x, -0.6, 2.0), stern); props.append(pe); cyl(0.12, 1.0, (x, -0.1, 2.0), BUFF, stern, rot=(math.radians(90), 0, 0))
    cyl(0.35, 0.6, (0, 0, 0), BUFF, pe, rot=(math.radians(90), 0, 0))
    for k in range(3):
        a = k * 2 * math.pi / 3
        b = sph(1, (0.85 * math.sin(a), 0, 0.85 * math.cos(a)), mat("blade", (0.8, 0.6, 0.3), 0.3, metal=0.8), pe, scale=(0.55, 0.05, 0.85)); b.rotation_euler = (0, -a, 0)
FOAM = mat("foam", (0.95, 0.97, 1), 0.6, emit=0.5)
bpy.ops.mesh.primitive_torus_add(major_radius=0.95, minor_radius=0.12, location=(BX + 2.2, -2.0, 0.0)); ring_v = put(bpy.context.object, FOAM); ring_v.scale = (1, 1, 0.35)
churn = []
for x in (-3.0, 3.0):
    bpy.ops.mesh.primitive_torus_add(major_radius=1.1, minor_radius=0.18, location=(BX + x, 8.3, 0.04)); churn.append(put(bpy.context.object, FOAM))
SPL = [sph(random.uniform(0.2, 0.45), (0, 0, 0), SPRAY, seg=12) for _ in range(10)]

# ---------------------------------------------------------------- Violet (big round head, hair bun, cap), faces -y
SKIN, HAIR, INK = mat("skin", (0.98, 0.9, 0.82), 0.5), mat("hair", (0.28, 0.16, 0.08), 0.6), mat("ink", (0.02, 0.02, 0.03), 0.3)
ARM = mat("arm", (0.12, 0.14, 0.28))
NAVY, APRON, NURSE = mat("navy", (0.12, 0.14, 0.28)), mat("apron", (0.97, 0.97, 0.95), 0.6), mat("nurse", (0.9, 0.92, 0.95), 0.6)
vi = empty("violet", (DX, 0.8, 3.0))
stew, nur = empty("stew", (0, 0, 0), vi), empty("nur", (0, 0, 0), vi)
for grp, dress in ((stew, NAVY), (nur, NURSE)):
    bpy.ops.mesh.primitive_cone_add(vertices=32, radius1=0.55, radius2=0.3, depth=1.3, location=(0, 0, 0.65)); put(bpy.context.object, dress, True, grp)
    cyl(0.3, 0.5, (0, 0, 1.45), dress, grp); sph(0.32, (0, 0, 1.68), dress, grp, scale=(1, 1, 0.45))
    if grp is stew: sph(0.16, (0, -0.25, 1.78), APRON, grp, scale=(1.3, 0.5, 0.35))
    else: sph(1, (0, -0.44, 0.75), APRON, grp, scale=(0.32, 0.05, 0.5))
neck = empty("vneck", (0, 0, 1.75), vi)
sph(0.55, (0, 0, 0.45), SKIN, neck, scale=(1, 0.95, 1))
sph(0.58, (0, 0.08, 0.58), HAIR, neck, scale=(1, 0.9, 0.85)); sph(0.24, (0, 0.42, 0.85), HAIR, neck)
capS = cyl(0.3, 0.1, (0, -0.05, 1.08), APRON, stew); capS.parent = neck; capS.location = (0, -0.05, 1.0)
veil = sph(0.6, (0, 0.2, 0.64), NURSE, None, scale=(1.03, 0.8, 0.9)); veil.parent = neck
for dx in (-0.19, 0.19): sph(0.075, (dx, -0.5, 0.5), INK, neck)
brows = [cube((0.15, 0.03, 0.03), (dx, -0.5, 0.64), INK, neck) for dx in (-0.19, 0.19)]
for dx in (-0.3, 0.3): sph(0.08, (dx, -0.44, 0.36), mat("cheek" + str(dx), (1, 0.6, 0.6), 0.6), neck, scale=(1, 0.4, 0.7))
bpy.ops.mesh.primitive_torus_add(major_radius=0.12, minor_radius=0.022, location=(0, -0.5, 0.3), rotation=(math.radians(80), 0, 0)); smile = put(bpy.context.object, INK, True, neck)
import bmesh
bm = bmesh.new(); bm.from_mesh(smile.data); bmesh.ops.delete(bm, geom=[v for v in bm.verts if v.co.y > 0.005], context="VERTS"); bm.to_mesh(smile.data); bm.free()
mouth_o = sph(0.07, (0, -0.51, 0.25), INK, neck, scale=(1, 0.4, 1.25)); mouth_flat = cube((0.18, 0.03, 0.03), (0, -0.51, 0.28), INK, neck)
sh = {}
for side, dx in (("L", -0.36), ("R", 0.36)):
    e = empty("vsh" + side, (dx, 0, 1.6), vi); cyl(0.075, 0.68, (0, 0, -0.34), ARM, e); sph(0.1, (0, 0, -0.72), SKIN, e); sh[side] = e

POSES = {   # (L shoulder deg xyz, R shoulder deg xyz, neck deg xyz, mouth, brow lift, brow tilt)
    "stand":  ((0, 10, 0), (0, -10, 0), (0, 0, 0), "smile", 0, 0),
    "wave":   ((0, 10, 0), (0, -150, 0), (0, 0, 0), "smile", 0.03, 0),
    "brave":  ((0, 35, 0), (0, -35, 0), (-5, 0, 0), "smile", 0.03, 0),
    "no":     ((-25, 20, 0), (-25, -20, 0), (0, 0, 0), "flat", 0.0, -4),
    "sit":    ((-45, 8, 0), (-45, -8, 0), (0, 0, 0), "flat", 0.02, 6),
    "scared": ((-150, 25, 0), (-150, -25, 0), (8, 0, 0), "o", 0.06, 14),
}
def pose_at(f, name):
    l, r, n, m, lift, tilt = POSES[name]
    for e, v in ((sh["L"], l), (sh["R"], r), (neck, n)):
        e.rotation_euler = tuple(math.radians(a) for a in v); key(e, f, "rotation_euler")
    for b, s_ in zip(brows, (-1, 1)):
        b.location.z = 0.64 + lift; b.rotation_euler = (0, math.radians(tilt * s_), 0); key(b, f, "location", "rotation_euler")
def mouth_at(f, m):
    for o, k in ((smile, "smile"), (mouth_o, "o"), (mouth_flat, "flat")): show(o, f, m == k)

# ---------------------------------------------------------------- camera shots: (pos0, target0, pos1, target1)
VF = (DX, 0.8, 5.0)
SHOTS = {
    "deck_close": ((DX + 0.35, -2.0, 5.15), VF, (DX + 0.25, -1.7, 5.1), VF),
    "deck_wide":  ((DX + 2.0, -5.6, 5.6), (DX, 1.2, 4.4), (DX + 1.5, -4.9, 5.4), (DX, 1.2, 4.4)),
    "deck_out":   ((DX + 0.4, -2.6, 5.0), (DX, 0.8, 4.8), (DX + 1.2, -6.5, 6.0), (DX, 1.2, 4.4)),
    "ship_side":  ((23, -24, 6.5), (0, 0, 2.2), (20, -21, 5.8), (0, 0, 2.2)),
    "ship_bow":   ((22, -17, 5.5), (2, 0, 2.4), (20, -15.5, 5.0), (1.5, 0, 2.4)),
    "ship_stern": ((-21, -20, 6.5), (-2, 0, 1.8), (-19, -18, 6.0), (-2, 0, 1.8)),
    "crash":      ((-24, -15, 3.2), (-4, -3, 1.4), (-22, -13.5, 3.0), (-4, -3, 1.4)),
    "iceberg":    ((26, -14, 10), (4, -1.5, 1.0), (24, -12.5, 9), (4, -1.5, 1.0)),
    "ship_high":  ((12, -18, 8), (1, 0, 0.6), (10.5, -16, 7), (1.5, 0, 0.3)),
    "mine":       ((23, -20, 6.0), (3, -1, 1.8), (21.5, -18.5, 5.5), (3, -1, 1.8)),
    "boat":       ((BX + 3.0, -5.8, 2.9), (BX, 0, 1.1), (BX + 2.6, -5.2, 2.7), (BX, 0, 1.2)),
    "boat_prop":  ((BX + 9.5, -9.0, 6.5), (BX - 0.6, 3.8, 0.8), (BX + 8.5, -7.5, 6.0), (BX - 0.3, 5.0, 0.8)),
    "jump":       ((BX + 1.0, -11.0, 3.4), (BX + 1.4, 1.0, 1.0), (BX + 1.2, -10.2, 3.2), (BX + 1.8, 0.5, 0.9)),
}
bpy.ops.object.camera_add(); cam = bpy.context.object; sc.camera = cam; cam.data.lens = 26; cam.data.clip_end = 3000
bpy.ops.object.light_add(type="POINT", location=(0, 0, 0)); camfill = bpy.context.object; camfill.parent = cam; camfill.location = (0.6, 0.8, 0); camfill.data.energy = 120; camfill.data.shadow_soft_size = 1.5
tgt = empty("tgt", (0, 0, 2)); c = cam.constraints.new("TRACK_TO"); c.target = tgt; c.track_axis = "TRACK_NEGATIVE_Z"; c.up_axis = "UP_Y"

# ---------------------------------------------------------------- per scene
def sea_world(f, night):
    BG.inputs["Color"].default_value = (0.02, 0.03, 0.07, 1) if night else (0.42, 0.66, 0.95, 1); BG.inputs["Strength"].default_value = 1.0
    BG.inputs["Color"].keyframe_insert("default_value", frame=f)
    mat_color_key(SEA, f, (0.02, 0.07, 0.16) if night else (0.03, 0.2, 0.42))
    sun.data.energy = 1.8 if night else 4.0; sun.data.color = (0.55, 0.65, 1.0) if night else (1, 0.96, 0.88); key(sun.data, f, "energy", "color")
    emit_key(PORT, f, 6 if night else 0)
    for st in stars: show(st, f, night)

def ship_key(f, sink, roll=0.0):
    ship.location = (0, 0, -2.6 * sink); ship.rotation_euler = (math.radians(roll), math.radians(16 * sink), 0); key(ship, f, "location", "rotation_euler")

for o in [war, mine, berg, blast, gash, stern, ring_v] + churn + spray + SPL: showg(o, 1, False)
prev = "stand"
for i, s in enumerate(story["scenes"]):
    f0, f1 = fr(starts[i]), fr(starts[i] + durs[i]) - 1; n = f1 - f0 + 1
    shots = s["shot"] if isinstance(s["shot"], list) else [s["shot"]]
    for k, name in enumerate(shots):
        a = f0 + int(k * n / len(shots)); z = f0 + int((k + 1) * n / len(shots)) - 1
        p0, t0, p1, t1 = SHOTS[name]
        for f, p, t in ((a, p0, t0), (z, p1, t1)):
            cam.location = p; tgt.location = t; key(cam, f, "location"); key(tgt, f, "location")
    night = s.get("night", False); sea_world(f0, night)
    shipname = s.get("ship") or "olympic"
    hull, band = LIVERY[shipname]; mat_color_key(HULL, f0, hull); mat_color_key(BAND, f0, band); mat_color_key(WHITE, f0, (0.95, 0.95, 0.92))
    for nm, t in names.items(): show(t, f0, nm.lower() == shipname)
    sk = s.get("sink", [0, 0]); ship_key(f0, sk[0]); ship_key(f1, sk[1])
    pr = s.get("props", []); anim = s.get("anim")
    show(berg, f0, "iceberg" in pr); showg(stern, f0, "stern" in pr); show(gash, f0, bool(s.get("damage")))
    showg(war, f0, anim == "crash"); showg(mine, f0, "mine" in pr)
    for o in [blast, ring_v] + spray + SPL: show(o, f0, False)
    for o in churn: show(o, f0, "stern" in pr)
    hit = f0 + int(s.get("sfx_at", 0.5) * n)
    if anim == "crash":
        war.location = (-5.5, -16, 0); key(war, f0, "location"); war.location = (-5.5, -5.9, 0); key(war, hit, "location")
        war.location = (-5.5, -6.4, 0); key(war, hit + 8, "location"); key(war, f1, "location")
        show(gash, hit, True)
        for sp in spray[:8]:
            sp.location = (-5.5 + random.uniform(-1, 1), -1.6 + random.uniform(-0.5, 0.3), random.uniform(0.3, 2.2)); key(sp, hit, "location"); show(sp, hit, True); show(sp, hit + 24, False)
            sp.location = (-5.5 + random.uniform(-1, 1), -1.6, 0.6); key(sp, f0 + 1, "location")
        for f, r in ((hit, 0), (hit + 3, 6), (hit + 8, -3.5), (hit + 14, 1), (hit + 20, 0)): ship_key(min(f, f1), 0, r)
    if anim == "mine":
        showg(mine, hit, False); show(blast, hit, True); show(blast, hit + 9, False)
        blast.scale = (0.3, 0.3, 0.3); key(blast, hit, "scale"); blast.scale = (2.6, 2.6, 2.2); key(blast, hit + 8, "scale")
        for sp, h in zip(spray, spray_home): sp.location = h; key(sp, f0, "location")
        for sp in spray: show(sp, hit + 2, True); show(sp, min(f1, hit + 22), False)
        ship_key(hit, 0); ship_key(f1, 0.12)
    # Violet: where she is this scene
    where = s.get("violet")
    if where == "deck": vi.location = (DX, 0.8, 3.0)
    elif where == "boat": vi.location = (BX + 0.4, 0.0, -0.55)
    else: vi.location = (DX, 0.8, -50)
    key(vi, f0, "location"); key(vi, f1, "location"); vi.rotation_euler = (0, 0, 0); key(vi, f0, "rotation_euler")
    nurse = s.get("outfit") == "nurse"
    for o in stew.children: show(o, f0, not nurse)
    for o in nur.children: show(o, f0, nurse)
    show(capS, f0, not nurse); show(veil, f0, nurse)
    mat_color_key(ARM, f0, (0.9, 0.92, 0.95) if nurse else (0.12, 0.14, 0.28))
    # boat drifting toward the propellers, bobbing
    by = 0.0
    if "stern" in pr and anim == "jump":
        boat.location = (BX, 0, 0); key(boat, f0, "location"); key(boat, f1, "location")
        for pe in props:
            pe.rotation_euler = (0, 0, 0); key(pe, f0, "rotation_euler"); pe.rotation_euler = (0, math.radians(-160 * n / FPS), 0); key(pe, f1, "rotation_euler")
    elif "stern" in pr:
        boat.location = (BX, -0.5, 0); key(boat, f0, "location"); boat.location = (BX, 3.0, 0); key(boat, f1, "location")
        for pe in props:
            pe.rotation_euler = (0, 0, 0); key(pe, f0, "rotation_euler"); pe.rotation_euler = (0, math.radians(-160 * n / FPS), 0); key(pe, f1, "rotation_euler")
        if where == "boat":
            vi.location = (BX + 0.4, -0.5, -0.55); key(vi, f0, "location"); vi.location = (BX + 0.4, 3.0, -0.55); key(vi, f1, "location")
    else:
        boat.location = (BX, 0, 0); key(boat, f0, "location"); key(boat, f1, "location")
    if anim == "jump":   # leaps out of the boat toward the camera side, splashes, head comes back up
        j0 = f0 + int(0.15 * n); j1 = f0 + int(0.42 * n); j2 = f0 + int(0.7 * n)
        vi.location = (BX + 0.4, -0.2, -0.55); key(vi, j0, "location")
        vi.location = (BX + 1.5, -1.3, 0.6); key(vi, (j0 + j1) // 2, "location")
        vi.rotation_euler = (0, 0, 0); key(vi, j0, "rotation_euler"); vi.rotation_euler = (math.radians(-35), math.radians(25), 0); key(vi, (j0 + j1) // 2, "rotation_euler")
        vi.rotation_euler = (0, 0, 0); key(vi, j1 + 4, "rotation_euler"); key(vi, f1, "rotation_euler")
        show(ring_v, j1 + 6, True)
        vi.location = (BX + 2.2, -2.0, -3.6); key(vi, j1, "location"); key(vi, j1 + 4, "location")
        vi.location = (BX + 2.2, -2.0, -0.8); key(vi, j2, "location"); key(vi, f1, "location")
        for q, sp in enumerate(SPL):
            sp.location = (BX + 2.2 + random.uniform(-0.8, 0.8), -2.0 + random.uniform(-0.6, 0.6), random.uniform(0.1, 1.4)); key(sp, j1, "location")
            show(sp, j1, True); show(sp, j1 + 12, False)
        pose_at(f0, prev); pose_at(j0, "scared"); mouth_at(f0, "o"); pose_at(j2, "wave"); mouth_at(j2, "smile")
        for k, fk in enumerate(range(j2 + 6, f1, 6)):
            sh["R"].rotation_euler = (0, math.radians(-150 + (14 if k % 2 else -6)), 0); key(sh["R"], fk, "rotation_euler")
        prev = "wave"; continue
    # pose blend + small motions
    pose_at(f0, prev); pose_at(min(f1, f0 + 6), s.get("pose", "stand")); mouth_at(f0, POSES[s.get("pose", "stand")][3])
    if s.get("pose", "stand") == "wave":
        for k, fk in enumerate(range(f0 + 8, f1, 6)):
            sh["R"].rotation_euler = (0, math.radians(-150 + (14 if k % 2 else -6)), 0); key(sh["R"], fk, "rotation_euler")
    if s.get("pose", "stand") == "no":
        for k, fk in enumerate(range(f0 + 6, f0 + int(0.7 * n), 5)):
            neck.rotation_euler = (0, 0, math.radians(16 if k % 2 else -16)); key(neck, fk, "rotation_euler")
        neck.rotation_euler = (0, 0, 0); key(neck, f0 + int(0.7 * n) + 4, "rotation_euler")
    if s.get("pose", "stand") == "scared":
        for fk in range(f0 + 8, f1, 4):
            neck.rotation_euler = (math.radians(8), 0, math.radians(3 * (1 if (fk // 4) % 2 else -1))); key(neck, fk, "rotation_euler")
    prev = s.get("pose", "stand")

# jumps (visibility, world, colours, emission) must not fade
for ob in list(bpy.data.objects) + [sun.data, w.node_tree] + [m.node_tree for m in bpy.data.materials if m.node_tree]:
    ad = getattr(ob, "animation_data", None)
    if ad and ad.action:
        fcs = getattr(ad.action, "fcurves", None)
        if fcs is None:
            fcs = [fc for l in getattr(ad.action, "layers", []) for st in l.strips for cb in st.channelbags for fc in cb.fcurves]
        for fc in fcs:
            if fc.data_path.startswith(("hide_", "energy", "color", "nodes")):
                for kp in fc.keyframe_points: kp.interpolation = "CONSTANT"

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
