"""Set for 'Mummy ne mute nahi kiya' (Hindi comedy): Mummy's living room (laptop on a table) + Sharma aunty's lavender room.
Scene fields: shot (cu_m cu_m2 cu_p cu_p2 cu_a cu_a2 two), show (list of m/p/a), pm/pp/pa = pose, pm2/pp2/pa2 = pose at mid-scene."""
import os, sys; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from kit3d import *

world(sky=(0.8, 0.88, 0.95), strength=0.5, sun=1.9, sun_rot=(50, 0, -20))
ground((0.8, 0.72, 0.6), bump=0.05)
room = empty("room", (0, 0, 0))
cube((60, 24, 0.1), (6, -4, 0.05), col((0.88, 0.78, 0.66), 0.5), room)                  # tile floor
cube((22, 0.3, 20), (0, 6, 10), col((0.99, 0.82, 0.5), 0.9), room)                      # Mummy's back wall (warm mustard)
cube((22, 0.3, 0.35), (0, 5.8, 0.18), col((0.7, 0.45, 0.3), 0.8), room)
# Mummy's room: sofa, window, wall clock, framed photo, laptop table
sofa = empty("sofa", (-5.6, 4.6, 0), room)
cube((3.4, 1.3, 0.9), (0, 0, 0.5), col((0.25, 0.5, 0.6), 0.8), sofa); cube((3.4, 0.35, 1.6), (0, 0.5, 1.2), col((0.22, 0.45, 0.55), 0.8), sofa)
for sx in (-1.8, 1.8): cube((0.35, 1.3, 1.2), (sx, 0, 0.7), col((0.2, 0.4, 0.5), 0.8), sofa)
cube((2.0, 0.1, 2.0), (-1.0, 5.78, 4.4), col((0.6, 0.8, 0.95), 0.2, emit=0.4), room)
for wx in (-1.0,): cube((0.08, 0.12, 2.1), (wx, 5.72, 4.4), col((0.9, 0.9, 0.9)), room); cube((2.1, 0.12, 0.08), (wx, 5.69, 4.4), col((0.9, 0.9, 0.9)), room)
cyl(0.55, 0.1, (3.6, 5.6, 5.0), col((0.95, 0.95, 0.9), 0.5), room, rot=(R(90), 0, 0)); cube((0.06, 0.05, 0.4), (3.6, 5.5, 5.1), col((0.1, 0.1, 0.1)), room); cube((0.3, 0.05, 0.05), (3.72, 5.5, 5.0), col((0.1, 0.1, 0.1)), room)
cube((1.2, 0.08, 0.9), (6.0, 5.78, 4.4), col((0.55, 0.35, 0.2), 0.7), room); cube((1.0, 0.1, 0.7), (6.0, 5.74, 4.4), col((0.9, 0.7, 0.4), 0.6), room)
table = empty("table", (1.3, -0.3, 0), room)
cube((2.4, 1.1, 0.12), (0, 0, 0.85), col((0.55, 0.36, 0.22), 0.6), table)
for tx in (-1.05, 1.05):
    for ty in (-0.45, 0.45): cube((0.1, 0.1, 0.85), (tx, ty, 0.425), col((0.4, 0.26, 0.16), 0.7), table)
cube((1.1, 0.75, 0.05), (0, 0, 0.94), col((0.6, 0.6, 0.64), 0.4, metal=0.4), table)
lp = cube((1.1, 0.05, 0.65), (0, 0.38, 1.28), col((0.15, 0.15, 0.18), 0.4), table); lp.rotation_euler = (R(-12), 0, 0)
# Aunty's room (x = 14): lavender wall, plant, clock, frame
cube((9, 0.3, 20), (14, 5.6, 10), col((0.72, 0.62, 0.85), 0.9), room)
cube((9, 0.3, 0.35), (14, 5.4, 0.18), col((0.45, 0.35, 0.6), 0.8), room)
cyl(0.45, 0.6, (11.8, 5.0, 0.3), col((0.75, 0.4, 0.3), 0.7), room); sph(0.7, (11.8, 5.0, 1.2), col((0.3, 0.55, 0.3), 0.9), room, scale=(1, 1, 1.2))
cyl(0.55, 0.1, (16.2, 5.4, 5.0), col((0.95, 0.95, 0.9), 0.5), room, rot=(R(90), 0, 0)); cube((0.06, 0.05, 0.4), (16.2, 5.3, 5.1), col((0.1, 0.1, 0.1)), room); cube((0.3, 0.05, 0.05), (16.32, 5.3, 5.0), col((0.1, 0.1, 0.1)), room)
cube((1.4, 0.08, 1.0), (12.0, 5.38, 4.4), col((0.55, 0.35, 0.2), 0.7), room); cube((1.2, 0.1, 0.8), (12.0, 5.34, 4.4), col((0.95, 0.75, 0.5), 0.6), room)

mummy = person("mummy", col((0.85, 0.2, 0.35), 0.8), col((0.85, 0.2, 0.35), 0.8), hair=(0.08, 0.05, 0.04), bun=True, dress=True)
pappu = person("pappu", col((0.2, 0.45, 0.85), 0.8), col((0.15, 0.15, 0.2), 0.8), hair=(0.1, 0.07, 0.05))
aunty = person("aunty", col((0.2, 0.55, 0.45), 0.8), col((0.2, 0.55, 0.45), 0.8), hair=(0.25, 0.22, 0.22), bun=True, dress=True)

PM, PP, PA = (1.3, 1.0), (-2.4, 0.8), (14.0, 2.3)
# video-call screen border around Aunty's shots (dark frame): she is on a call, not in the room
BZ = col((0.05, 0.05, 0.07), 0.5); BY = 4.0
_bz = [cube((1.6, 0.2, 8.6), (PA[0] - 2.4, BY, 0.0), BZ, room), cube((1.6, 0.2, 8.6), (PA[0] + 2.4, BY, 0.0), BZ, room),
       cube((6.4, 0.2, 2.0), (PA[0], BY, 5.3), BZ, room), sph(0.2, (PA[0] + 1.3, BY - 0.15, 4.05), col((0.9, 0.15, 0.15), 0.4, emit=0.5), room)]
for _o in _bz: _o.visible_shadow = False

def cu(x, y, d0, d1, z=1.9, tz=1.5):
    return ((x, y - d0, z), (x, y, tz), (x, y - d1, z), (x, y, tz))
SHOTS = {
    "cu_m": cu(PM[0], PM[1], 6.0, 5.6), "cu_m2": cu(PM[0] - 0.1, PM[1], 5.6, 6.0),
    "cu_p": cu(PP[0], PP[1], 6.0, 5.6), "cu_p2": cu(PP[0], PP[1], 5.6, 6.0),
    "cu_a": cu(PA[0], PA[1], 6.0, 5.6), "cu_a2": cu(PA[0] - 0.1, PA[1], 5.6, 6.0),
    "two": ((-0.3, -10.6, 2.8), (-0.3, 0.8, 1.9), (-0.3, -10.0, 2.7), (-0.3, 0.8, 1.9)),
}
WHO = {"m": (mummy, PM, "pm"), "p": (pappu, PP, "pp"), "a": (aunty, PA, "pa")}
for i, s in each_scene():
    shot(s["shot"], SHOTS)
    cam.data.lens = 40; cam.data.keyframe_insert("lens", frame=S.f0); cam.data.keyframe_insert("lens", frame=S.f1)
    show_ = s.get("show", [])
    for k, (d, xy, pk) in WHO.items():
        if k not in show_: hide(d); continue
        if s["shot"] == "two" and k == "p": xy = (-1.2, 0.8)
        put_person(d, xy, "-y", s.get(pk, "stand"))
        if s.get(pk + "2"): pose_at(d, S.at(0.5), s[pk + "2"]); pose_at(d, S.f1, s[pk + "2"])
finish()
