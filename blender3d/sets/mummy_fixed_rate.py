"""Set for 'Mummy fixed rate' (Hindi comedy): sabzi market stall. Phase 0: Mummy (front-left) bargains, Sabziwala behind the stall.
Phase 1: Mummy behind the stall, Pappu front-left, Sabziwala front-right.
Scene fields: ph (0/1), shot (cu_mf cu_mf2 cu_vb cu_vb2 cu_mb cu_mb2 cu_pf cu_pf2 cu_vf wide three), show (m/p/v), pm/pp/pv + pm2/pp2/pv2 = poses."""
import os, sys; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from kit3d import *

world(sky=(0.75, 0.85, 0.95), strength=0.45, sun=1.8, sun_rot=(50, 0, -20))
ground((0.62, 0.55, 0.45), bump=0.05)
mk = empty("market", (0, 0, 0))
cube((60, 0.3, 22), (0, 9.0, 11), col((0.35, 0.62, 0.66), 0.9), mk)                       # pastel teal building wall (mid-tone)
cube((60, 0.32, 0.5), (0, 8.9, 0.25), col((0.28, 0.45, 0.5), 0.8), mk)
for wx in (-9, 9): cube((2.2, 0.1, 2.6), (wx, 8.8, 5.0), col((0.95, 0.85, 0.5), 0.5, emit=0.3), mk); cube((2.4, 0.08, 0.12), (wx, 8.75, 6.35), col((0.4, 0.28, 0.2)), mk)
cube((2.2, 0.2, 3.4), (-16, 8.8, 1.7), col((0.55, 0.35, 0.25), 0.8), mk)
# stall: table (z top 1.4) at y 2.6, striped awning high above, price board hanging at the front edge
tb = empty("stall", (0, 2.6, 0), mk)
cube((9.0, 1.6, 0.15), (0, 0, 1.4), col((0.55, 0.36, 0.22), 0.7), tb)
for tx in (-4.2, 4.2):
    for ty in (-0.7, 0.7): cube((0.15, 0.15, 1.4), (tx, ty, 0.7), col((0.4, 0.26, 0.16), 0.7), tb)
cube((9.0, 0.1, 1.2), (0, -0.82, 0.8), col((0.9, 0.75, 0.3), 0.6), tb)
bt = col((0.1, 0.1, 0.1), 0.5)
text("TAMATAR Rs 60", (0, -0.9, 0.55), 0.38, bt, tb)
for k, bx in enumerate((-3.6, -2.0, -2.8, 3.9)):   # piles stay off the centre so no face is hidden                                           # piles of produce
    cube((1.5, 1.0, 0.3), (bx, 0.0, 1.62), col((0.6, 0.45, 0.25), 0.8), tb)
    c = [(0.85, 0.15, 0.1), (0.75, 0.55, 0.25), (0.35, 0.6, 0.2), (0.85, 0.15, 0.1)][k]
    for a in range(6): sph(0.27, (bx - 0.45 + (a % 3) * 0.45, -0.18 + (a // 3) * 0.4, 1.95), col(c, 0.5), tb, seg=12)
    sph(0.27, (bx, 0.1, 2.25), col(c, 0.5), tb, seg=12)
for k in range(7):
    cube((1.4, 0.04, 0.9), (-4.2 + k * 1.4, 0.2, 7.1 - k * 0.0), col([(0.9, 0.35, 0.2), (0.96, 0.9, 0.7)][k % 2], 0.8), mk).rotation_euler = (R(-20), 0, 0)
cube((0.1, 0.1, 6.4), (-5.6, 4.9, 3.2), col((0.4, 0.28, 0.2)), mk); cube((0.1, 0.1, 6.4), (5.6, 4.9, 3.2), col((0.4, 0.28, 0.2)), mk)
# awning (stripes) behind and above the heads
for k in range(9):
    cube((1.3, 3.2, 0.06), (-5.2 + k * 1.3, 4.0, 6.3 - 0.0), col([(0.9, 0.35, 0.2), (0.96, 0.9, 0.7)][k % 2], 0.8), mk).rotation_euler = (R(12), 0, 0)
cyl(0.5, 0.8, (-7.5, 4.0, 0.4), col((0.75, 0.4, 0.3), 0.7), mk); cyl(0.5, 0.8, (7.5, 4.0, 0.4), col((0.3, 0.55, 0.3), 0.7), mk)

mummy = person("mummy", col((0.85, 0.2, 0.35), 0.8), col((0.85, 0.2, 0.35), 0.8), hair=(0.08, 0.05, 0.04), bun=True, dress=True)
pappu = person("pappu", col((0.2, 0.45, 0.85), 0.8), col((0.15, 0.15, 0.2), 0.8), hair=(0.1, 0.07, 0.05))
veg = person("sabziwala", col((0.9, 0.55, 0.15), 0.8), col((0.45, 0.4, 0.26), 0.8), hair=(0.1, 0.08, 0.06), moustache=True)
cube((0.36, 0.06, 0.06), (0, -0.535, 0.345), col((0.12, 0.08, 0.05), 0.7), veg["neck"])
FL, BK, FR = (-1.2, 0.2), (1.4, 3.6), (3.8, 0.2)
def cu(p, d0, d1, dx=0.0, z=1.9, tz=1.7):
    x, y = p; return ((x + dx, y - d0, z), (x, y, tz), (x + dx * 0.3, y - d1, z), (x, y, tz))
# positions per phase
LAY = {0: {"m": FL, "v": (1.4, 3.6)}, 1: {"m": BK, "p": FL, "v": FR}}
SHOTS = {
 "cu_mf": cu(FL, 5.6, 5.0), "cu_mf2": cu(FL, 5.0, 5.6, 0.3),
 "cu_vb": cu((1.4, 3.6), 5.6, 5.0), "cu_vb2": cu((1.4, 3.6), 5.0, 5.6, -0.3),
 "cu_mb": cu(BK, 5.6, 5.0), "cu_mb2": cu(BK, 6.2, 5.8),
 "cu_pf": cu(FL, 5.6, 5.0), "cu_pf2": cu(FL, 6.2, 5.8),
 "cu_vf": cu(FR, 5.6, 5.0),
 "wide": ((1.3, -10.4, 3.0), (1.3, 1.8, 2.2), (1.3, -11.0, 3.0), (1.3, 1.8, 2.2)),
 "three": ((1.3, -11.0, 3.0), (1.3, 1.8, 2.2), (1.3, -10.4, 3.0), (1.3, 1.8, 2.2)),
}
WHO = {"m": (mummy, "pm"), "p": (pappu, "pp"), "v": (veg, "pv")}
for i, s in each_scene():
    shot(s["shot"], SHOTS)
    cam.data.lens = 26 if s["shot"] in ("three", "wide") else 40; cam.data.keyframe_insert("lens", frame=S.f0); cam.data.keyframe_insert("lens", frame=S.f1)
    show_ = s.get("show", []); lay = LAY[s.get("ph", 0)]
    if s["shot"].startswith("cu_"): show_ = [{"m": "m", "p": "p", "v": "v"}[s["shot"][3]]]   # close-up: only the speaker is in the scene
    for k, (d, pk) in WHO.items():
        if k not in show_ or k not in lay: hide(d); continue
        put_person(d, lay[k], "-y", s.get(pk, "stand"))
        if s.get(pk + "2"): pose_at(d, S.at(0.5), s[pk + "2"]); pose_at(d, S.f1, s[pk + "2"])
finish()
