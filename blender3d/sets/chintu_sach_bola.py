"""Set for 'Mummy ki chocolate aur Chintu ka sach' (Hindi comedy): one living room, Pappu + Chintu + Mummy.
Scene fields: shot (cu_p cu_c cu_c2 cu_m two_a two_b three), show (list of p/c/m), pp/pc/pm = pose, pp2/pc2/pm2 = pose at mid-scene, choc (give)."""
import os, sys; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from kit3d import *

world(sky=(0.8, 0.88, 0.95), strength=0.55, sun=2.1, sun_rot=(50, 0, -20))
ground((0.8, 0.72, 0.6), bump=0.05)
room = empty("room", (0, 0, 0))
cube((26, 20, 0.1), (0, -4, 0.05), col((0.88, 0.78, 0.66), 0.5), room)                  # tile floor
cube((26, 0.3, 20), (0, 6, 10), col((0.99, 0.9, 0.62), 0.9), room)                      # back wall
cube((26, 0.3, 0.35), (0, 5.8, 0.18), col((0.7, 0.45, 0.3), 0.8), room)                 # skirting
# sofa (left), TV on a stand (right), wall clock, window, door + rangoli, framed photo
sofa = empty("sofa", (-3.4, 4.6, 0), room)
cube((3.4, 1.3, 0.9), (0, 0, 0.5), col((0.25, 0.5, 0.6), 0.8), sofa); cube((3.4, 0.35, 1.6), (0, 0.5, 1.2), col((0.22, 0.45, 0.55), 0.8), sofa)
for sx in (-1.8, 1.8): cube((0.35, 1.3, 1.2), (sx, 0, 0.7), col((0.2, 0.4, 0.5), 0.8), sofa)
tv = empty("tv", (3.8, 5.3, 0), room)
cube((2.4, 0.9, 0.9), (0, 0, 0.45), col((0.5, 0.33, 0.2), 0.8), tv); cube((2.2, 0.12, 1.3), (0, -0.1, 1.7), col((0.05, 0.05, 0.08), 0.3), tv)
cube((1.95, 0.05, 1.05), (0, -0.18, 1.7), col((0.2, 0.35, 0.5), 0.3, emit=0.6), tv)
cyl(0.55, 0.1, (0.3, 5.6, 5.0), col((0.95, 0.95, 0.9), 0.5), room, rot=(R(90), 0, 0)); cube((0.06, 0.05, 0.4), (0.3, 5.5, 5.1), col((0.1, 0.1, 0.1)), room); cube((0.3, 0.05, 0.05), (0.42, 5.5, 5.0), col((0.1, 0.1, 0.1)), room)
cube((2.0, 0.1, 2.0), (-3.5, 5.78, 4.0), col((0.6, 0.8, 0.95), 0.2, emit=0.4), room)
for wx in (-3.5,): cube((0.08, 0.12, 2.1), (wx, 5.72, 4.0), col((0.9, 0.9, 0.9)), room); cube((2.1, 0.12, 0.08), (wx, 5.72, 4.0), col((0.9, 0.9, 0.9)), room)
cube((1.6, 0.1, 3.4), (7.0, 5.78, 1.7), col((0.5, 0.3, 0.18), 0.7), room)
for k, (rr, c) in enumerate(((0.9, (0.9, 0.3, 0.4)), (0.6, (1, 0.8, 0.2)), (0.3, (0.3, 0.6, 0.9)))): cyl(rr, 0.02, (7.0, 3.6, 0.12 + k * 0.01), col(c, 0.6), room)
cube((1.2, 0.08, 0.9), (-0.9, 5.78, 4.4), col((0.55, 0.35, 0.2), 0.7), room); cube((1.0, 0.1, 0.7), (-0.9, 5.74, 4.4), col((0.9, 0.7, 0.4), 0.6), room)
# coffee table with the chocolate bar
table = empty("table", (0, 0.4, 0), room)
cube((2.0, 1.0, 0.12), (0, 0, 0.7), col((0.55, 0.36, 0.22), 0.6), table)
for tx in (-0.85, 0.85):
    for ty in (-0.4, 0.4): cube((0.1, 0.1, 0.7), (tx, ty, 0.35), col((0.4, 0.26, 0.16), 0.7), table)
choc = empty("choc", HIDE); choc.scale = (1.8, 1.8, 1.8)
cube((0.5, 0.3, 0.07), (0, 0, 0), col((0.3, 0.15, 0.08), 0.4), choc); cube((0.2, 0.31, 0.075), (0.1, 0, 0), col((0.85, 0.2, 0.3), 0.4), choc)

pappu = person("pappu", col((0.2, 0.45, 0.85), 0.8), col((0.15, 0.15, 0.2), 0.8), hair=(0.1, 0.07, 0.05))
mummy = person("mummy", col((0.85, 0.2, 0.35), 0.8), col((0.85, 0.2, 0.35), 0.8), hair=(0.08, 0.05, 0.04), bun=True, dress=True)
chintu = person("chintu", col((0.95, 0.75, 0.1), 0.8), col((0.2, 0.3, 0.55), 0.8), hair=(0.1, 0.07, 0.05))
PX, CX, MY = (-1.3, 0.0), (1.3, 0.0), (0.0, 2.4)
FZ = 2.0   # look-at height for people

def cu(x, y, z, tz, d0=3.0, d1=2.55):
    return ((x, y - d0, z), (x, y, tz), (x, y - d1, z), (x, y, tz))
SHOTS = {
    "cu_p": cu(PX[0], 0, 2.3, 2.0, 3.9, 3.4),
    "cu_c": cu(CX[0], 0, 1.7, 1.45, 2.95, 2.55),
    "cu_c2": cu(CX[0], 0, 1.7, 1.45, 2.55, 3.0),
    "cu_m": cu(MY[0], MY[1], 2.3, 2.0, 3.9, 3.4),
    "two_a": ((0, -7.2, 2.5), (0, 0, 1.0), (0, -6.8, 2.4), (0, 0, 1.0)),
    "two_b": ((-0.2, -6.5, 2.4), (0, 0, 1.0), (0.2, -6.0, 2.3), (0, 0, 1.0)),
    "three": ((0, -7.4, 2.8), (0, 1.0, 1.0), (0, -6.7, 2.7), (0, 1.0, 1.0)),
}
WHO = {"p": (pappu, PX, "pp", 1.0), "c": (chintu, CX, "pc", 0.75), "m": (mummy, MY, "pm", 1.0)}
cu_shots = ("cu_p", "cu_c", "cu_c2", "cu_m")
for i, s in each_scene():
    shot(s["shot"], SHOTS)
    sh = s["shot"]; show = s.get("show", [])
    for k, (d, xy, pk, sz) in WHO.items():
        if k not in show: hide(d); continue
        pose = s.get(pk, "stand")
        # the speaker faces the camera in close-ups; in two-shots the boys face each other
        if sh in cu_shots: face = "-y"
        elif sh == "three": face = {"p": "+x-y", "c": "-x-y", "m": "-y"}[k]
        else: face = {"p": "+x-y", "c": "-x-y"}[k]
        put_person(d, xy, face, pose, scale=sz)
        if s.get(pk + "2"): pose_at(d, S.at(0.5), s[pk + "2"]); pose_at(d, S.f1, s[pk + "2"])
    # table: hidden in Mummy's close-up (camera is in the room)
    if sh in ("cu_m", "three"): hide(table)
    else: place(table, S.f0, (0, 0.4, 0)); place(table, S.f1, (0, 0.4, 0))
    # the chocolate: on the table from the start, slides to Chintu when Pappu gives it, then it is eaten
    if i <= 3 or s.get("choc"):
        if sh in cu_shots: hide(choc)
        elif s.get("choc") == "give": move(choc, S.f0, S.f1, (-0.5, 0.2, 0.85), (0.8, 0.2, 0.85))
        else: place(choc, S.f0, (-0.5, 0.2, 0.85)); place(choc, S.f1, (-0.5, 0.2, 0.85))
    else: hide(choc)
finish(linear=("choc", "table"))
