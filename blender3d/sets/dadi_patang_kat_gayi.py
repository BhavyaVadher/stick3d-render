"""Set for 'Dadi ne patang kaat di' (Hindi comedy): a rooftop on Makar Sankranti; Papa, Pappu, Dadi, kites in the sky.
Scene fields: shot (cu_a cu_a2 cu_p cu_p2 cu_d cu_d2 two_ap two_ad), show (list of a/p/d), say_by (papa/pappu/dadi),
pa/pp/pd = pose, pa2/pp2/pd2 = pose at mid-scene."""
import os, sys; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from kit3d import *

world(sky=(0.55, 0.75, 0.95), strength=0.5, sun=1.8, sun_rot=(55, 0, -25), sun_col=(1, 0.93, 0.8))
for _l in bpy.data.lights:
    if _l.type == 'SUN':
        _l.angle = 0.35
        if hasattr(_l, 'use_contact_shadow'): _l.use_contact_shadow = False
ground((0.45, 0.45, 0.47), bump=0.05, z=-14)           # far-below street
roof = empty("roof", (0, 0, 0))
cube((44, 20, 1.0), (0, -1.5, -0.5), col((0.66, 0.6, 0.52), 0.8), roof)               # roof slab (top at z=0)
cube((44, 0.5, 1.5), (0, 4.5, 0.75), col((0.88, 0.58, 0.42), 0.8), roof)              # parapet wall (terracotta)
cube((44, 0.7, 0.2), (0, 4.5, 1.55), col((0.7, 0.45, 0.33), 0.8), roof)               # parapet cap
cyl(1.1, 1.8, (8.5, 2.6, 0.9), col((0.15, 0.15, 0.18), 0.5), roof, v=24)              # water tank
cyl(1.15, 0.12, (8.5, 2.6, 1.84), col((0.1, 0.1, 0.12), 0.5), roof, v=24)
for i, (bx, by, bw, bh, bc) in enumerate((
        (-16, 16, 7, 14, (0.85, 0.5, 0.6)), (-7, 20, 8, 17, (0.4, 0.7, 0.7)), (3, 15, 7, 12, (0.9, 0.75, 0.4)),
        (12, 19, 8, 16, (0.62, 0.55, 0.8)), (21, 15, 6, 13, (0.5, 0.72, 0.5)), (-24, 20, 8, 15, (0.9, 0.62, 0.4)))):
    cube((bw, 5, bh + 14), (bx, by, bh / 2 - 7), col(bc, 0.85), roof)
    for wx in (-bw / 4, bw / 4):
        for wz in (bh * 0.45, bh * 0.75):
            cube((1.0, 0.1, 1.3), (bx + wx, by - 2.55, wz - 7 + 7), col((0.25, 0.3, 0.4), 0.3), roof)
# spool of manjha next to Dadi's feet

def kite(name, body, pos, tailc):
    r = empty(name, pos); cube((1.3, 0.03, 1.3), (0, 0, 0), col(body, 0.6), r, rot=(0, R(45), 0))
    cube((0.05, 0.05, 1.85), (0, -0.03, 0), col((0.3, 0.2, 0.1), 0.7), r); cube((1.85, 0.05, 0.05), (0, -0.03, 0), col((0.3, 0.2, 0.1), 0.7), r)
    for k in range(5): cube((0.2, 0.03, 0.2), (0.1 * (-1) ** k, 0, -1.2 - k * 0.35), col(tailc, 0.6), r, rot=(0, R(45), 0))
    return r

def line(p0, p1, rgb=(0.95, 0.95, 0.9)):
    p0, p1 = Vector(p0), Vector(p1); d = p1 - p0
    o = cyl(0.012, d.length, tuple((p0 + p1) / 2), col(rgb, 0.4), v=6); o.rotation_euler = d.to_track_quat('Z', 'Y').to_euler(); return o

# close-ups: narrower arm spread so head+shoulders fit the 9:16 frame (arms up/forward instead of wide out)
def _nv(v, left):
    y = v[1]
    if left: y = 172 if y >= 100 else min(y, 6)
    else: y = -172 if y <= -100 else max(y, -6)
    return (v[0], y, v[2])
for _n in list(POSES):
    _l, _r, _nk, _m, _lf, _t = POSES[_n]; POSES["n_" + _n] = (_nv(_l, True), _nv(_r, False), _nk, _m, _lf, _t)
XA, XP, XD = -3.6, 0.0, 3.6
kites = [kite("kite_a", (0.85, 0.15, 0.15), (-2.6, 6.0, 7.4), (0.95, 0.8, 0.2)), kite("kite_p", (0.15, 0.65, 0.3), (-1.7, 6.0, 7.9), (0.95, 0.5, 0.1))]
strings = [line((-3.2, -0.2, 2.2), (-2.6, 6.0, 6.8)), line((-0.4, -0.2, 2.2), (-1.7, 6.0, 7.3))]

papa = person("papa", col((0.95, 0.93, 0.85), 0.8), col((0.3, 0.25, 0.2), 0.8), hair=(0.1, 0.08, 0.06), moustache=True)
pappu = person("pappu", col((0.2, 0.45, 0.85), 0.8), col((0.15, 0.15, 0.2), 0.8), hair=(0.1, 0.07, 0.05))
dadi = person("dadi", col((0.96, 0.96, 0.94), 0.8), col((0.96, 0.96, 0.94), 0.8), hair=(0.85, 0.85, 0.85), bun=True, dress=True)

def cu(x, tz, d0, d1, side=0.0, k=1.0):
    d0, d1 = d0 * k, d1 * k
    return ((x + side, -d0, tz + 0.1), (x, 0, tz), (x + side, -d1, tz + 0.1), (x, 0, tz))
FZ = 1.85
TWO = {"two_ap": ("a", "p", -1.8), "two_ad": ("a", "d", 1.8)}
def make_shots(k):
    s = {"cu_a": cu(XA, FZ, 3.9, 3.5, 0, k), "cu_a2": cu(XA, FZ, 3.5, 3.9, 0.2, k),
         "cu_p": cu(XP, FZ, 3.9, 3.5, 0, k), "cu_p2": cu(XP, FZ, 3.5, 3.9, 0.2, k),
         "cu_d": cu(XD, FZ, 3.9, 3.5, 0, k), "cu_d2": cu(XD, FZ, 3.5, 3.9, -0.2, k)}
    for nm, (_a, _b, cx) in TWO.items(): s[nm] = ((cx, -8.4, 3.0), (cx, 0, 2.0), (cx, -7.7, 2.9), (cx, 0, 2.0))
    return s
WIDEPOSE = ("shock", "cheer", "scared", "think", "point", "no", "sad")
WIDE = tuple(TWO)
WHO = {"a": (papa, "pa", XA), "p": (pappu, "pp", XP), "d": (dadi, "pd", XD)}
NAMES = {"papa": "a", "pappu": "p", "dadi": "d", "": ""}
for i, s in each_scene():
    _pz = [s.get(q) for q in ('pa', 'pa2', 'pp', 'pp2', 'pd', 'pd2')]
    shot(s["shot"], make_shots(1.0))
    cam.data.lens = 24 if s["shot"] in WIDE else 40; cam.data.keyframe_insert("lens", frame=S.f0); cam.data.keyframe_insert("lens", frame=S.f1)
    show_ = s.get("show", [])
    _wide = s["shot"] in WIDE
    s = {k_: ((v_ if _wide or not isinstance(v_, str) or k_ not in ("pa", "pa2", "pp", "pp2", "pd", "pd2") else "n_" + v_)) for k_, v_ in s.items()}
    kv = s["shot"] == "two_ap"
    for o in kites + strings: showg(o, S.f0, kv); showg(o, S.f1, kv)
    for k, (d, pk, x) in WHO.items():
        if k not in show_: hide(d); continue
        if s["shot"] in WIDE and len(show_) == 2:
            _a, _b, _c = TWO[s["shot"]]; x = _c - 1.4 if k == _a else _c + 1.4
        put_person(d, (x, 0.0), "-y", s.get(pk, "stand"))
        if s.get(pk + "2"): pose_at(d, S.at(0.38), s.get(pk, "stand")); pose_at(d, S.at(0.5), s[pk + "2"]); pose_at(d, S.f1, s[pk + "2"])
        if NAMES[s.get("say_by", "")] == k:
            _happy = POSES[s.get(pk + "2", s.get(pk, "stand"))][3] == "smile"
            nvoice = int(tim["voice_lens"][i] * FPS)
            for n, f in enumerate(range(S.f0, S.f0 + max(2, min(nvoice, S.n)), 3)):
                for mk, o in d["mouth"].items(): show(o, f, mk == ("o" if n % 2 == 0 else ("smile" if _happy else "flat")))
            endm = POSES[s.get(pk + "2", s.get(pk, "stand"))][3]
            for mk, o in d["mouth"].items(): show(o, min(S.f1, S.f0 + nvoice), mk == endm)
finish(linear=("papa", "pappu", "dadi"))
