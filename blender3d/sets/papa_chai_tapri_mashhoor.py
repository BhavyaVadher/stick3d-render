"""Set for 'Papa ki chai tapri pe pol khul gayi' (Hindi comedy): a roadside chai tapri. Pappu (left), Papa (middle), chai didi behind her counter (right).
Scene fields: shot (cu_a cu_a2 cu_p cu_p2 cu_d cu_d2 two_pa two_ad), show (list of p/a/d), say_by, pp/pa/pd poses, pp2/pa2/pd2 mid-scene poses."""
import os, sys; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from kit3d import *

world(sky=(0.8, 0.8, 0.85), strength=0.45, sun=1.6, sun_rot=(50, 0, -20))
for _l in bpy.data.lights:
    if _l.type == 'SUN':
        _l.angle = 0.35
        if hasattr(_l, 'use_contact_shadow'): _l.use_contact_shadow = False
ground((0.5, 0.45, 0.38), bump=0.05)
st = empty("stall", (0, 0, 0))
cube((60, 24, 0.1), (0, -4, 0.05), col((0.55, 0.5, 0.42), 0.8), st)                      # dusty road floor
cube((40, 0.3, 20), (0, 4.0, 10), col((0.35, 0.62, 0.62), 0.9), st)                      # teal mid-tone wall
cube((40, 0.3, 0.35), (0, 3.8, 0.18), col((0.4, 0.32, 0.25), 0.8), st)
# shed roof strip + hanging bulb + chai poster
cube((40, 1.5, 0.3), (0, 3.2, 8.6), col((0.55, 0.3, 0.2), 0.8), st)
cyl(0.03, 1.2, (-5.0, 3.2, 7.9), col((0.1, 0.1, 0.1), 0.5), st); sph(0.28, (-5.0, 3.2, 7.2), col((1, 0.9, 0.6), 0.3, emit=1.0), st)
cube((3.0, 0.1, 2.0), (2.0, 3.8, 5.6), col((0.9, 0.75, 0.3), 0.8), st)
text("CHAI", (2.0, 3.7, 5.8), 0.9, col((0.55, 0.15, 0.1), 0.7), st)
text("10 Rs", (2.0, 3.7, 5.0), 0.55, col((0.55, 0.15, 0.1), 0.7), st)
cube((2.6, 0.1, 3.4), (-8.5, 3.8, 5.0), col((0.9, 0.55, 0.3), 0.8), st); cube((2.1, 0.12, 2.9), (-8.5, 3.75, 5.0), col((0.95, 0.85, 0.55), 0.8), st)
# bench + stools (side props, behind the speakers' sight lines)
cube((3.0, 0.9, 0.2), (-9.5, 2.0, 1.4), col((0.5, 0.33, 0.2), 0.6), st)
for dx in (-1.2, 1.2): cube((0.2, 0.7, 1.3), (-9.5 + dx, 2.0, 0.65), col((0.45, 0.3, 0.18), 0.7), st)
# counter in front of the chai didi
cnt = empty("counter", (1.8, -1.3, 0), st)
cube((4.2, 1.2, 1.0), (0, 0, 0.5), col((0.75, 0.5, 0.25), 0.6), cnt)
cube((4.4, 1.4, 0.15), (0, 0, 1.05), col((0.5, 0.33, 0.2), 0.6), cnt)
cube((1.0, 0.8, 0.5), (1.2, 0.0, 1.4), col((0.2, 0.2, 0.22), 0.5), cnt)              # stove
cyl(0.35, 0.6, (1.2, 0.0, 1.85), col((0.7, 0.72, 0.75), 0.3, metal=0.6), cnt)          # kettle
for dx in (-1.0, -0.4): cyl(0.16, 0.3, (dx, 0.1, 1.28), col((0.95, 0.95, 0.9), 0.3), cnt)  # glasses

didi = person("didi", col((0.9, 0.55, 0.15), 0.8), col((0.9, 0.55, 0.15), 0.8), hair=(0.08, 0.05, 0.04), bun=True, dress=True)
papa = person("papa", col((0.95, 0.93, 0.85), 0.8), col((0.3, 0.25, 0.2), 0.8), hair=(0.1, 0.08, 0.06), moustache=True)
pappu = person("pappu", col((0.2, 0.45, 0.85), 0.8), col((0.15, 0.15, 0.2), 0.8), hair=(0.1, 0.07, 0.05))

XP, XA, XD = -5.4, -1.8, 1.8
def cu(x, tz, d0, d1, side=0.0, k=1.0, y=0.0):
    d0, d1 = d0 * k, d1 * k
    return ((x + side, y - d0, tz + 0.1), (x, y, tz), (x + side, y - d1, tz + 0.1), (x, y, tz))
FZ = 2.1
def make_shots(k):
    return {
    "cu_p": cu(XP, FZ, 3.1, 2.8, 0, k), "cu_p2": cu(XP, FZ, 2.8, 3.1, 0.2, k),
    "cu_a": cu(XA, FZ, 3.1, 2.8, 0, k), "cu_a2": cu(XA, FZ, 2.8, 3.1, -0.2, k),
    "cu_d": cu(XD, FZ, 3.1, 2.8, 0, k), "cu_d2": cu(XD, FZ, 2.8, 3.1, 0.2, k),
    "two_pa": ((XP + 1.8, -8.4, 3.0), (XP + 1.8, 0, 2.0), (XP + 1.8, -7.7, 2.9), (XP + 1.8, 0, 2.0)),
    "two_ad": ((0.0, -8.4, 3.0), (0.0, 0, 2.0), (0.0, -7.7, 2.9), (0.0, 0, 2.0)),
}
WIDEPOSE = ("wave", "shock", "cheer", "scared", "think", "point", "no", "sad")
SPREAD = ("wave", "cheer", "brave", "no", "scared", "shock", "point", "angry")
WIDE = ("two_pa", "two_ad")
WHO = {"p": (pappu, "pp", XP), "a": (papa, "pa", XA), "d": (didi, "pd", XD)}
NAMES = {"pappu": "p", "papa": "a", "didi": "d", "": ""}
for i, s in each_scene():
    _pz = [s.get(q) for q in ('pp', 'pp2', 'pa', 'pa2', 'pd', 'pd2')]
    shot(s["shot"], make_shots(1.75 if any(q in SPREAD for q in _pz) else 1.0))
    cam.data.lens = 24 if s["shot"] in WIDE else 40; cam.data.keyframe_insert("lens", frame=S.f0); cam.data.keyframe_insert("lens", frame=S.f1)
    show_ = s.get("show", [])
    for k, (d, pk, x) in WHO.items():
        if k not in show_: hide(d); continue
        y = -0.1 if k == "d" else 0.0
        if s["shot"] in WIDE and len(show_) == 2:
            _pair = [q for q in ("p", "a", "d") if q in show_]; _c = (WHO[_pair[0]][2] + WHO[_pair[1]][2]) / 2
            x = _c - 1.4 if k == _pair[0] else _c + 1.4
        put_person(d, (x, y), "-y", s.get(pk, "stand"))
        if s.get(pk + "2"): pose_at(d, S.at(0.5), s[pk + "2"]); pose_at(d, S.f1, s[pk + "2"])
        if NAMES[s.get("say_by", "")] == k:
            nvoice = int(tim["voice_lens"][i] * FPS)
            for n, f in enumerate(range(S.f0, S.f0 + max(2, min(nvoice, S.n)), 3)):
                for mk, o in d["mouth"].items(): show(o, f, mk == ("o" if n % 2 == 0 else "flat"))
            endm = POSES[s.get(pk + "2", s.get(pk, "stand"))][3]
            for mk, o in d["mouth"].items(): show(o, min(S.f1, S.f0 + nvoice), mk == endm)
finish(linear=("didi", "papa", "pappu"))
