"""Set for 'Mummy pro gamer' (Hindi comedy): one living room, sofa, TV. Pappu (left), Mummy (right), Papa.
Scene fields: shot (cu_p cu_p2 cu_m cu_m2 cu_a two two_ma), show (list of p/m/a), pp/pm/pa = pose, pp2/pm2/pa2 = pose at mid-scene."""
import os, sys; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from kit3d import *

world(sky=(0.8, 0.88, 0.95), strength=0.45, sun=1.8, sun_rot=(50, 0, -20))
ground((0.8, 0.72, 0.6), bump=0.05)
room = empty("room", (0, 0, 0))
cube((60, 24, 0.1), (0, -4, 0.05), col((0.72, 0.58, 0.45), 0.5), room)                  # floor
cube((40, 0.3, 20), (0, 6, 10), col((0.93, 0.72, 0.42), 0.9), room)                     # back wall (warm mustard, mid-tone)
cube((40, 0.3, 0.35), (0, 5.8, 0.18), col((0.55, 0.38, 0.25), 0.8), room)
# TV centred on the wall: screens are switched per scene (field "tv": play | over | rank)
tvroot = empty("tvroot", (0, 0, 0), room)
cube((3.0, 0.2, 1.8), (0, 5.6, 3.8), col((0.08, 0.08, 0.1), 0.4), tvroot)
scr_play = empty("scr_play", (0, 0, 0), tvroot); scr_over = empty("scr_over", (0, 0, 0), tvroot); scr_rank = empty("scr_rank", (0, 0, 0), tvroot)
cube((2.7, 0.05, 1.5), (0, 5.48, 3.8), col((0.3, 0.75, 0.95), 0.3, emit=0.9), scr_play)
cube((0.45, 0.04, 0.45), (-0.7, 5.44, 3.5), col((0.2, 0.45, 0.85), 0.4, emit=0.8), scr_play)
cube((0.45, 0.04, 0.45), (0.5, 5.44, 3.5), col((0.85, 0.2, 0.35), 0.4, emit=0.8), scr_play)
cube((0.9, 0.04, 0.12), (-0.1, 5.44, 4.3), col((0.95, 0.85, 0.3), 0.4, emit=0.8), scr_play)
cube((2.7, 0.05, 1.5), (0, 5.48, 3.8), col((0.75, 0.15, 0.15), 0.3, emit=0.9), scr_over)
text("GAME OVER", (0, 5.42, 3.55), 0.42, col((1, 1, 1), 0.3, emit=1.0), scr_over)
cube((2.7, 0.05, 1.5), (0, 5.48, 3.8), col((0.2, 0.6, 0.3), 0.3, emit=0.9), scr_rank)
text("RANK 1", (0, 5.42, 3.55), 0.5, col((1, 0.95, 0.4), 0.3, emit=1.0), scr_rank)
for k, c in enumerate(((0.95, 0.35, 0.3), (0.95, 0.85, 0.3), (0.4, 0.85, 0.4))): pass
cube((1.4, 0.08, 1.0), (-4.2, 5.78, 4.8), col((0.55, 0.35, 0.2), 0.7), room); cube((1.2, 0.1, 0.8), (-4.2, 5.74, 4.8), col((0.85, 0.5, 0.5), 0.6), room)
SCREENS = {"play": scr_play, "over": scr_over, "rank": scr_rank}
cyl(0.55, 0.1, (3.4, 5.6, 4.9), col((0.95, 0.95, 0.9), 0.5), room, rot=(R(90), 0, 0)); cube((0.06, 0.05, 0.4), (3.4, 5.5, 5.0), col((0.1, 0.1, 0.1)), room); cube((0.3, 0.05, 0.05), (3.52, 5.5, 4.9), col((0.1, 0.1, 0.1)), room)
# sofa behind the people (low back so heads stay clear), console on a table, plant
cube((7.0, 1.6, 0.9), (0, 3.6, 0.5), col((0.35, 0.45, 0.65), 0.8), room)
cube((7.0, 0.5, 1.6), (0, 4.3, 1.1), col((0.3, 0.4, 0.6), 0.8), room)
for sx in (-3.7, 3.7): cube((0.5, 1.6, 1.4), (sx, 3.7, 0.8), col((0.28, 0.38, 0.58), 0.8), room)
cube((2.0, 0.9, 0.12), (-3.6, 5.0, 1.0), col((0.5, 0.33, 0.2), 0.6), room)
for tx in (-4.4, -2.8): cube((0.1, 0.1, 1.0), (tx, 5.0, 0.5), col((0.4, 0.26, 0.16), 0.7), room)
cube((0.7, 0.5, 0.15), (-3.6, 5.0, 1.15), col((0.1, 0.1, 0.12), 0.4), room)
cyl(0.45, 0.6, (5.2, 4.9, 0.3), col((0.75, 0.4, 0.3), 0.7), room); sph(0.7, (5.2, 4.9, 1.2), col((0.3, 0.55, 0.3), 0.9), room, scale=(1, 1, 1.2))

mummy = person("mummy", col((0.85, 0.2, 0.35), 0.8), col((0.85, 0.2, 0.35), 0.8), hair=(0.08, 0.05, 0.04), bun=True, dress=True)
pappu = person("pappu", col((0.2, 0.45, 0.85), 0.8), col((0.15, 0.15, 0.2), 0.8), hair=(0.1, 0.07, 0.05))
papa = person("papa", col((0.95, 0.93, 0.85), 0.8), col((0.3, 0.25, 0.2), 0.8), hair=(0.1, 0.08, 0.06), moustache=True)
cube((0.36, 0.06, 0.06), (0, -0.535, 0.345), col((0.12, 0.08, 0.05), 0.7), papa["neck"])
def controller(owner, rgb):
    c = empty("ctrl_" + owner["name"], (0, -0.62, 1.22), owner["root"]); c.rotation_euler = (R(55), 0, 0)
    cube((0.62, 0.22, 0.16), (0, 0, 0), col((0.12, 0.12, 0.15), 0.4), c)
    for gx in (-0.26, 0.26): cube((0.14, 0.2, 0.3), (gx, 0, -0.18), col((0.12, 0.12, 0.15), 0.4), c)
    for sx in (-0.17, 0.17): cyl(0.06, 0.1, (sx, 0, 0.12), col(rgb, 0.4), c, v=10)
    for k, bc in enumerate(((0.9, 0.2, 0.2), (0.2, 0.8, 0.3), (0.95, 0.85, 0.2))): sph(0.035, (-0.02 + k * 0.1, 0, 0.1), col(bc, 0.4, emit=0.5), c, seg=8)
    return c
ctrl_p = controller(pappu, (0.3, 0.5, 0.95)); ctrl_m = controller(mummy, (0.95, 0.4, 0.6))
_h = ((-60, 15, 0), (-60, -15, 0))
POSES["hold_sad"] = _h + ((18, 0, 0), "flat", 0.0, 12); POSES["hold_shock"] = _h + ((-6, 0, 0), "o", 0.08, 0)
POSES["hold_scared"] = _h + ((8, 0, 0), "o", 0.06, 14); POSES["hold_cheer"] = _h + ((-8, 0, 0), "o", 0.05, 0)
POSES["hold_smug"] = _h + ((-4, 0, 0), "smile", 0.04, -6); POSES["hold_think"] = _h + ((6, 0, 8), "flat", 0.02, 6)
PM, PP, PA = (1.4, 1.0), (-1.4, 1.0), (0.0, 1.0)

def cu(x, y, d0, d1, dx=0.0, z=1.9, tz=1.35):
    return ((x + dx, y - d0, z), (x, y, tz), (x + dx * 0.3, y - d1, z), (x, y, tz))
SHOTS = {
    "cu_p": cu(PP[0], PP[1], 6.6, 6.0), "cu_p2": cu(PP[0], PP[1], 6.0, 6.6, 0.3),
    "cu_m": cu(PM[0], PM[1], 6.6, 6.0), "cu_m2": cu(PM[0], PM[1], 6.0, 6.6, -0.3),
    "cu_a": cu(PA[0], PA[1], 6.6, 6.0),
    "two": ((0, -9.4, 2.7), (0, 1.0, 1.9), (0, -8.8, 2.65), (0, 1.0, 1.9)),
    "two_ma": ((0.0, -8.8, 2.7), (0, 1.0, 1.9), (0.0, -9.4, 2.65), (0, 1.0, 1.9)),
}
POS = {"p": (pappu, PP, "pp"), "m": (mummy, PM, "pm"), "a": (papa, PA, "pa")}
CTRL = {"p": (ctrl_p, "cp"), "m": (ctrl_m, "cm")}
for i, s in each_scene():
    shot(s["shot"], SHOTS)
    _tx = {"cu_p": PP[0], "cu_p2": PP[0], "cu_m": PM[0], "cu_m2": PM[0], "cu_a": PA[0]}.get(s["shot"], 0.0); place(tvroot, S.f0, (_tx, 0, 0)); place(tvroot, S.f1, (_tx, 0, 0))
    cam.data.lens = 40; cam.data.keyframe_insert("lens", frame=S.f0); cam.data.keyframe_insert("lens", frame=S.f1)
    show_ = s.get("show", [])
    for k, (d, xy, pk) in POS.items():
        if k not in show_: hide(d); continue
        if s["shot"] == "two_ma": xy = {"a": (-1.4, 1.0), "m": (1.4, 1.0)}[k]
        put_person(d, xy, "-y", s.get(pk, "stand"))
        if s.get(pk + "2"): pose_at(d, S.at(0.5), s[pk + "2"]); pose_at(d, S.f1, s[pk + "2"])
    for k, (c, ck) in CTRL.items():
        v = s.get(ck, "00") if k in show_ else "00"
        showg(c, S.f0, v[0] == "1"); showg(c, S.at(0.5), v[-1] == "1"); showg(c, S.f1, v[-1] == "1")
    for nm, o in SCREENS.items():
        for f in (S.f0, S.f1): showg(o, f, nm == s.get("tv", "play"))
finish(constant=("tvroot",))
