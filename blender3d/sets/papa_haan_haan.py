"""Set for 'Papa ka haan haan' (Hindi comedy): living room with cricket on TV; Papa, Pappu, Mummy, Chintu.
Scene fields: shot (cu_a cu_a2 cu_p cu_c cu_c2 cu_m cu_m2 two_am), show (list of a/p/c/m), say_by (speaker: mouth flaps while he/she talks),
pa/pp/pc/pm = pose, pa2/pp2/pc2/pm2 = pose at mid-scene."""
import os, sys; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from kit3d import *

world(sky=(0.8, 0.88, 0.95), strength=0.45, sun=1.8, sun_rot=(50, 0, -20))
for _l in bpy.data.lights:
    if _l.type == 'SUN':
        _l.angle = 0.35   # soft shadow edges: the head shadow on Papa's shirt looked stair-stepped
        if hasattr(_l, 'use_contact_shadow'): _l.use_contact_shadow = False
ground((0.8, 0.72, 0.6), bump=0.05)
room = empty("room", (0, 0, 0))
cube((60, 24, 0.1), (0, -4, 0.05), col((0.8, 0.62, 0.48), 0.5), room)                   # floor
cube((40, 0.3, 20), (0, 6, 10), col((0.95, 0.78, 0.45), 0.9), room)                     # back wall (mustard, mid-tone)
cube((40, 0.3, 0.35), (0, 5.8, 0.18), col((0.6, 0.38, 0.25), 0.8), room)                # skirting
# sofa (left), TV on a stand (right) showing cricket, wall clock, window, photo frame, plant
sofa = empty("sofa", (-4.2, 4.6, 0), room)
cube((3.4, 1.3, 0.9), (0, 0, 0.5), col((0.25, 0.5, 0.6), 0.8), sofa); cube((3.4, 0.35, 1.6), (0, 0.5, 1.2), col((0.22, 0.45, 0.55), 0.8), sofa)
for sx in (-1.8, 1.8): cube((0.35, 1.3, 1.2), (sx, 0, 0.7), col((0.2, 0.4, 0.5), 0.8), sofa)
tv = empty("tv", (4.6, 5.3, 0), room)
cube((2.6, 0.9, 0.9), (0, 0, 0.45), col((0.5, 0.33, 0.2), 0.8), tv); cube((2.4, 0.12, 1.4), (0, -0.1, 1.8), col((0.05, 0.05, 0.08), 0.3), tv)
cube((2.1, 0.05, 1.15), (0, -0.18, 1.8), col((0.25, 0.6, 0.3), 0.3, emit=0.6), tv)            # green ground
cube((0.45, 0.05, 0.9), (0, -0.2, 1.8), col((0.8, 0.7, 0.45), 0.3, emit=0.5), tv)            # pitch strip
for dx, dz in ((-0.6, 2.1), (0.5, 1.6), (-0.3, 1.5), (0.7, 2.0)): sph(0.05, (dx, -0.22, dz), col((1, 1, 1), 0.3, emit=0.8), tv)
cyl(0.55, 0.1, (0.6, 5.6, 5.0), col((0.95, 0.95, 0.9), 0.5), room, rot=(R(90), 0, 0)); cube((0.06, 0.05, 0.4), (0.6, 5.5, 5.1), col((0.1, 0.1, 0.1)), room); cube((0.3, 0.05, 0.05), (0.72, 5.5, 5.0), col((0.1, 0.1, 0.1)), room)
cube((2.0, 0.1, 2.0), (-1.2, 5.78, 4.2), col((0.6, 0.8, 0.95), 0.2, emit=0.4), room)
cube((0.08, 0.12, 2.1), (-1.2, 5.72, 4.2), col((0.9, 0.9, 0.9)), room); cube((2.1, 0.12, 0.08), (-1.2, 5.72, 4.2), col((0.9, 0.9, 0.9)), room)
cube((1.2, 0.08, 0.9), (2.8, 5.78, 4.6), col((0.55, 0.35, 0.2), 0.7), room); cube((1.0, 0.1, 0.7), (2.8, 5.74, 4.6), col((0.4, 0.6, 0.85), 0.6), room)
cyl(0.45, 0.6, (7.4, 4.8, 0.3), col((0.75, 0.4, 0.3), 0.7), room); sph(0.7, (7.4, 4.8, 1.2), col((0.3, 0.55, 0.3), 0.9), room, scale=(1, 1, 1.2))

papa = person("papa", col((0.95, 0.93, 0.85), 0.8), col((0.3, 0.25, 0.2), 0.8), hair=(0.1, 0.08, 0.06), moustache=True)
pappu = person("pappu", col((0.2, 0.45, 0.85), 0.8), col((0.15, 0.15, 0.2), 0.8), hair=(0.1, 0.07, 0.05))
mummy = person("mummy", col((0.85, 0.2, 0.35), 0.8), col((0.85, 0.2, 0.35), 0.8), hair=(0.08, 0.05, 0.04), bun=True, dress=True)
chintu = person("chintu", col((0.95, 0.75, 0.1), 0.8), col((0.2, 0.3, 0.55), 0.8), hair=(0.1, 0.07, 0.05))
# Chintu's phone (recording): held in front of his chest in the scenes with "phone": true
phone = empty("phone", (-0.13, -0.12, -0.62), chintu["sh"]["R"]); phone.rotation_euler = (R(60), R(-12), 0); phone.scale = (0.75, 0.75, 0.75)
cube((0.36, 0.05, 0.62), (0, 0, 0), col((0.08, 0.08, 0.1), 0.3), phone); cube((0.31, 0.02, 0.54), (0, -0.035, 0), col((0.12, 0.25, 0.55), 0.3, emit=0.5), phone)
sph(0.045, (0.0, -0.05, 0.2), col((0.95, 0.1, 0.1), 0.3, emit=2.0), phone, seg=12)
PA, PP, PC, PM = (-1.4, 0.0), (1.4, 0.0), (1.4, 0.0), (1.4, 0.0)

def cu(x, y, tz, d0, d1):
    """Waist-up close-up (a 9:16 frame at lens 40 is 0.9*d tall): camera d0 -> d1 in front, level, looking at height tz."""
    return ((x, y - d0, tz + 0.05), (x, y, tz), (x, y - d1, tz + 0.05), (x, y, tz))
FZ, FC = 1.62, 1.2      # look-at height (normal person, Chintu at scale 0.75)
SHOTS = {
    "cu_a": cu(PA[0], PA[1], FZ, 3.8, 3.4), "cu_a2": cu(PA[0], PA[1], FZ, 3.4, 3.8),
    "cu_p": cu(PP[0], PP[1], FZ, 3.8, 3.4), "cu_p2": cu(PP[0], PP[1], FZ, 3.4, 3.8),
    "cu_m": cu(PM[0], PM[1], FZ, 3.8, 3.4), "cu_m2": cu(PM[0], PM[1], FZ, 3.4, 3.8),
    "cu_c": cu(PC[0], PC[1], FC, 3.1, 2.7), "cu_c2": cu(PC[0], PC[1], FC, 2.7, 3.1),
    "two_am": ((0, -10.8, 3.0), (0, 0, 1.3), (0, -10.0, 2.9), (0, 0, 1.3)),
}
WHO = {"a": (papa, PA, "pa", 1.0), "p": (pappu, PP, "pp", 1.0), "c": (chintu, PC, "pc", 0.75), "m": (mummy, PM, "pm", 1.0)}
NAMES = {"papa": "a", "pappu": "p", "chintu": "c", "mummy": "m"}
for i, s in each_scene():
    shot(s["shot"], SHOTS)
    cam.data.lens = 40; cam.data.keyframe_insert("lens", frame=S.f0); cam.data.keyframe_insert("lens", frame=S.f1)
    show_ = s.get("show", [])
    showg(phone, S.f0, bool(s.get("phone") and "c" in show_)); showg(phone, S.f1, bool(s.get("phone") and "c" in show_))
    for k, (d, xy, pk, sz) in WHO.items():
        if k not in show_: hide(d); continue
        pos = xy
        if s["shot"] == "two_am": pos = {"a": (-1.3, 0.0), "m": (1.3, 0.0)}[k]
        face = "-y" if s["shot"] != "two_am" else {"a": "+x-y", "m": "-x-y"}[k]
        pose = s.get(pk, "stand")
        put_person(d, pos, face, pose, scale=sz)
        if s.get(pk + "2"): pose_at(d, S.at(0.5), s[pk + "2"]); pose_at(d, S.f1, s[pk + "2"])
        # lip sync: the speaker's mouth flaps open/closed while the voice runs, then returns to the pose mouth
        if NAMES[s.get("say_by", "")] == k:
            nvoice = int(tim["voice_lens"][i] * FPS)
            for n, f in enumerate(range(S.f0, S.f0 + max(2, min(nvoice, S.n)), 3)):
                for mk, o in d["mouth"].items(): show(o, f, mk == ("o" if n % 2 == 0 else "flat"))
            endm = POSES[s.get(pk + "2", pose)][3]
            for mk, o in d["mouth"].items(): show(o, min(S.f1, S.f0 + nvoice), mk == endm)
finish(linear=("papa", "pappu", "chintu", "mummy"))
