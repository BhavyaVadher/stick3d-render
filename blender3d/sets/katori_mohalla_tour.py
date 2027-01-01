"""Set for 'Mummy ka halwa poore mohalle ka chakkar' (Hindi comedy): one living room, Pappu (left), Mummy (middle, holds the katori), Papa (right).
Scene fields: shot (cu_p cu_p2 cu_m cu_m2 cu_a three), show (list of p/m/a), say_by, pp/pm/pa poses, pp2/pm2/pa2 mid-scene poses, toppings (bool)."""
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
cube((0.08, 0.12, 2.3), (-3.0, 5.62, 5.2), col((0.9, 0.9, 0.9)), room); cube((2.3, 0.12, 0.08), (-3.0, 5.62, 5.2), col((0.9, 0.9, 0.9)), room)
cyl(0.55, 0.1, (3.2, 5.6, 5.3), col((0.95, 0.95, 0.9), 0.5), room, rot=(R(90), 0, 0)); cube((0.06, 0.05, 0.4), (3.2, 5.5, 5.4), col((0.1, 0.1, 0.1)), room); cube((0.3, 0.05, 0.05), (3.32, 5.5, 5.3), col((0.1, 0.1, 0.1)), room)
cube((1.4, 0.08, 1.0), (0.2, 5.7, 5.3), col((0.55, 0.35, 0.2), 0.7), room); cube((1.2, 0.1, 0.8), (0.2, 5.66, 5.3), col((0.95, 0.85, 0.45), 0.6), room)
cyl(0.45, 0.6, (6.0, 4.8, 0.3), col((0.75, 0.4, 0.3), 0.7), room); sph(0.7, (6.0, 4.8, 1.2), col((0.3, 0.55, 0.3), 0.9), room, scale=(1, 1, 1.2))
cube((1.6, 1.0, 1.1), (-6.0, 4.6, 0.55), col((0.5, 0.33, 0.2), 0.7), room)

pappu = person("pappu", col((0.2, 0.45, 0.85), 0.8), col((0.15, 0.15, 0.2), 0.8), hair=(0.1, 0.07, 0.05))
mummy = person("mummy", col((0.85, 0.2, 0.35), 0.8), col((0.85, 0.2, 0.35), 0.8), hair=(0.08, 0.05, 0.04), bun=True, dress=True)
papa = person("papa", col((0.95, 0.93, 0.85), 0.8), col((0.3, 0.25, 0.2), 0.8), hair=(0.1, 0.08, 0.06), moustache=True)
for _p in (pappu, mummy, papa):
    _p["sh"]["L"].location.x, _p["sh"]["R"].location.x = -0.36, 0.36
# the katori in Mummy's right hand: steel bowl, halwa with a burnt edge (+ kaju/kishmish after the mohalla tour)
kat = empty("katori", (0, -0.03, -0.78), mummy["sh"]["R"]); kat.rotation_euler = (R(180 + 65), 0, 0)
cyl(0.24, 0.2, (0, 0, 0), col((0.78, 0.78, 0.82), 0.25, metal=0.6), kat, v=24)
cyl(0.215, 0.05, (0, 0, 0.09), col((0.93, 0.62, 0.15), 0.6), kat, v=24)
sph(0.06, (0.15, 0.04, 0.122), col((0.22, 0.1, 0.04), 0.9), kat, scale=(1.3, 0.8, 0.3), seg=12)         # burnt patch
tops = []
for _k, (dx, dy) in enumerate(((-0.13, -0.02), (-0.03, 0.12), (-0.02, -0.12), (0.07, -0.09))):
    tops.append(sph(0.024, (dx, dy, 0.125), col((0.3, 0.05, 0.2) if _k % 2 else (0.95, 0.9, 0.7), 0.6), kat, seg=8))
POSES.update({
    "kat":      ((0, 10, 0), (-115, 55, 0), (0, 0, 0), "smile", 0, 0),
    "katangry": ((-30, 30, 0), (-115, 55, 0), (4, 0, 0), "flat", -0.05, -20),
    "katshock": ((-20, 30, 0), (-115, 55, 0), (-6, 0, 0), "o", 0.08, 0),
    "katthink": ((0, 10, 0), (-115, 55, 0), (6, 0, 8), "flat", 0.02, 6),
    "katpoint": ((-95, 10, 0), (-115, 55, 0), (0, 0, 0), "o", 0.04, 0),
    "katcheer": ((0, 25, 0), (-115, 55, 0), (-6, 0, 0), "smile", 0.07, 0),
    "katbrag":  ((0, 25, 0), (-115, 55, 0), (-5, 0, 0), "smile", 0.07, 0),
    "brag": ((0, 25, 0), (0, -25, 0), (-5, 0, 0), "smile", 0.03, 0),
    "gasp": ((-15, 22, 0), (-15, -22, 0), (-6, 0, 0), "o", 0.08, 0),
    "yay": ((0, 60, 0), (0, -60, 0), (-8, 0, 0), "o", 0.05, 0),
})
XP, XM, XA = -2.6, 0.0, 2.6
def cu(x, tz, d0, d1, side=0.0, y=0.0):
    return ((x + side, y - d0, tz + 0.1), (x, y, tz), (x + side, y - d1, tz + 0.1), (x, y, tz))
FZ = 1.9
SHOTS = {
    "cu_p": cu(XP, FZ, 5.0, 4.6), "cu_p2": cu(XP, FZ, 4.6, 5.0, 0.0),
    "cu_m": cu(XM + 0.12, FZ, 5.0, 4.6), "cu_m2": cu(XM + 0.12, FZ, 4.6, 5.0, 0.0),
    "cu_a": cu(XA, FZ, 5.0, 4.6), "three": ((0, -6.0, 2.8), (0, 0, 2.0), (0, -5.6, 2.7), (0, 0, 2.0)),
}
WIDE = ("three",)
WHO = {"p": (pappu, XP, "pp"), "m": (mummy, XM, "pm"), "a": (papa, XA, "pa")}
NAMES = {"pappu": "p", "mummy": "m", "papa": "a"}
for i, s in each_scene():
    shot(s["shot"], SHOTS)
    cam.data.lens = 19 if s["shot"] in WIDE else 40; cam.data.keyframe_insert("lens", frame=S.f0); cam.data.keyframe_insert("lens", frame=S.f1)
    show_ = s.get("show", [])
    showg(kat, S.f0, "m" in show_); showg(kat, S.f1, "m" in show_)
    for _t in tops: show(_t, S.f0, i >= 7); show(_t, S.f1, i >= 7)
    for k, (d, x, pk) in WHO.items():
        if k not in show_: hide(d); continue
        if s["shot"] in WIDE: put_person(d, (x * 0.7, 0.0), "+x-y" if k == "p" else ("-x-y" if k == "a" else "-y"), s.get(pk, "stand"))
        else: put_person(d, (x, 0.0), "-y", s.get(pk, "stand"))
        if s.get(pk + "2"): pose_at(d, S.at(0.5), s[pk + "2"]); pose_at(d, S.f1, s[pk + "2"])
        if NAMES[s.get("say_by", "")] == k:
            endm0 = POSES[s.get(pk + '2', s.get(pk, 'stand'))][3]; endm0 = endm0 if endm0 == 'smile' else 'flat'
            nvoice = int(tim["voice_lens"][i] * FPS)
            for n, f in enumerate(range(S.f0, S.f0 + max(2, min(nvoice, S.n)), 3)):
                for mk, o in d["mouth"].items(): show(o, f, mk == ("o" if n % 2 == 0 else endm0))
            endm = POSES[s.get(pk + "2", s.get(pk, "stand"))][3]
            for mk, o in d["mouth"].items(): show(o, min(S.f1, S.f0 + nvoice), mk == endm)
finish(linear=("pappu", "mummy", "papa"))
