"""Set for 'Papa ne dal banayi, seeti padosi ki thi' (Hindi comedy): Indian kitchen, Papa + Pappu + Mummy.
Scene fields: shot (cu_a cu_a2 cu_p cu_p2 cu_m cu_m2 stove two_ap; list = several), show (list of a/p/m), pa/pp/pm = pose,
pa2/pp2/pm2 = pose at mid-scene, nb = 1 -> the neighbour's cooker (seen through the window) whistles (its weight hops)."""
import os, sys; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from kit3d import *

world(sky=(0.8, 0.88, 0.95), strength=0.5, sun=1.9, sun_rot=(50, 0, -20))
ground((0.8, 0.72, 0.6), bump=0.05)
room = empty("room", (0, 0, 0))
cube((30, 22, 0.1), (0, -4, 0.05), col((0.8, 0.68, 0.55), 0.5), room)                       # tile floor
cube((30, 0.3, 20), (0, 6, 10), col((0.45, 0.72, 0.66), 0.9), room)                          # back wall (mid teal)
cube((30, 0.3, 0.35), (0, 5.8, 0.18), col((0.3, 0.45, 0.42), 0.8), room)                     # skirting
# counter along the back wall with a tiled splash-back
cube((24, 1.3, 1.5), (0, 5.05, 0.75), col((0.85, 0.82, 0.72), 0.6), room)
cube((24, 1.4, 0.1), (0, 5.05, 1.55), col((0.35, 0.3, 0.28), 0.5), room)
cube((24, 0.08, 1.6), (0, 5.72, 2.4), col((0.9, 0.85, 0.7), 0.6), room)
# gas stove + OUR pressure cooker (silent) at x = 1.7
cube((1.9, 1.0, 0.18), (1.7, 5.0, 1.7), col((0.15, 0.15, 0.17), 0.4), room)
for bx in (1.35, 2.05): cyl(0.22, 0.05, (bx, 4.75, 1.82), col((0.5, 0.5, 0.52), 0.3, metal=0.5), room)
ck = empty("cooker", (1.35, 5.05, 1.8), room)
cyl(0.62, 0.9, (0, 0, 0.45), col((0.72, 0.74, 0.78), 0.3, metal=0.6), ck); cyl(0.66, 0.12, (0, 0, 0.95), col((0.65, 0.67, 0.72), 0.3, metal=0.6), ck)
cyl(0.09, 0.14, (0, 0, 1.08), col((0.1, 0.1, 0.1), 0.5), ck); cube((0.9, 0.16, 0.12), (0.95, -0.05, 0.6), col((0.1, 0.1, 0.1), 0.6), ck)
# shelf with jars (right) and a wall clock
cube((3.2, 0.5, 0.1), (5.0, 5.5, 4.6), col((0.5, 0.33, 0.2), 0.7), room)
for k, c in enumerate(((0.9, 0.5, 0.2), (0.85, 0.75, 0.2), (0.7, 0.25, 0.25), (0.35, 0.55, 0.3))): cyl(0.3, 0.7, (3.8 + k * 0.8, 5.5, 5.0), col(c, 0.6), room)
cyl(0.55, 0.1, (-6.2, 5.6, 5.0), col((0.95, 0.95, 0.9), 0.5), room, rot=(R(90), 0, 0)); cube((0.06, 0.05, 0.4), (-6.2, 5.5, 5.1), col((0.1, 0.1, 0.1)), room); cube((0.3, 0.05, 0.05), (-6.08, 5.5, 5.0), col((0.1, 0.1, 0.1)), room)
# window (x = -2.0) with the NEIGHBOUR's pink kitchen behind it: their cooker sits on their sill
WX = -2.0
cube((2.6, 0.1, 2.3), (WX, 5.76, 4.0), col((0.95, 0.65, 0.7), 0.8), room)                     # neighbour's pink wall seen through the opening
cube((2.7, 0.2, 0.12), (WX, 5.7, 5.2), col((0.9, 0.9, 0.9)), room); cube((2.7, 0.2, 0.12), (WX, 5.7, 2.8), col((0.9, 0.9, 0.9)), room)
cube((0.12, 0.16, 2.3), (WX - 1.3, 5.7, 4.0), col((0.9, 0.9, 0.9)), room); cube((0.12, 0.16, 2.3), (WX + 1.3, 5.7, 4.0), col((0.9, 0.9, 0.9)), room)
nbk = empty("nbcooker", (WX, 5.6, 3.0), room); mm = col((0.8, 0.82, 0.86), 0.3, metal=0.6)
cyl(0.45, 0.65, (0, 0, 0.33), mm, nbk); cyl(0.48, 0.1, (0, 0, 0.7), mm, nbk)
nbw = cyl(0.07, 0.12, (WX, 5.6, 3.8), col((0.1, 0.1, 0.1), 0.5), room)
nbw.name = "nbw"
puffs = [sph(0.17 + 0.05 * k, (WX + (-0.25, 0.2, -0.1)[k], 5.45, 4.45 + 0.4 * k), col((1, 1, 1), 0.9, emit=0.5), room, scale=(1.3, 0.7, 1)) for k in range(3)]
for q in puffs: show(q, 1, False)

pappu = person("pappu", col((0.2, 0.45, 0.85), 0.8), col((0.15, 0.15, 0.2), 0.8), hair=(0.1, 0.07, 0.05))
mummy = person("mummy", col((0.85, 0.2, 0.35), 0.8), col((0.85, 0.2, 0.35), 0.8), hair=(0.08, 0.05, 0.04), bun=True, dress=True)
papa = person("papa", col((0.95, 0.93, 0.85), 0.8), col((0.3, 0.25, 0.2), 0.8), hair=(0.1, 0.08, 0.06), moustache=True)
cube((0.36, 0.06, 0.06), (0, -0.535, 0.345), col((0.12, 0.08, 0.05), 0.7), papa["neck"])

PA, PP, PM = (0.0, 2.3), (-3.4, 0.0), (3.4, 0.0)
def cu(x, y, d0, d1, z=1.95, tz=1.62):
    return ((x, y - d0, z), (x, y, tz), (x, y - d1, z), (x, y, tz))
SHOTS = {
    "cu_a": cu(PA[0], PA[1], 6.4, 5.8), "cu_a2": cu(PA[0] - 0.1, PA[1], 5.8, 6.4),
    "cu_p": cu(PP[0], PP[1], 6.4, 5.8), "cu_p2": cu(PP[0], PP[1], 5.8, 6.4),
    "cu_m": cu(PM[0], PM[1], 6.4, 5.8), "cu_m2": cu(PM[0], PM[1], 5.8, 6.4),
    "stove": ((0.1, -5.6, 2.6), (0.1, 3.5, 2.2), (0.1, -4.9, 2.5), (0.1, 3.5, 2.2)),
    "two_ap": ((-1.5, -9.4, 2.8), (-1.5, 0.8, 1.8), (-1.5, -8.8, 2.7), (-1.5, 0.8, 1.8)),
}
WHO = {"a": (papa, PA, "pa"), "p": (pappu, PP, "pp"), "m": (mummy, PM, "pm")}
for i, s in each_scene():
    shot(s["shot"], SHOTS)
    cam.data.lens = 40; cam.data.keyframe_insert("lens", frame=S.f0); cam.data.keyframe_insert("lens", frame=S.f1)
    sh = s["shot"] if isinstance(s["shot"], str) else s["shot"][0]; show_ = s.get("show", [])
    for k, (d, xy, pk) in WHO.items():
        if k not in show_: hide(d); continue
        pose = s.get(pk, "stand"); face = "-y"
        if sh == "stove" and k == "a": xy = (-0.4, 2.6); face = "-x-y"
        if sh == "two_ap": face = {"a": "-x-y", "p": "+x-y"}[k]; xy = {"a": (-0.2, 0.8), "p": (-2.9, 0.8)}[k]
        put_person(d, xy, face, pose)
        if s.get(pk + "2"): pose_at(d, S.at(0.5), s[pk + "2"]); pose_at(d, S.f1, s[pk + "2"])
    # neighbour's cooker weight hops while it whistles (nb=1)
    if s.get("nb"):
        for k in range(0, S.n, 3):
            f = S.f0 + k; up = (k // 3) % 2
            nbw.location = (WX, 5.6, 3.8 + (0.18 if up else 0)); key(nbw, f, "location")
            nbk.rotation_euler = (0, 0, R(4 if up else -4)); key(nbk, f, "rotation_euler")
            for j, q in enumerate(puffs): show(q, f, (k // 3 + j) % 3 != 0)
    else:
        nbw.location = (WX, 5.6, 3.8); key(nbw, S.f0, "location"); key(nbw, S.f1, "location")
        nbk.rotation_euler = (0, 0, 0); key(nbk, S.f0, "rotation_euler"); key(nbk, S.f1, "rotation_euler")
        for q in puffs: show(q, S.f0, False)
finish(linear=("nbw", "nbcooker"))
