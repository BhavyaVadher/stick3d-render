"""Set for 'Chintu fairy GST' (Hindi comedy): kids' bedroom; Chintu centre (standing), Papa/Pappu left, Mummy right.
Scene fields: shot (cu_c cu_c2 cu_p cu_a cu_m cu_m2 two_a two_m), show (list of c/a/p/m), say_by, pc/pa/pp/pm poses, *2 mid-scene poses."""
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
# bed behind the speakers
bed = empty("bed", (0, 0, 0), room)
cube((3.4, 0.25, 3.0), (0, 0.9, 1.5), col((0.45, 0.28, 0.15), 0.7), bed)
cube((3.2, 2.6, 0.7), (0, -0.4, 0.45), col((0.9, 0.9, 0.85), 0.8), bed)
cube((3.3, 1.6, 0.55), (0, -0.9, 1.0), col((0.3, 0.5, 0.85), 0.9), bed)
for px in (-0.8, 0.8): sph(0.5, (px, 0.45, 1.25), col((0.97, 0.97, 0.95), 0.9), bed, scale=(1.1, 0.5, 0.6))
cube((0.5, 0.35, 0.02), (0.5, -0.1, 1.31), col((1.0, 0.95, 0.6), 0.6), bed)       # the note on the bed
cyl(0.12, 0.03, (-0.3, -0.2, 1.3), col((0.8, 0.8, 0.85), 0.3, metal=0.6), bed)      # the 10 rupee coin
# toy box + blocks on the right, bookshelf-ish stack on the left (wall decoration, never in front of faces)
for k, (tx_, tc) in enumerate(((6.8, (0.9, 0.3, 0.3)), (7.6, (0.3, 0.7, 0.4)), (7.2, (0.95, 0.8, 0.2)))):
    cube((0.7, 0.7, 0.7), (tx_, 2.8, 0.4 + (0.7 if k == 2 else 0)), col(tc, 0.7), room)
cube((2.4, 0.5, 2.6), (-8.2, 3.5, 1.3), col((0.55, 0.38, 0.22), 0.7), room)
for k, bc in enumerate(((0.9, 0.3, 0.3), (0.3, 0.6, 0.9), (0.95, 0.8, 0.2), (0.4, 0.75, 0.4))):
    cube((2.0, 0.4, 0.4), (-8.2, 3.2, 0.5 + k * 0.6), col(bc, 0.7), room)
mummy = person("mummy", col((0.85, 0.2, 0.35), 0.8), col((0.85, 0.2, 0.35), 0.8), hair=(0.08, 0.05, 0.04), bun=True, dress=True)
papa = person("papa", col((0.95, 0.93, 0.85), 0.8), col((0.3, 0.25, 0.2), 0.8), hair=(0.1, 0.08, 0.06), moustache=True)
pappu = person("pappu", col((0.2, 0.45, 0.85), 0.8), col((0.15, 0.15, 0.2), 0.8), hair=(0.1, 0.07, 0.05))
chintu = person("chintu", col((0.95, 0.75, 0.1), 0.8), col((0.2, 0.3, 0.55), 0.8), hair=(0.1, 0.07, 0.05))

def cu(x, tz, d0, d1, side=0.0, k=1.0):
    d0, d1 = d0 * k, d1 * k
    return ((x + side, -d0, tz + 0.1), (x, 0, tz), (x + side, -d1, tz + 0.1), (x, 0, tz))
FZ = 1.55; FZC = 1.02          # face-height targets (Chintu is 0.75 scale)
XM, XA, XP, XC = 4.8, -4.5, -4.5, 0.0
YP = -3.0
def make_shots(k):
    kc = k * 0.84
    return {
    "cu_m": cu(XM, FZ, 5.0, 4.6, 0, k), "cu_m2": cu(XM, FZ, 4.6, 5.0, 0.2, k),
    "cu_p": cu(XP, FZ, 5.0, 4.6, 0, k), "cu_a": cu(XA, FZ, 5.0, 4.6, 0, k),
    "cu_c": cu(XC, FZC, 5.0, 4.6, 0, kc), "cu_c2": cu(XC, FZC, 4.6, 5.0, 0.2, kc),
    "two_a": ((-1.6, -7.0 + YP, 2.6), (-1.6, YP, 1.9), (-1.6, -6.5 + YP, 2.5), (-1.6, YP, 1.9)),
    "two_m": ((1.4, -7.0 + YP, 2.6), (1.4, YP, 1.9), (1.4, -6.5 + YP, 2.5), (1.4, YP, 1.9)),
}
def shifty(sh):   # cu() puts the camera at y=-d; move everything to the people's row (y=YP)
    return {n: tuple((p[0], p[1] + (YP if n.startswith("cu") else 0), p[2]) for p in v) for n, v in sh.items()}
WIDEPOSE = ("shock", "cheer", "scared", "think", "point", "no")
WIDE = ("two_a", "two_m")
WHO = {"m": (mummy, "pm", XM, 1.0), "a": (papa, "pa", XA, 1.0), "p": (pappu, "pp", XP, 1.0), "c": (chintu, "pc", XC, 0.75)}
NAMES = {"mummy": "m", "papa": "a", "pappu": "p", "chintu": "c", "": ""}
for i, s in each_scene():
    _pz = [s.get(q) for q in ('pm','pm2','pp','pp2','pa','pa2','pc','pc2')]
    shot(s["shot"], shifty(make_shots(1.15 if any(q in WIDEPOSE for q in _pz) else 0.88)))
    cam.data.lens = 24 if s["shot"] in WIDE else 40; cam.data.keyframe_insert("lens", frame=S.f0); cam.data.keyframe_insert("lens", frame=S.f1)
    show_ = s.get("show", [])
    for k, (d, pk, x, sc_) in WHO.items():
        if k not in show_: hide(d); continue
        px_ = x
        if s["shot"] == "two_a": px_ = {"a": -3.4, "c": 0.0}.get(k, x)
        if s["shot"] == "two_m": px_ = {"m": 3.0, "c": -0.2}.get(k, x)
        put_person(d, (px_, YP), "-y", s.get(pk, "stand"), scale=sc_)
        if s.get(pk + "2"): pose_at(d, S.at(0.5), s[pk + "2"]); pose_at(d, S.f1, s[pk + "2"])
        if NAMES[s.get("say_by", "")] == k:
            nvoice = int(tim["voice_lens"][i] * FPS)
            for n, f in enumerate(range(S.f0, S.f0 + max(2, min(nvoice, S.n)), 3)):
                for mk, o in d["mouth"].items(): show(o, f, mk == ("o" if n % 2 == 0 else "flat"))
            endm = POSES[s.get(pk + "2", s.get(pk, "stand"))][3]
            for mk, o in d["mouth"].items(): show(o, min(S.f1, S.f0 + nvoice), mk == endm)
finish(linear=("papa", "pappu", "mummy", "chintu"))
