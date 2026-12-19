"""Set for 'Dadi bowls Pappu out' (Hindi comedy): a gully with pastel houses, stumps, Papa's scooter. Cast: Dadi, Pappu, Papa.
Scene fields: shot (cu_d cu_d2 cu_p cu_p2 cu_a two two2 wide), show (list of d/p/a), pd/pp/pa = pose, pd2/pp2/pa2 = pose at mid-scene."""
import os, sys; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from kit3d import *

world(sky=(0.8, 0.88, 0.95), strength=0.45, sun=1.8, sun_rot=(50, 0, -20))
ground((0.62, 0.55, 0.48), bump=0.05)
gully = empty("gully", (0, 0, 0))
# pastel houses along the back, each with door and windows (house() faces -y)
for hx, wall, roof in ((-8.8, (0.9, 0.62, 0.62), (0.55, 0.3, 0.28)), (-1.5, (0.62, 0.78, 0.85), (0.6, 0.35, 0.25)),
                       (5.4, (0.9, 0.82, 0.55), (0.5, 0.32, 0.3)), (12.2, (0.65, 0.82, 0.65), (0.55, 0.3, 0.28))):
    house(hx, 9.0 if hx == -1.5 else 9.7, w=7.5, d=4.5, h=5.0, wall=wall, roof=roof)
# low compound wall along the lane and a neem tree on the left, far from every camera
cube((60, 0.4, 1.0), (0, 5.2, 0.5), col((0.75, 0.68, 0.58), 0.9), gully)
cube((60, 0.45, 0.12), (0, 5.2, 1.04), col((0.55, 0.45, 0.38), 0.9), gully)
tree(-15, 13, 1.5)
# rangoli by Dadi's door (flat coloured discs)
for r_, c_ in ((1.3, (0.9, 0.35, 0.4)), (0.95, (0.95, 0.8, 0.2)), (0.6, (0.3, 0.6, 0.85)), (0.3, (1, 1, 1))):
    cyl(r_, 0.02, (4.8, 3.2, 0.03 + (1.3 - r_) * 0.02), col(c_, 0.8), gully, v=24)

# stumps (fall backwards when bowled)
stumps = empty("stumps", (0, 3.2, 0))
for sx in (-0.2, 0, 0.2): cyl(0.045, 1.4, (sx, 0, 0.7), col((0.85, 0.7, 0.45), 0.7), stumps, v=10)
cube((0.2, 0.05, 0.05), (-0.1, 0, 1.42), col((0.95, 0.9, 0.6), 0.6), stumps); cube((0.2, 0.05, 0.05), (0.1, 0, 1.42), col((0.95, 0.9, 0.6), 0.6), stumps)
# Papa's scooter (faces -y), parked right of the lane
scooter = empty("scooter", (3.8, 3.2, 0), gully)
sb = col((0.2, 0.5, 0.7), 0.4)
cube((0.9, 2.2, 0.55), (0, 0, 0.75), sb, scooter); cube((0.8, 0.9, 0.2), (0, 0.35, 1.1), col((0.12, 0.12, 0.14), 0.7), scooter)
cube((0.5, 0.5, 1.1), (0, -0.95, 1.2), sb, scooter); cube((1.2, 0.1, 0.1), (0, -1.0, 1.85), col((0.1, 0.1, 0.1), 0.5), scooter)
sph(0.17, (0, -1.28, 1.35), col((1, 0.95, 0.7), 0.2, emit=1.0), scooter, seg=12)
for wy in (-0.9, 0.9): cyl(0.4, 0.22, (0, wy, 0.4), col((0.08, 0.08, 0.08), 0.6), scooter, rot=(0, R(90), 0))
# ball and bat (moved per scene)
ball = sph(0.2, HIDE, col((0.75, 0.1, 0.1), 0.4)); ball.name = "ball"
bat = empty("bat", HIDE); cube((0.14, 0.07, 1.1), (0, 0, 0.55), col((0.85, 0.65, 0.35), 0.6), bat); cyl(0.04, 0.5, (0, 0, 1.3), col((0.2, 0.2, 0.2), 0.6), bat, v=8)

dadi = person("dadi", col((0.96, 0.96, 0.94), 0.8), col((0.96, 0.96, 0.94), 0.8), hair=(0.85, 0.85, 0.85), bun=True, dress=True)
pappu = person("pappu", col((0.2, 0.45, 0.85), 0.8), col((0.15, 0.15, 0.2), 0.8), hair=(0.1, 0.07, 0.05))
papa = person("papa", col((0.95, 0.93, 0.85), 0.8), col((0.3, 0.25, 0.2), 0.8), hair=(0.1, 0.08, 0.06), moustache=True)
PD, PP, PA = (1.4, 1.0), (-1.4, 1.0), (0.0, 1.0)

def cu(x, y, d0, d1, z=1.9, tz=1.5):
    return ((x, y - d0, z), (x, y, tz), (x, y - d1, z), (x, y, tz))
SHOTS = {
    "cu_d": cu(PD[0], PD[1], 6.0, 5.6), "cu_d2": cu(PD[0] - 0.1, PD[1], 5.6, 6.0),
    "cu_p": cu(PP[0], PP[1], 6.0, 5.6), "cu_p2": cu(PP[0], PP[1], 5.6, 6.0),
    "cu_a": cu(PA[0], PA[1], 6.0, 5.6),
    "two":  ((0, -10.6, 2.8), (0, 0.8, 1.9), (0, -10.0, 2.7), (0, 0.8, 1.9)),
    "two2": ((-1.2, -10.2, 2.6), (0, 0.8, 1.9), (-0.4, -9.6, 2.6), (0, 0.8, 1.9)),
    "wide": ((0.8, -9.8, 2.6), (1.4, 1.5, 2.0), (1.1, -9.2, 2.5), (1.6, 1.5, 2.0)),
}
WHO = {"d": (dadi, PD, "pd"), "p": (pappu, PP, "pp"), "a": (papa, PA, "pa")}
BALL_HOME = (1.1, 0.3, 1.8)
for i, s in each_scene():
    shot(s["shot"], SHOTS)
    cam.data.lens = 30 if s["shot"] == "wide" else 40
    cam.data.keyframe_insert("lens", frame=S.f0); cam.data.keyframe_insert("lens", frame=S.f1)
    show_ = s.get("show", [])
    for k, (d, xy, pk) in WHO.items():
        if k not in show_: hide(d); continue
        put_person(d, xy, "-y", s.get(pk, "stand"))
        if s.get(pk + "2"): pose_at(d, S.at(0.5), s[pk + "2"]); pose_at(d, S.f1, s[pk + "2"])
    # stumps: standing until the bowled moment (end of scene 6), fallen in scene 7, then parked away
    sp = (0, 3.2, 0) if i <= 7 else HIDE
    place(stumps, S.f0, sp, 0); place(stumps, S.f1, sp, 0)
    if i == 6:
        stumps.rotation_euler = (0, 0, 0); key(stumps, S.f0, "rotation_euler"); key(stumps, S.at(0.8), "rotation_euler")
        stumps.rotation_euler = (R(-82), 0, 0); key(stumps, S.f1, "rotation_euler")
    else:
        stumps.rotation_euler = (R(-82), 0, 0) if i == 7 else (0, 0, 0); key(stumps, S.f0, "rotation_euler"); key(stumps, S.f1, "rotation_euler")
    place(scooter, S.f0, (3.8, 3.2, 0) if i in (10, 11) else HIDE); place(scooter, S.f1, (3.8, 3.2, 0) if i in (10, 11) else HIDE)
    # ball
    if i == 6: move(ball, S.f0, S.f1, BALL_HOME, (0, 3.0, 0.8))
    elif i == 7: move(ball, S.f0, S.f1, (-0.4, 3.5, 0.2), (-0.4, 3.5, 0.2))
    elif i == 10:
        place(ball, S.f0, (1.9, 0.6, 2.4)); place(ball, S.at(0.45), (2.9, 2.0, 5.5)); place(ball, S.f1, (3.8, 3.5, 1.5))
    else: hide(ball)
    # bat: lies beside Pappu until Dadi takes it
    if i in (6, 7): place(bat, S.f0, (-3.4, 0.5, 0.07), R(70)); bat.rotation_euler = (R(90), 0, R(70)); key(bat, S.f0, "rotation_euler"); key(bat, S.f1, "rotation_euler"); place(bat, S.f1, (-3.4, 0.5, 0.07))
    elif i == 10:
        bat.rotation_euler = (0, R(-25), 0); place(bat, S.f0, (2.5, 0.4, 0)); key(bat, S.f0, "rotation_euler"); key(bat, S.f1, "rotation_euler"); place(bat, S.f1, (2.5, 0.4, 0))
    else: hide(bat)
finish(linear=("ball", "stumps", "bat", "dadi", "pappu", "papa"))
