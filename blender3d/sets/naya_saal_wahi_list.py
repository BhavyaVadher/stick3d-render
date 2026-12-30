"""Set for 'Naye saal ka resolution' (Hindi comedy): Indian living room, Pappu / Chintu / Mummy / Papa in a row in front of the sofa.
Scene fields: shot (cu_p cu_p2 cu_c cu_c2 cu_m cu_m2 cu_a cu_a2 two), show (list of p/c/m/a), say_by, pp/pc/pm/pa poses, pp2.. mid-scene poses."""
import os, sys; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from kit3d import *

world(sky=(0.8, 0.8, 0.85), strength=0.45, sun=1.6, sun_rot=(50, 0, -20))
for _l in bpy.data.lights:
    if _l.type == 'SUN':
        _l.angle = 0.35
        if hasattr(_l, 'use_contact_shadow'): _l.use_contact_shadow = False
ground((0.5, 0.4, 0.3), bump=0.05)
room = empty("room", (0, 0, 0))
cube((60, 24, 0.1), (0, -4, 0.05), col((0.55, 0.42, 0.3), 0.5), room)                     # floor
cube((40, 0.3, 20), (0, 4.0, 10), col((0.62, 0.72, 0.5), 0.9), room)                      # sage wall
cube((40, 0.3, 0.35), (0, 3.8, 0.18), col((0.4, 0.3, 0.22), 0.8), room)                   # skirting
# sofa behind the family
cube((12.5, 1.6, 1.1), (0, 2.9, 0.65), col((0.6, 0.25, 0.22), 0.8), room)
cube((12.5, 0.6, 2.2), (0, 3.5, 1.5), col((0.55, 0.22, 0.2), 0.8), room)
for dx in (-4.8, 4.8): cube((0.9, 1.7, 1.6), (dx, 2.9, 0.85), col((0.5, 0.2, 0.18), 0.8), room)
for dx, c_ in ((-3.2, (0.95, 0.75, 0.2)), (3.4, (0.2, 0.55, 0.6))): cube((1.0, 0.4, 1.0), (dx, 2.6, 1.7), col(c_, 0.8), room)
# banner on the wall, clock, window, calendar
cube((6.6, 0.1, 1.3), (0, 3.7, 6.6), col((0.9, 0.55, 0.15), 0.8), room)
text("HAPPY NEW YEAR", (0, 3.6, 6.4), 0.6, col((0.98, 0.95, 0.85), 0.7), room)
for _o in list(room.children):
    if _o.location.z > 5.5 and abs(_o.location.x) < 4: _o.visible_shadow = False   # banner must not drop a shadow bar into close-ups
clk = empty("clock", (-12.5, 3.7, 5.6), room)
cyl(0.9, 0.12, (0, 0, 0), col((0.95, 0.95, 0.92), 0.4), clk, rot=(R(90), 0, 0), v=32)
h1 = empty("h1", (0, -0.1, 0), clk); h1.rotation_euler = (0, R(60), 0); cube((0.08, 0.05, 0.45), (0, 0, 0.22), col((0.1, 0.1, 0.1), 0.5), h1)
h2 = empty("h2", (0, -0.12, 0), clk); cube((0.06, 0.05, 0.65), (0, 0, 0.32), col((0.1, 0.1, 0.1), 0.5), h2)
cube((2.4, 0.1, 3.0), (13.0, 3.8, 5.0), col((0.7, 0.85, 0.98), 0.2, emit=0.4), room)
cube((3.0, 0.12, 0.2), (13.0, 3.7, 3.4), col((0.45, 0.32, 0.2), 0.8), room)
# marigold rangoli on the floor corner + plant
for k, (rx, ry, rr, c_) in enumerate([(-9.5, 0.5, 1.2, (0.95, 0.5, 0.1)), (-9.5, 0.5, 0.8, (0.9, 0.2, 0.3)), (-9.5, 0.5, 0.4, (0.98, 0.85, 0.2))]):
    cyl(rr, 0.03, (rx, ry, 0.13 + k * 0.01), col(c_, 0.8), room, v=32)
cyl(0.4, 0.8, (9.8, 1.8, 0.45), col((0.7, 0.35, 0.2), 0.8), room); sph(0.8, (9.8, 1.8, 1.5), col((0.25, 0.5, 0.25), 0.9), room)

pappu = person("pappu", col((0.2, 0.45, 0.85), 0.8), col((0.15, 0.15, 0.2), 0.8), hair=(0.1, 0.07, 0.05))
chintu = person("chintu", col((0.95, 0.75, 0.1), 0.8), col((0.2, 0.3, 0.55), 0.8), hair=(0.1, 0.07, 0.05))
mummy = person("mummy", col((0.85, 0.2, 0.35), 0.8), col((0.85, 0.2, 0.35), 0.8), hair=(0.08, 0.05, 0.04), bun=True, dress=True)
papa = person("papa", col((0.95, 0.93, 0.85), 0.8), col((0.3, 0.25, 0.2), 0.8), hair=(0.1, 0.08, 0.06), moustache=True)

X = {"p": -5.4, "c": -1.8, "m": 1.8, "a": 5.4}
SC = {"p": 1.0, "c": 0.75, "m": 1.0, "a": 1.0}
WHO = {"p": (pappu, "pp"), "c": (chintu, "pc"), "m": (mummy, "pm"), "a": (papa, "pa")}
NAMES = {"pappu": "p", "chintu": "c", "mummy": "m", "papa": "a", "": ""}
FZ = 1.75

def cu(x, k, d0, d1, side=0.0):
    tz = (FZ + 0.4) * k; d0, d1 = d0 * k, d1 * k
    return ((x + side, -d0, tz + 0.1), (x, 0, tz), (x + side, -d1, tz + 0.1), (x, 0, tz))

def shot_for(s):
    nm = s["shot"]
    if nm == "two":
        c = 0.0   # two-shots are always centred on the wall banner
        return {"two": ((c, -6.7, 3.0), (c, 0, 2.2), (c, -6.3, 2.9), (c, 0, 2.2))}, 24
    who = nm[3]; side = 0.2 if nm.endswith("2") else 0.0
    d0, d1 = (4.8, 4.5) if not nm.endswith("2") else (4.5, 4.8)
    return {nm: cu(X[who], SC[who], d0, d1, side)}, 40

def pose2(d, f, name, cu):
    pose_at(d, f, name)
    if not cu: return
    for side in ("L", "R"):          # close-ups: no sideways arms (they would leave the narrow frame); face + raised arms stay
        e = d["sh"][side]; x_, y_, z_ = e.rotation_euler; yd = math.degrees(y_)
        if 40 < abs(yd) < 125:
            e.rotation_euler = (x_, math.copysign(R(30), yd), z_); key(e, f, "rotation_euler")

for i, s in each_scene():
    SH, ln = shot_for(s)
    shot(s["shot"], SH)
    cam.data.lens = ln; cam.data.keyframe_insert("lens", frame=S.f0); cam.data.keyframe_insert("lens", frame=S.f1)
    show_ = s.get("show", [])
    for k, (d, pk) in WHO.items():
        if k not in show_: hide(d); continue
        x = X[k]
        if s["shot"] == "two":
            a, b = show_; x = -1.4 if k == a else 1.4
        put_person(d, (x, 0.0), "-y", s.get(pk, "stand"), scale=SC[k])
        _cu = s["shot"] != "two"; p1 = s.get(pk, "stand"); p2 = s.get(pk + "2")
        pose2(d, S.f0, p1, _cu); pose2(d, S.f1, p2 or p1, _cu)   # pose change is a quick snap at mid-line (no arm sweep through the frame edge)
        if p2: pose2(d, S.at(0.45), p1, _cu); pose2(d, S.at(0.5), p2, _cu); pose2(d, S.f1, p2, _cu)
        if NAMES[s.get("say_by", "")] == k:
            nvoice = int(tim["voice_lens"][i] * FPS)
            for n, f in enumerate(range(S.f0, S.f0 + max(2, min(nvoice, S.n)), 3)):
                for mk, o in d["mouth"].items(): show(o, f, mk == ("o" if n % 2 == 0 else "flat"))
            endm = POSES[s.get(pk + "2", s.get(pk, "stand"))][3]
            for mk, o in d["mouth"].items(): show(o, min(S.f1, S.f0 + nvoice), mk == endm)
finish(linear=("pappu", "chintu", "papa", "mummy"))
