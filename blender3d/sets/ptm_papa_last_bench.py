"""Set for 'PTM: Papa ki pol khul gayi' (Hindi comedy): a school staff room / PTM. Teacher left behind a desk, Papa, Mummy, Pappu in a row.
Scene fields: shot (cu_t cu_t2 cu_a cu_a2 cu_m cu_p cu_p2 two_ta two_am two_mp), show (list of t/a/m/p), say_by, pt/pa/pm/pp poses, pt2.. mid-scene poses."""
import os, sys; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from kit3d import *

world(sky=(0.8, 0.8, 0.85), strength=0.45, sun=1.6, sun_rot=(50, 0, -20))
for _l in bpy.data.lights:
    if _l.type == 'SUN':
        _l.angle = 0.35
        if hasattr(_l, 'use_contact_shadow'): _l.use_contact_shadow = False
ground((0.5, 0.4, 0.3), bump=0.05)
room = empty("room", (0, 0, 0))
cube((60, 24, 0.1), (0, -4, 0.05), col((0.5, 0.48, 0.42), 0.5), room)                     # floor
cube((40, 0.3, 20), (0, 4.0, 10), col((0.75, 0.62, 0.38), 0.9), room)                     # warm mid-tone wall
cube((40, 0.3, 0.35), (0, 3.8, 0.18), col((0.45, 0.35, 0.25), 0.8), room)                 # skirting
# green blackboard behind Papa/Mummy with chalk text
cube((8.5, 0.12, 4.0), (0, 3.75, 4.6), col((0.4, 0.28, 0.18), 0.7), room)
cube((8.0, 0.12, 3.6), (0, 3.7, 4.6), col((0.12, 0.3, 0.22), 0.9), room)
text("PTM", (0, 3.6, 4.7), 1.3, col((0.95, 0.95, 0.9), 0.7), room)
text("Padhai Karo!", (0, 3.6, 3.6), 0.6, col((0.95, 0.9, 0.5), 0.7), room)
# wall clock + window behind the teacher, poster behind Pappu
clk = empty("clock", (-8.6, 3.7, 6.2), room)
cyl(0.8, 0.12, (0, 0, 0), col((0.95, 0.95, 0.92), 0.4), clk, rot=(R(90), 0, 0), v=32)
h1 = empty("h1", (0, -0.1, 0), clk); h1.rotation_euler = (0, R(60), 0); cube((0.08, 0.05, 0.4), (0, 0, 0.2), col((0.1, 0.1, 0.1), 0.5), h1)
h2 = empty("h2", (0, -0.12, 0), clk); cube((0.06, 0.05, 0.6), (0, 0, 0.3), col((0.1, 0.1, 0.1), 0.5), h2)
cube((2.2, 0.1, 2.8), (-9.0, 3.8, 4.2), col((0.7, 0.85, 0.98), 0.2, emit=0.4), room)
cube((2.2, 0.1, 2.8), (9.2, 3.8, 4.4), col((0.9, 0.55, 0.3), 0.8), room); cube((1.7, 0.12, 2.3), (9.2, 3.75, 4.4), col((0.95, 0.85, 0.55), 0.8), room)
# teacher's desk (in front of the teacher) with a register and a pen stand
desk = empty("desk", (-5.4, 1.9, 0), room)
cube((3.4, 1.4, 0.2), (0, 0, 1.55), col((0.5, 0.33, 0.2), 0.6), desk)
for dx in (-1.5, 1.5): cube((0.2, 1.2, 1.5), (dx, 0, 0.75), col((0.45, 0.3, 0.18), 0.7), desk)
cube((0.9, 0.7, 0.12), (-0.7, 0, 1.7), col((0.7, 0.2, 0.2), 0.7), desk)
cyl(0.18, 0.4, (0.9, 0.1, 1.85), col((0.2, 0.4, 0.7), 0.6), desk)

teacher = person("teacher", col((0.15, 0.5, 0.45), 0.8), col((0.15, 0.5, 0.45), 0.8), hair=(0.12, 0.09, 0.08), bun=True, dress=True)
for dx in (-0.19, 0.19): torus(0.14, 0.02, (dx, -0.52, 0.5), col((0.05, 0.05, 0.08), 0.3), teacher["neck"], rot=(R(90), 0, 0))
cube((0.1, 0.03, 0.03), (0, -0.53, 0.5), col((0.05, 0.05, 0.08), 0.3), teacher["neck"])
mummy = person("mummy", col((0.85, 0.2, 0.35), 0.8), col((0.85, 0.2, 0.35), 0.8), hair=(0.08, 0.05, 0.04), bun=True, dress=True)
papa = person("papa", col((0.95, 0.93, 0.85), 0.8), col((0.3, 0.25, 0.2), 0.8), hair=(0.1, 0.08, 0.06), moustache=True)
pappu = person("pappu", col((0.2, 0.45, 0.85), 0.8), col((0.15, 0.15, 0.2), 0.8), hair=(0.1, 0.07, 0.05))

XT, XA, XM, XP = -5.4, -1.8, 1.8, 5.4
def cu(x, tz, d0, d1, side=0.0, k=1.0):
    d0, d1 = d0 * k, d1 * k
    return ((x + side, -d0, tz + 0.1), (x, 0, tz), (x + side, -d1, tz + 0.1), (x, 0, tz))
FZ = 1.75
def make_shots(k):
    return {
    "cu_t": cu(XT, FZ, 3.9, 3.5, 0, k), "cu_t2": cu(XT, FZ, 3.5, 3.9, 0.2, k),
    "cu_a": cu(XA, FZ, 3.9, 3.5, 0, k), "cu_a2": cu(XA, FZ, 3.5, 3.9, -0.2, k),
    "cu_m": cu(XM, FZ, 3.9, 3.5, 0, k),
    "cu_p": cu(XP, FZ, 3.9, 3.5, 0, k), "cu_p2": cu(XP, FZ, 3.5, 3.9, 0.2, k),
    "two_ta": ((XT + 1.8, -8.4, 3.0), (XT + 1.8, 0, 2.0), (XT + 1.8, -7.7, 2.9), (XT + 1.8, 0, 2.0)),
    "two_am": ((0.0, -8.4, 3.0), (0.0, 0, 2.0), (0.0, -7.7, 2.9), (0.0, 0, 2.0)),
    "two_mp": ((XM + 1.8, -8.4, 3.0), (XM + 1.8, 0, 2.0), (XM + 1.8, -7.7, 2.9), (XM + 1.8, 0, 2.0)),
}
WIDEPOSE = ("shock", "cheer", "scared", "think", "point", "no", "sad")
WIDE = ("two_ta", "two_am", "two_mp")
WHO = {"t": (teacher, "pt", XT), "a": (papa, "pa", XA), "m": (mummy, "pm", XM), "p": (pappu, "pp", XP)}
NAMES = {"teacher": "t", "mummy": "m", "papa": "a", "pappu": "p", "": ""}
for i, s in each_scene():
    _pz = [s.get(q) for q in ('pt', 'pt2', 'pm', 'pm2', 'pp', 'pp2', 'pa', 'pa2')]
    shot(s["shot"], make_shots(1.5 if any(q in ('brave','point','shock','scared') for q in _pz) else (1.3 if any(q in WIDEPOSE for q in _pz) else 1.0)))
    cam.data.lens = 24 if s["shot"] in WIDE else 40; cam.data.keyframe_insert("lens", frame=S.f0); cam.data.keyframe_insert("lens", frame=S.f1)
    show_ = s.get("show", [])
    for k, (d, pk, x) in WHO.items():
        if k not in show_: hide(d); continue
        if s["shot"] in WIDE and len(show_) == 2:      # two-shots: pair stands closer so both fit
            _pair = [q for q in ("t", "a", "m", "p") if q in show_]; _c = (WHO[_pair[0]][2] + WHO[_pair[1]][2]) / 2
            x = _c - 1.4 if k == _pair[0] else _c + 1.4
        put_person(d, (x, 0.0), "-y", s.get(pk, "stand"))
        if s.get(pk + "2"): pose_at(d, S.at(0.5), s[pk + "2"]); pose_at(d, S.f1, s[pk + "2"])
        if NAMES[s.get("say_by", "")] == k:
            nvoice = int(tim["voice_lens"][i] * FPS)
            for n, f in enumerate(range(S.f0, S.f0 + max(2, min(nvoice, S.n)), 3)):
                for mk, o in d["mouth"].items(): show(o, f, mk == ("o" if n % 2 == 0 else "flat"))
            endm = POSES[s.get(pk + "2", s.get(pk, "stand"))][3]
            for mk, o in d["mouth"].items(): show(o, min(S.f1, S.f0 + nvoice), mk == endm)
finish(linear=("teacher", "papa", "pappu", "mummy"))
