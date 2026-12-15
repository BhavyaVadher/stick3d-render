"""Set for 'Dadi ne selfie camera khol diya' (Hindi comedy): Pappu's room (x=0) and Dadi's room (x=60), a video call.
Scene fields: shot (cu_p cu_p2 cu_d cu_d2 tight_d cu_a wide_p wide_d fan), show (list of p=Pappu, d=Dadi, a=Papa), pp/pd/pa = pose, pp2/pd2/pa2 = pose at mid-scene."""
import os, sys; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from kit3d import *

world(sky=(0.8, 0.88, 0.95), strength=0.5, sun=1.9, sun_rot=(50, 0, -20))
ground((0.8, 0.72, 0.6), bump=0.05)

def room(name, ox, wall, floor, trim):
    r = empty(name, (0, 0, 0))   # children use world x (ox already in their coordinates)
    cube((26, 20, 0.1), (ox, -4, 0.05), col(floor, 0.5), r)                       # floor
    cube((26, 0.3, 20), (ox, 6, 10), col(wall, 0.9), r)                           # back wall
    cube((26, 0.3, 0.35), (ox, 5.8, 0.18), col(trim, 0.8), r)                     # skirting
    cube((2.0, 0.1, 2.0), (ox - 2.4, 5.78, 4.0), col((0.6, 0.8, 0.95), 0.2, emit=0.4), r)   # window
    cube((0.08, 0.12, 2.1), (ox - 2.4, 5.72, 4.0), col((0.9, 0.9, 0.9)), r); cube((2.1, 0.12, 0.08), (ox - 2.4, 5.72, 4.0), col((0.9, 0.9, 0.9)), r)
    cyl(0.55, 0.1, (ox + 2.5, 5.6, 5.0), col((0.95, 0.95, 0.9), 0.5), r, rot=(R(90), 0, 0))   # wall clock
    cube((0.06, 0.05, 0.4), (ox + 2.5, 5.5, 5.1), col((0.1, 0.1, 0.1)), r); cube((0.3, 0.05, 0.05), (ox + 2.62, 5.5, 5.0), col((0.1, 0.1, 0.1)), r)
    return r

# ---- Pappu's room (x = 0): bed, study desk with lamp
rb = room("roomB", 0, (0.93, 0.8, 0.5), (0.85, 0.75, 0.62), (0.7, 0.45, 0.3))
cube((1.6, 0.9, 0.12), (2.3, 4.9, 1.6), col((0.55, 0.36, 0.22), 0.6), rb)
for tx in (-0.7, 0.7): cube((0.12, 0.8, 1.6), (2.3 + tx, 4.9, 0.8), col((0.45, 0.3, 0.18), 0.7), rb)
cube((0.6, 0.4, 0.3), (1.9, 4.9, 1.8), col((0.8, 0.3, 0.3), 0.7), rb); cyl(0.05, 0.9, (2.7, 5.1, 2.1), col((0.2, 0.2, 0.2)), rb); sph(0.25, (2.7, 5.0, 2.65), col((1, 0.85, 0.4), 0.5, emit=0.5), rb)
# ---- Dadi's room (x = 60): almirah, plant, calendar, ceiling fan
OX = 60
ra = room("roomA", OX, (0.9, 0.58, 0.55), (0.6, 0.45, 0.35), (0.4, 0.28, 0.22))
# (almirah removed: it was cut by the frame edge)
cyl(0.45, 0.7, (OX + 2.0, 5.0, 0.4), col((0.7, 0.35, 0.25), 0.8), ra); sph(0.8, (OX + 2.0, 5.0, 1.4), col((0.2, 0.5, 0.25), 0.9), ra, scale=(1, 1, 0.9))
# (wall calendar removed: it sat half behind Dadi's head)
ceil = cube((30, 20, 0.2), (OX, 0, 8.1), col((0.9, 0.9, 0.86), 0.9), ra)
for _a in ("visible_shadow",):
    try: setattr(ceil, _a, False)
    except Exception: pass
fan = empty("fan", HIDE)
cyl(0.05, 2.2, (0, 0, 1.1), col((0.3, 0.3, 0.3)), fan); cyl(0.35, 0.25, (0, 0, 0.0), col((0.25, 0.25, 0.28), 0.4), fan)
for k in range(3):
    b = empty("fb%d" % k, (0, 0, -0.05), fan); b.rotation_euler = (0, 0, R(120 * k)); cube((1.7, 0.35, 0.04), (1.05, 0, 0), col((0.55, 0.38, 0.22), 0.6), b)
# phone Dadi holds (back faces the camera)
phone = empty("phone", HIDE)
cube((0.5, 0.05, 0.95), (0, 0, 0), col((0.12, 0.12, 0.15), 0.3), phone); cube((0.42, 0.02, 0.85), (0, 0.03, 0), col((0.5, 0.75, 1.0), 0.3, emit=0.8), phone); cyl(0.05, 0.03, (0.12, -0.04, 0.38), col((0.02, 0.02, 0.03)), phone, rot=(R(90), 0, 0))

OXC = 120
rc = room("roomC", OXC, (0.55, 0.72, 0.76), (0.5, 0.45, 0.4), (0.3, 0.25, 0.2))
cyl(0.06, 3.6, (OXC + 2.6, 5.0, 1.8), col((0.2, 0.2, 0.2)), rc); cone(0.7, 0.35, 0.8, (OXC + 2.6, 5.0, 3.9), col((1, 0.9, 0.6), 0.5, emit=0.4), rc)
pappu = person("pappu", col((0.2, 0.45, 0.85), 0.8), col((0.15, 0.15, 0.2), 0.8), hair=(0.1, 0.07, 0.05))
dadi = person("dadi", col((0.96, 0.96, 0.94), 0.8), col((0.96, 0.96, 0.94), 0.8), hair=(0.85, 0.85, 0.85), bun=True, dress=True)
papa = person("papa", col((0.95, 0.93, 0.85), 0.8), col((0.3, 0.25, 0.2), 0.8), hair=(0.1, 0.08, 0.06), moustache=True)
cube((0.36, 0.06, 0.06), (0, -0.535, 0.345), col((0.12, 0.08, 0.05), 0.7), papa["neck"])   # bigger moustache, sits just above the mouth
FANPOS = (OX, 0.2, 5.6); FANUP = (OX, -1.9, 5.6)

def cu(ox, d0, d1, z=1.4, tz=1.34):
    return ((ox, -d0, z), (ox, 0, tz), (ox, -d1, z), (ox, 0, tz))
SHOTS = {
    "cu_p": cu(0, 3.9, 3.5), "cu_p2": cu(0.1, 3.5, 3.8), "cu_a": cu(OXC, 3.9, 3.5),
    "cu_d": cu(OX, 3.9, 3.5), "cu_d2": cu(OX - 0.1, 3.5, 3.8), "tight_d": cu(OX, 3.3, 2.95),
    "wide_p": ((0, -7.2, 3.0), (0, 0, 1.7), (0, -6.6, 2.9), (0, 0, 1.7)),
    "wide_d": ((OX, -7.2, 3.0), (OX, 0, 2.2), (OX, -6.6, 2.9), (OX, 0, 2.2)),
    "fan": ((OX - 0.3, -2.5, 1.2), (OX, -1.9, 5.6), (OX + 0.3, -2.4, 1.2), (OX, -1.9, 5.6)),
}
WHO = {"p": (pappu, (0, 0), "pp", 0), "d": (dadi, (OX, 0), "pd", OX), "a": (papa, (OXC, 0), "pa", 0)}
cu_shots = ("cu_p", "cu_p2", "cu_a", "cu_d", "cu_d2", "tight_d")
for i, s in each_scene():
    shot(s["shot"], SHOTS)
    cam.data.lens = 26
    cam.data.keyframe_insert("lens", frame=S.f0); cam.data.keyframe_insert("lens", frame=S.f1)
    sh = s["shot"]; show_ = s.get("show", [])
    for k, (d, xy, pk, ox) in WHO.items():
        if k not in show_: hide(d); continue
        pose = s.get(pk, "stand")
        put_person(d, xy, "-y", pose, scale=1.1 if k == "a" else 1.0)
        if s.get(pk + "2"): pose_at(d, S.at(0.5), s[pk + "2"]); pose_at(d, S.f1, s[pk + "2"])
    fan.scale = (0.8,) * 3 if sh == "fan" else (1, 1, 1); key(fan, S.f0, "scale"); key(fan, S.f1, "scale")
    if sh == "fan":
        place(fan, S.f0, FANUP, 0.0); place(fan, S.f1, FANUP, R(360 * max(1, S.n / 9.0)))
    elif sh == "wide_d":
        place(fan, S.f0, FANPOS, 0.0); place(fan, S.f1, FANPOS, R(360 * max(1, S.n / 9.0)))
    else: hide(fan)
    if sh == "wide_d":
        place(phone, S.f0, (OX, -0.7, 1.3), R(8)); place(phone, S.f1, (OX, -0.7, 1.3), R(8))
    else: hide(phone)
finish(linear=("fan", "phone"))
