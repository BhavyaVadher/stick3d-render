"""Set for 'Dadi aur doosri bahu' (Hindi comedy): living room, a smart speaker (the 'dabba') on a side table; Dadi, Mummy, Pappu, Papa.
Scene fields: shot (cu_d cu_d2 cu_m cu_m2 cu_p cu_p2 cu_a two_dm), show (list of d/m/p/a), say_by (speaker: mouth flaps while talking),
pd/pm/pp/pa = pose, pd2/... = pose at mid-scene, spk = 1 close-up with the speaker beside the person, 2 = two-shot (speaker between them)."""
import os, sys; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from kit3d import *

world(sky=(0.8, 0.88, 0.95), strength=0.45, sun=1.8, sun_rot=(50, 0, -20))
for _l in bpy.data.lights:
    if _l.type == 'SUN':
        _l.angle = 0.35
        if hasattr(_l, 'use_contact_shadow'): _l.use_contact_shadow = False
ground((0.8, 0.72, 0.6), bump=0.05)
room = empty("room", (0, 0, 0))
cube((60, 24, 0.1), (0, -4, 0.05), col((0.8, 0.62, 0.48), 0.5), room)
cube((40, 0.3, 20), (0, 6, 10), col((0.55, 0.72, 0.62), 0.9), room)                      # back wall sage green (mid-tone)
cube((40, 0.3, 0.35), (0, 5.8, 0.18), col((0.6, 0.38, 0.25), 0.8), room)
sofa = empty("sofa", (-5.0, 4.6, 0), room)
cube((3.4, 1.3, 0.9), (0, 0, 0.5), col((0.75, 0.35, 0.3), 0.8), sofa); cube((3.4, 0.35, 1.6), (0, 0.5, 1.2), col((0.7, 0.3, 0.27), 0.8), sofa)
for sx in (-1.8, 1.8): cube((0.35, 1.3, 1.2), (sx, 0, 0.7), col((0.65, 0.28, 0.25), 0.8), sofa)
cyl(0.55, 0.1, (0.9, 5.6, 5.0), col((0.95, 0.95, 0.9), 0.5), room, rot=(R(90), 0, 0)); cube((0.06, 0.05, 0.4), (0.9, 5.5, 5.1), col((0.1, 0.1, 0.1)), room); cube((0.3, 0.05, 0.05), (1.02, 5.5, 5.0), col((0.1, 0.1, 0.1)), room)
cube((2.0, 0.1, 2.0), (-2.2, 5.78, 4.2), col((0.6, 0.8, 0.95), 0.2, emit=0.4), room)
cube((0.08, 0.12, 2.1), (-2.2, 5.72, 4.2), col((0.9, 0.9, 0.9)), room); cube((2.1, 0.12, 0.08), (-2.2, 5.72, 4.2), col((0.9, 0.9, 0.9)), room)
cube((1.2, 0.08, 0.9), (3.4, 5.78, 4.6), col((0.55, 0.35, 0.2), 0.7), room); cube((1.0, 0.1, 0.7), (3.4, 5.74, 4.6), col((0.9, 0.7, 0.35), 0.6), room)
cyl(0.45, 0.6, (6.4, 4.8, 0.3), col((0.75, 0.4, 0.3), 0.7), room); sph(0.7, (6.4, 4.8, 1.2), col((0.3, 0.55, 0.3), 0.9), room, scale=(1, 1, 1.2))

# the 'dabba': a smart speaker with a glowing ring on a round side table
spk = empty("spk", HIDE)
cyl(0.07, 1.3, (0, 0, 0.65), col((0.45, 0.3, 0.18), 0.7), spk, v=10); cyl(0.4, 0.08, (0, 0, 0.04), col((0.45, 0.3, 0.18), 0.7), spk)
cyl(0.5, 0.1, (0, 0, 1.33), col((0.55, 0.38, 0.22), 0.6), spk, v=24)
cyl(0.3, 0.55, (0, 0, 1.65), col((0.3, 0.32, 0.38), 0.9), spk, v=24)
cyl(0.315, 0.07, (0, 0, 1.78), col((0.2, 0.9, 1.0), 0.3, emit=3.0), spk, v=24)       # glowing ring band
cyl(0.29, 0.04, (0, 0, 1.94), col((0.85, 0.85, 0.88), 0.4), spk, v=24)
sph(0.035, (0, -0.31, 1.58), col((1, 1, 1), 0.3, emit=3.0), spk, seg=8)

dadi = person("dadi", col((0.96, 0.96, 0.94), 0.8), col((0.96, 0.96, 0.94), 0.8), hair=(0.85, 0.85, 0.85), bun=True, dress=True)
mummy = person("mummy", col((0.85, 0.2, 0.35), 0.8), col((0.85, 0.2, 0.35), 0.8), hair=(0.08, 0.05, 0.04), bun=True, dress=True)
pappu = person("pappu", col((0.2, 0.45, 0.85), 0.8), col((0.15, 0.15, 0.2), 0.8), hair=(0.1, 0.07, 0.05))
papa = person("papa", col((0.95, 0.93, 0.85), 0.8), col((0.3, 0.25, 0.2), 0.8), hair=(0.1, 0.08, 0.06), moustache=True)

def cu(side, d0, d1, lx, tz):
    """Head-and-shoulders close-up: camera d0 -> d1 in front of the person at x=0, looking at (lx, 0, tz)."""
    return ((lx + side, -d0, tz + 0.05), (lx, 0, tz), (lx + side, -d1, tz + 0.05), (lx, 0, tz))
SHOTS = {}
for nm, (d0, d1, tz) in {"cu_d": (4.1, 3.8, 2.05), "cu_d2": (3.8, 4.1, 2.05), "cu_m": (4.1, 3.8, 2.05), "cu_m2": (3.8, 4.1, 2.05),
                         "cu_p": (4.3, 4.0, 2.3), "cu_p2": (4.0, 4.3, 2.3), "cu_a": (4.1, 3.8, 2.1)}.items():
    SHOTS[nm] = cu(0, d0, d1, 0.0, tz); SHOTS[nm + "_s"] = cu(0, d0, d1, 0.25, tz)
SHOTS["two_dm"] = ((0, -11.8, 3.0), (0, 0, 1.6), (0, -11.0, 2.9), (0, 0, 1.6))
WHO = {"d": (dadi, "pd"), "m": (mummy, "pm"), "p": (pappu, "pp"), "a": (papa, "pa")}
NAMES = {"dadi": "d", "mummy": "m", "pappu": "p", "papa": "a"}
for i, s in each_scene():
    sk = s.get("spk", 0); sh = s["shot"]
    shot(sh + "_s" if sk == 1 else sh, SHOTS)
    cam.data.lens = 40; cam.data.keyframe_insert("lens", frame=S.f0); cam.data.keyframe_insert("lens", frame=S.f1)
    show_ = s.get("show", [])
    for f in (S.f0, S.f1): showg(spk, f, bool(sk))
    if sk == 1: place(spk, S.f0, (0.68, 0.3, 0)); place(spk, S.f1, (0.68, 0.3, 0))
    elif sk == 2: place(spk, S.f0, (0, 0.3, 0)); place(spk, S.f1, (0, 0.3, 0))
    else: place(spk, S.f0, HIDE); place(spk, S.f1, HIDE)
    for k, (d, pk) in WHO.items():
        if k not in show_: hide(d); continue
        pos, face = (0.0, 0.0), "-y"
        if sh == "two_dm": pos, face = ((-1.5, 0.0), "+x-y") if k == "d" else ((1.5, 0.0), "-x-y")
        pose = s.get(pk, "stand")
        put_person(d, pos, face, pose)
        if s.get(pk + "2"): pose_at(d, S.at(0.5), s[pk + "2"]); pose_at(d, S.f1, s[pk + "2"])
        if NAMES[s.get("say_by", "")] == k:
            nvoice = int(tim["voice_lens"][i] * FPS)
            for n, f in enumerate(range(S.f0, S.f0 + max(2, min(nvoice, S.n)), 3)):
                for mk, o in d["mouth"].items(): show(o, f, mk == ("o" if n % 2 == 0 else "flat"))
            endm = POSES[s.get(pk + "2", pose)][3]
            for mk, o in d["mouth"].items(): show(o, min(S.f1, S.f0 + nvoice), mk == endm)
finish(linear=("dadi", "mummy", "pappu", "papa", "spk"))
