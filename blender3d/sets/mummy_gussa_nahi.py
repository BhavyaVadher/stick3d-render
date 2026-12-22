"""Set for 'Mummy kabhi gussa nahi hoti' (Hindi comedy): living/study room, Mummy, Pappu and Papa.
Scene fields: shot (cu_m cu_m2 cu_p cu_p2 two), show (list of m/p/d), pm/pp/pd = pose, pm2/pp2 = pose at mid-scene."""
import os, sys; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from kit3d import *

world(sky=(0.8, 0.88, 0.95), strength=0.45, sun=1.8, sun_rot=(50, 0, -20))
ground((0.8, 0.72, 0.6), bump=0.05)
room = empty("room", (0, 0, 0))
cube((60, 24, 0.1), (0, -4, 0.05), col((0.85, 0.74, 0.62), 0.5), room)                  # floor
cube((40, 0.3, 20), (0, 6, 10), col((0.55, 0.78, 0.62), 0.9), room)                     # back wall (mint green, mid-tone)
cube((40, 0.3, 0.35), (0, 5.8, 0.18), col((0.4, 0.55, 0.45), 0.8), room)
# window with frame, wall clock, framed picture, study table with notebook, plant
cube((2.2, 0.1, 2.2), (-3.4, 5.78, 4.4), col((0.6, 0.8, 0.95), 0.2, emit=0.4), room)
for wx in (-3.4,): cube((0.08, 0.12, 2.3), (wx, 5.72, 4.4), col((0.9, 0.9, 0.9)), room); cube((2.3, 0.12, 0.08), (wx, 5.69, 4.4), col((0.9, 0.9, 0.9)), room)
cyl(0.55, 0.1, (4.2, 5.6, 5.0), col((0.95, 0.95, 0.9), 0.5), room, rot=(R(90), 0, 0)); cube((0.06, 0.05, 0.4), (4.2, 5.5, 5.1), col((0.1, 0.1, 0.1)), room); cube((0.3, 0.05, 0.05), (4.32, 5.5, 5.0), col((0.1, 0.1, 0.1)), room)
cube((1.4, 0.08, 1.0), (0.2, 5.78, 4.6), col((0.55, 0.35, 0.2), 0.7), room); cube((1.2, 0.1, 0.8), (0.2, 5.74, 4.6), col((0.95, 0.75, 0.45), 0.6), room)
desk = empty("desk", (-6.2, 4.2, 0), room)
cube((2.6, 1.2, 0.12), (0, 0, 1.5), col((0.55, 0.36, 0.22), 0.6), desk)
for tx in (-1.1, 1.1):
    for ty in (-0.5, 0.5): cube((0.1, 0.1, 1.5), (tx, ty, 0.75), col((0.4, 0.26, 0.16), 0.7), desk)
cube((0.8, 0.6, 0.05), (-0.3, 0, 1.58), col((0.95, 0.9, 0.5), 0.6), desk); cube((0.1, 0.5, 0.04), (0.5, 0, 1.57), col((0.2, 0.3, 0.7), 0.5), desk)
cyl(0.45, 0.6, (5.8, 4.8, 0.3), col((0.75, 0.4, 0.3), 0.7), room); sph(0.7, (5.8, 4.8, 1.2), col((0.3, 0.55, 0.3), 0.9), room, scale=(1, 1, 1.2))

mummy = person("mummy", col((0.85, 0.2, 0.35), 0.8), col((0.85, 0.2, 0.35), 0.8), hair=(0.08, 0.05, 0.04), bun=True, dress=True)
pappu = person("pappu", col((0.2, 0.45, 0.85), 0.8), col((0.15, 0.15, 0.2), 0.8), hair=(0.1, 0.07, 0.05))
papa = person("papa", col((0.95, 0.93, 0.85), 0.8), col((0.3, 0.25, 0.2), 0.8), hair=(0.1, 0.08, 0.06), moustache=True)
PM, PP, PD = (1.7, 1.0), (-1.7, 1.0), (-1.7, 1.0)

def cu(x, y, d0, d1, z=2.3, tz=2.15):
    return ((x, y - d0, z), (x, y, tz), (x, y - d1, z), (x, y, tz))
SHOTS = {
    "cu_m": cu(PM[0], PM[1], 5.9, 5.5), "cu_m2": cu(PM[0] - 0.1, PM[1], 5.5, 5.9),
    "cu_p": cu(PP[0], PP[1], 5.9, 5.5), "cu_p2": cu(PP[0], PP[1], 5.5, 5.9),
    "cu_d": cu(PD[0], PD[1], 5.9, 5.5), "cu_d2": cu(PD[0], PD[1], 5.5, 5.9),
    "two": ((0, -12.2, 2.8), (0, 0.8, 1.9), (0, -11.6, 2.7), (0, 0.8, 1.9)),
}
WHO = {"m": (mummy, PM, "pm"), "p": (pappu, PP, "pp"), "d": (papa, PD, "pd")}
for i, s in each_scene():
    shot(s["shot"], SHOTS)
    cam.data.lens = 40; cam.data.keyframe_insert("lens", frame=S.f0); cam.data.keyframe_insert("lens", frame=S.f1)
    show_ = s.get("show", [])
    for k, (d, xy, pk) in WHO.items():
        if k not in show_: hide(d); continue
        put_person(d, xy, "-y", s.get(pk, "stand"))
        if s.get(pk + "2"): pose_at(d, S.at(0.5), s[pk + "2"]); pose_at(d, S.f1, s[pk + "2"])
finish()
