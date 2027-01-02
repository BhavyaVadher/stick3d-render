"""Set for 'Mummy ka WiFi password' (Hindi comedy): one living room, Pappu (left), Mummy (middle), Papa (right), Chintu (right, small).
Scene fields: shot (cu_p cu_p2 cu_m cu_m2 cu_a cu_a2 cu_c cu_c2 two three), show (list of p/m/a/c), say_by, pp/pm/pa/pc poses, pp2.. mid-scene poses."""
import os, sys; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from kit3d import *

world(sky=(0.8, 0.88, 0.95), strength=0.45, sun=1.8, sun_rot=(50, 0, -20))
for _l in bpy.data.lights:
    if _l.type == 'SUN':
        _l.angle = 0.35
        if hasattr(_l, 'use_contact_shadow'): _l.use_contact_shadow = False
ground((0.8, 0.72, 0.6), bump=0.05)
room = empty("room", (0, 0, 0))
cube((60, 24, 0.1), (0, -4, 0.05), col((0.78, 0.6, 0.45), 0.5), room)                   # floor
cube((40, 0.3, 20), (0, 6, 10), col((0.86, 0.62, 0.5), 0.9), room)                      # back wall (terracotta peach, mid-tone)
cube((40, 0.3, 0.35), (0, 5.8, 0.18), col((0.55, 0.36, 0.28), 0.8), room)               # skirting
cube((40, 0.2, 0.3), (0, 5.78, 3.6), col((0.7, 0.45, 0.36), 0.8), room)                # wall border stripe (above CU heads)
# window, wall clock, framed picture (all high on the wall, above the close-ups), plant + side table at the edges
cube((2.2, 0.1, 2.2), (-3.0, 5.7, 5.2), col((0.6, 0.8, 0.95), 0.2, emit=0.4), room)
cube((0.08, 0.12, 2.3), (-3.0, 5.60, 5.2), col((0.9, 0.9, 0.9)), room); cube((2.3, 0.12, 0.08), (-3.0, 5.62, 5.2), col((0.9, 0.9, 0.9)), room)
cyl(0.55, 0.1, (3.2, 5.6, 5.3), col((0.95, 0.95, 0.9), 0.5), room, rot=(R(90), 0, 0)); cube((0.06, 0.05, 0.4), (3.2, 5.5, 5.4), col((0.1, 0.1, 0.1)), room); cube((0.3, 0.05, 0.05), (3.32, 5.5, 5.3), col((0.1, 0.1, 0.1)), room)
cube((1.4, 0.08, 1.0), (0.2, 5.7, 5.3), col((0.55, 0.35, 0.2), 0.7), room); cube((1.2, 0.1, 0.8), (0.2, 5.66, 5.3), col((0.95, 0.85, 0.45), 0.6), room)
cyl(0.45, 0.6, (6.0, 4.8, 0.3), col((0.75, 0.4, 0.3), 0.7), room); sph(0.7, (6.0, 4.8, 1.2), col((0.3, 0.55, 0.3), 0.9), room, scale=(1, 1, 1.2))
cube((1.6, 1.0, 1.1), (-6.0, 4.6, 0.55), col((0.5, 0.33, 0.2), 0.7), room)


# router on the shelf at the back (plug cable hangs loose)
cube((1.4, 0.8, 0.9), (5.6, 4.4, 0.45), col((0.5, 0.33, 0.2), 0.7), room)
cube((0.9, 0.5, 0.15), (5.6, 4.4, 1.0), col((0.15, 0.15, 0.18), 0.5), room)
for _dx in (-0.3, 0.3): cyl(0.03, 0.7, (5.6 + _dx, 4.4, 1.5), col((0.15, 0.15, 0.18), 0.5), room)
sph(0.05, (5.4, 4.12, 1.0), col((0.2, 0.9, 0.3), 0.3, emit=2.0), room, seg=8)
pappu = person("pappu", col((0.2, 0.45, 0.85), 0.8), col((0.15, 0.15, 0.2), 0.8), hair=(0.1, 0.07, 0.05))
mummy = person("mummy", col((0.85, 0.2, 0.35), 0.8), col((0.85, 0.2, 0.35), 0.8), hair=(0.08, 0.05, 0.04), bun=True, dress=True)
papa = person("papa", col((0.95, 0.93, 0.85), 0.8), col((0.3, 0.25, 0.2), 0.8), hair=(0.1, 0.08, 0.06), moustache=True)
chintu = person("chintu", col((0.95, 0.75, 0.1), 0.8), col((0.2, 0.3, 0.55), 0.8), hair=(0.1, 0.07, 0.05))
for _p in (pappu, mummy, papa, chintu):
    _p["sh"]["L"].location.x, _p["sh"]["R"].location.x = -0.36, 0.36
# plug in Mummy's right hand (scene "plug" pose)
plug = empty("plug", (0.42, -0.76, 1.6), mummy["root"])
cube((0.34, 0.26, 0.24), (0, 0, 0), col((0.62, 0.64, 0.68), 0.5), plug)
for _dx in (-0.08, 0.08): cube((0.05, 0.05, 0.22), (_dx, 0, 0.22), col((0.55, 0.55, 0.58), 0.3, metal=0.7), plug)
_pts = [(0, 0, -0.12), (0.04, -0.08, -0.5), (0.14, -0.2, -0.85), (0.32, -0.36, -1.15), (0.6, -0.5, -1.4), (0.95, -0.55, -1.55)]
_cm = col((0.08, 0.08, 0.08), 0.6)
for _a, _b in zip(_pts, _pts[1:]):
    _va, _vb = Vector(_a), Vector(_b); _d = _vb - _va
    _c = cyl(0.04, _d.length + 0.03, tuple((_va + _vb) / 2), _cm, plug, v=10)
    _c.rotation_euler = _d.to_track_quat("Z", "Y").to_euler()
POSES.update({
    "plug":  ((-30, 30, 0), (-95, -10, 0), (4, 0, 0), "smile", 0.03, 0),
    "brag": ((0, 25, 0), (0, -25, 0), (-5, 0, 0), "smile", 0.03, 0),
    "gasp": ((-15, 22, 0), (-15, -22, 0), (-6, 0, 0), "o", 0.08, 0),
    "yay": ((0, 60, 0), (0, -60, 0), (-8, 0, 0), "o", 0.05, 0),
})
XP, XM, XA, XC = -2.6, 0.0, 2.6, 2.6
def cu(x, tz, d0, d1, side=0.0, y=0.0):
    return ((x + side, y - d0, tz + 0.1), (x, y, tz), (x + side, y - d1, tz + 0.1), (x, y, tz))
FZ = 1.9; CZ = 1.55
SHOTS = {
    "cu_p": cu(XP, FZ, 5.2, 4.8), "cu_p2": cu(XP, FZ, 5.6, 5.2),
    "cu_m": cu(XM + 0.12, FZ, 5.0, 4.6), "cu_m2": cu(XM + 0.12, FZ, 4.6, 5.0),
    "cu_a": cu(XA, FZ, 5.0, 4.6), "cu_a2": cu(XA - 0.1, FZ, 4.6, 5.0),
    "cu_c": cu(XC, CZ, 5.0, 4.6), "cu_c2": cu(XC, CZ, 4.6, 5.0),
    "two": ((0, -4.6, 2.5), (0, 0, 1.9), (0, -4.3, 2.45), (0, 0, 1.9)),
    "three": ((0, -7.4, 3.0), (0, 0, 2.0), (0, -7.0, 2.9), (0, 0, 2.0)),
}
WIDE = ("two", "three")
WHO = {"p": (pappu, XP, "pp", 1.0), "m": (mummy, XM, "pm", 1.0), "a": (papa, XA, "pa", 1.0), "c": (chintu, XC, "pc", 0.75)}
NAMES = {"pappu": "p", "mummy": "m", "papa": "a", "chintu": "c"}
for i, s in each_scene():
    shot(s["shot"], SHOTS)
    cam.data.lens = 19 if s["shot"] in WIDE else 40; cam.data.keyframe_insert("lens", frame=S.f0); cam.data.keyframe_insert("lens", frame=S.f1)
    show_ = s.get("show", [])
    hold_plug = s["say"].startswith("Plug") or s["say"].startswith("Aapke")
    showg(plug, S.f0, hold_plug); showg(plug, S.f1, hold_plug)
    for k, (d, x, pk, sc_) in WHO.items():
        if k not in show_: hide(d); continue
        if s["shot"] in WIDE:
            xs = {"two": {"p": -1.25, "m": 1.25}, "three": {"p": -2.6, "m": 0.0, "a": 2.6, "c": 2.6}}[s["shot"]]
            put_person(d, (xs[k], 0.0), "+x-y" if k == "p" and s["shot"] == "two" else "-y", s.get(pk, "stand"), scale=sc_)
        else: put_person(d, (x, 0.0), "-y", s.get(pk, "stand"), scale=sc_)
        if s.get(pk + "2"): pose_at(d, S.at(0.5), s[pk + "2"]); pose_at(d, S.f1, s[pk + "2"])
        if NAMES[s.get("say_by", "")] == k:
            endm0 = POSES[s.get(pk + '2', s.get(pk, 'stand'))][3]; endm0 = endm0 if endm0 == 'smile' else 'flat'
            nvoice = int(tim["voice_lens"][i] * FPS)
            for n, f in enumerate(range(S.f0, S.f0 + max(2, min(nvoice, S.n)), 3)):
                for mk, o in d["mouth"].items(): show(o, f, mk == ("o" if n % 2 == 0 else endm0))
            endm = POSES[s.get(pk + "2", s.get(pk, "stand"))][3]
            for mk, o in d["mouth"].items(): show(o, min(S.f1, S.f0 + nvoice), mk == endm)
finish(linear=("pappu", "mummy", "papa", "chintu"))
