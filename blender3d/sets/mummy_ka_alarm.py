"""Set for 'Mummy ka alarm' (Hindi comedy): Pappu's bedroom; Pappu in bed (centre), Papa left, Mummy right.
Scene fields: shot (cu_m cu_m2 cu_p cu_p2 cu_a cu_a2 bed two), show (list of a/p/m), say_by, pa/pp/pm poses, pa2/pp2/pm2 mid-scene poses."""
import os, sys; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from kit3d import *

world(sky=(0.8, 0.8, 0.85), strength=0.45, sun=1.6, sun_rot=(50, 0, -20))
for _l in bpy.data.lights:
    if _l.type == 'SUN':
        _l.angle = 0.35
        if hasattr(_l, 'use_contact_shadow'): _l.use_contact_shadow = False
ground((0.6, 0.45, 0.35), bump=0.05)
room = empty("room", (0, 0, 0))
cube((60, 24, 0.1), (0, -4, 0.05), col((0.62, 0.45, 0.32), 0.5), room)                    # wooden floor
cube((40, 0.3, 20), (0, 4.0, 10), col((0.35, 0.58, 0.6), 0.9), room)                      # teal back wall
cube((40, 0.3, 0.35), (0, 3.8, 0.18), col((0.9, 0.9, 0.85), 0.8), room)                   # skirting
# window with curtains (left of centre, behind Papa) and a framed picture (right, behind Mummy)
cube((3.6, 0.1, 3.0), (-4.5, 3.8, 3.6), col((0.7, 0.85, 0.98), 0.2, emit=0.4), room)
cube((0.2, 0.12, 3.2), (-6.8, 3.75, 3.6), col((0.9, 0.7, 0.25), 0.6), room); cube((0.2, 0.12, 3.2), (-2.2, 3.75, 3.6), col((0.9, 0.7, 0.25), 0.6), room)
cube((1.8, 0.1, 1.3), (7.4, 3.8, 3.8), col((0.45, 0.28, 0.18), 0.7), room); cube((1.5, 0.12, 1.0), (7.4, 3.75, 3.8), col((0.95, 0.75, 0.4), 0.6), room)
# wall clock above the bed showing 5:00
clk = empty("clock", (0, 3.7, 7.8), room)
cyl(0.9, 0.12, (0, 0, 0), col((0.95, 0.95, 0.92), 0.4), clk, rot=(R(90), 0, 0), v=32)
h5 = empty("h5", (0, -0.1, 0), clk); h5.rotation_euler = (0, R(150), 0); cube((0.09, 0.05, 0.45), (0, 0, 0.22), col((0.1, 0.1, 0.1), 0.5), h5)
h12 = empty("h12", (0, -0.12, 0), clk); cube((0.06, 0.05, 0.7), (0, 0, 0.35), col((0.1, 0.1, 0.1), 0.5), h12)
# bed: headboard behind Pappu, mattress + blanket in front so he looks like he sits in bed
bed = empty("bed", (0, 0, 0), room)
cube((3.4, 0.25, 3.0), (0, 0.9, 1.5), col((0.45, 0.28, 0.15), 0.7), bed)                    # headboard
cube((3.2, 2.6, 0.7), (0, -0.4, 0.45), col((0.9, 0.9, 0.85), 0.8), bed)                    # mattress
cube((3.3, 1.6, 0.55), (0, -1.0, 1.0), col((0.8, 0.3, 0.25), 0.9), bed)                   # blanket (red)
cube((3.3, 0.15, 0.65), (0, -1.82, 0.95), col((0.62, 0.22, 0.2), 0.9), bed)                # blanket fold
for px in (-0.8, 0.8): sph(0.5, (px, 0.45, 1.25), col((0.97, 0.97, 0.95), 0.9), bed, scale=(1.1, 0.5, 0.6))   # pillows
# bedside table with the phone (right of bed)
tab = empty("table", (2.5, 0.2, 0), room)
cube((1.2, 1.0, 1.1), (0, 0, 0.55), col((0.5, 0.32, 0.2), 0.7), tab)
phone = empty("phone", (2.5, 0.0, 1.2), room)
cube((0.45, 0.08, 0.85), (0, 0, 0.0), col((0.08, 0.08, 0.1), 0.3), phone)
cube((0.38, 0.03, 0.75), (0, -0.05, 0.0), col((0.3, 0.9, 0.5), 0.3, emit=1.5), phone)

rings = [torus(0.5 + 0.25 * k, 0.04, (2.5, -0.1, 1.2), col((1.0, 0.85, 0.1), 0.3, emit=3.0), None, rot=(R(90), 0, 0)) for k in range(2)]
for _o in rings: _o.hide_render = True
mummy = person("mummy", col((0.85, 0.2, 0.35), 0.8), col((0.85, 0.2, 0.35), 0.8), hair=(0.08, 0.05, 0.04), bun=True, dress=True)
papa = person("papa", col((0.95, 0.93, 0.85), 0.8), col((0.3, 0.25, 0.2), 0.8), hair=(0.1, 0.08, 0.06), moustache=True)
pappu = person("pappu", col((0.2, 0.45, 0.85), 0.8), col((0.15, 0.15, 0.2), 0.8), hair=(0.1, 0.07, 0.05))

def cu(x, tz, d0, d1, side=0.0, k=1.0):
    d0, d1 = d0 * k, d1 * k
    return ((x + side, -d0, tz + 0.1), (x, 0, tz), (x + side, -d1, tz + 0.1), (x, 0, tz))
FZ = 1.55
XM, XA, XP = 4.8, -4.5, 0.0
def make_shots(k):
    return {
    "cu_m": cu(XM, FZ, 5.0, 4.6, 0, k), "cu_m2": cu(XM, FZ, 4.6, 5.0, 0.2, k),
    "cu_p": cu(XP, FZ, 5.0, 4.6, 0, k), "cu_p2": cu(XP, FZ, 4.6, 5.0, -0.2, k),
    "cu_a": cu(XA, FZ, 5.0, 4.6, 0, k), "cu_a2": cu(XA, FZ, 4.6, 5.0, 0.2, k),
    "bed": ((0.9, -7.0, 3.0), (0.9, 0, 2.0), (0.9, -6.4, 2.9), (0.9, 0, 2.0)),
    "two": ((-1.4, -9.0, 3.2), (-1.4, 0, 2.0), (-1.4, -8.2, 3.1), (-1.4, 0, 2.0)),
}
WIDEPOSE = ("shock", "cheer", "scared", "think", "point", "no")
WIDE = ("bed", "two")
WHO = {"m": (mummy, "pm", XM), "a": (papa, "pa", XA), "p": (pappu, "pp", XP)}
NAMES = {"mummy": "m", "papa": "a", "pappu": "p", "": ""}
for i, s in each_scene():
    _pz = [s.get(q) for q in ('pm','pm2','pp','pp2','pa','pa2')]
    shot(s["shot"], make_shots(1.3 if any(q in WIDEPOSE for q in _pz) else 1.12))
    cam.data.lens = 24 if s["shot"] in WIDE else 40; cam.data.keyframe_insert("lens", frame=S.f0); cam.data.keyframe_insert("lens", frame=S.f1)
    show_ = s.get("show", [])
    for k, (d, pk, x) in WHO.items():
        if k not in show_: hide(d); continue
        z = 0.0
        if k == "p": z = 0.0
        px_ = -3.2 if (k == "a" and s["shot"] == "two") else x
        put_person(d, (px_, 0.0 if k != "p" else 0.4), "-y", s.get(pk, "stand"))
        if s.get(pk + "2"): pose_at(d, S.at(0.5), s[pk + "2"]); pose_at(d, S.f1, s[pk + "2"])
        if NAMES[s.get("say_by", "")] == k:
            nvoice = int(tim["voice_lens"][i] * FPS)
            for n, f in enumerate(range(S.f0, S.f0 + max(2, min(nvoice, S.n)), 3)):
                for mk, o in d["mouth"].items(): show(o, f, mk == ("o" if n % 2 == 0 else "flat"))
            endm = POSES[s.get(pk + "2", s.get(pk, "stand"))][3]
            for mk, o in d["mouth"].items(): show(o, min(S.f1, S.f0 + nvoice), mk == endm)
    # phone buzzes (wobbles) in the alarm scene
    place(phone, S.f0, (2.5, 0.0, 1.2), 0.0)
    if s["shot"] == "bed":
        for n, f in enumerate(range(S.f0, S.f1, 2)): place(phone, f, (2.5 + (0.05 if n % 2 else -0.05), 0.0, 1.2), R(6 if n % 2 else -6))
    place(phone, S.f1, (2.5, 0.0, 1.2), 0.0)
    for k_, o_ in enumerate(rings):
        for f in range(S.f0, S.f1 + 1, 3):
            vis = s["shot"] == "bed" and ((f - S.f0) // 3 + k_) % 2 == 0
            show(o_, f, vis); o_.scale = ((1.0 + 0.5 * ((f - S.f0) // 3 % 2),) * 3); key(o_, f, "scale")
        show(o_, S.f1, False if s["shot"] != "bed" else True)
finish(linear=("papa", "pappu", "mummy", "phone"))
