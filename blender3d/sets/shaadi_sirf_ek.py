"""Set for 'Shaadi mein sirf ek' (Hindi comedy): wedding hall with buffet; Pappu, Mummy, Papa.
Scene fields: shot (cu_m cu_m2 cu_p cu_p2 cu_a cu_a2 med_m med_a three), show (list of a/p/m), say_by (speaker),
pa/pp/pm = pose, pa2/pp2/pm2 = pose at mid-scene, plate = letters of whose plate is visible (p small, m/a mountain)."""
import os, sys; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from kit3d import *

world(sky=(0.85, 0.8, 0.8), strength=0.45, sun=1.7, sun_rot=(50, 0, -20))
for _l in bpy.data.lights:
    if _l.type == 'SUN':
        _l.angle = 0.35
        if hasattr(_l, 'use_contact_shadow'): _l.use_contact_shadow = False
ground((0.7, 0.55, 0.45), bump=0.05)
hall = empty("hall", (0, 0, 0))
cube((60, 24, 0.1), (0, -4, 0.05), col((0.78, 0.6, 0.45), 0.5), hall)                      # floor
cube((40, 0.3, 20), (0, 6, 10), col((0.5, 0.12, 0.2), 0.9), hall)                        # back wall maroon
for gx in range(-12, 13, 3): cube((0.5, 0.1, 20), (gx, 5.8, 10), col((0.85, 0.65, 0.2), 0.5), hall)   # gold stripes
cube((40, 0.3, 0.35), (0, 5.8, 0.18), col((0.45, 0.25, 0.15), 0.8), hall)
# marigold garlands (orange/yellow beads on swags) and balloons
for gx in range(-12, 13, 4):
    for k in range(9):
        t = k / 8; x = gx + t * 4; z = 7.2 - 0.9 * math.sin(math.pi * t)
        sph(0.2, (x, 5.5, z), col((1.0, 0.55, 0.05) if k % 2 else (1.0, 0.8, 0.1), 0.6), hall, seg=8)
for bx, bz, bc in ((-6.5, 5.2, (0.9, 0.3, 0.5)), (-5.7, 5.6, (0.3, 0.7, 0.9)), (6.0, 5.4, (0.95, 0.75, 0.2)), (6.8, 5.0, (0.4, 0.8, 0.4))):
    sph(0.5, (bx, 5.3, bz), col(bc, 0.3), hall, scale=(1, 0.8, 1.15), seg=12)
# buffet table (left, behind) with food bowls; mandap arch (right, behind)
buf = empty("buffet", (-8.0, 3.6, 0), hall)
cube((5.0, 1.3, 1.1), (0, 0, 0.55), col((0.95, 0.9, 0.8), 0.8), buf); cube((5.2, 1.5, 0.12), (0, 0, 1.12), col((0.7, 0.2, 0.2), 0.7), buf)
for bx, bc in ((-1.8, (0.45, 0.2, 0.1)), (-0.6, (1.0, 0.6, 0.1)), (0.6, (0.3, 0.55, 0.25)), (1.8, (0.9, 0.7, 0.2))):
    cyl(0.4, 0.3, (bx, 0, 1.33), col((0.8, 0.8, 0.82), 0.3, metal=0.5), buf); sph(0.33, (bx, 0, 1.5), col(bc, 0.5), buf, scale=(1, 1, 0.55), seg=12)
man = empty("mandap", (6.3, 4.2, 0), hall)
for mx in (-1.7, 1.7): cyl(0.14, 5.0, (mx, 0, 2.5), col((0.85, 0.65, 0.2), 0.5), man, v=10)
cube((4.2, 0.3, 0.3), (0, 0, 5.0), col((0.85, 0.65, 0.2), 0.5), man)
for k in range(7): sph(0.2, (-1.5 + k * 0.5, -0.1, 4.7 - 0.0), col((1.0, 0.55, 0.05) if k % 2 else (1.0, 0.8, 0.1), 0.6), man, seg=8)

mummy = person("mummy", col((0.85, 0.2, 0.35), 0.8), col((0.85, 0.2, 0.35), 0.8), hair=(0.08, 0.05, 0.04), bun=True, dress=True)
papa = person("papa", col((0.95, 0.93, 0.85), 0.8), col((0.3, 0.25, 0.2), 0.8), hair=(0.1, 0.08, 0.06), moustache=True)
pappu = person("pappu", col((0.2, 0.45, 0.85), 0.8), col((0.15, 0.15, 0.2), 0.8), hair=(0.1, 0.07, 0.05))

def make_plate(name, big):
    """Steel plate with food. big=True: a mountain of jalebi / gulab jamun / papdi / chutney balls."""
    r = empty(name, HIDE); cyl(0.62, 0.06, (0, 0, 0), col((0.85, 0.85, 0.88), 0.25, metal=0.6), r, v=24)
    if not big:
        sph(0.2, (0, 0, 0.17), col((0.42, 0.18, 0.08), 0.35), r, seg=12)       # one gulab jamun
    else:
        cs = [(0.42, 0.18, 0.08), (1.0, 0.55, 0.05), (0.85, 0.7, 0.3), (0.3, 0.55, 0.25), (0.9, 0.35, 0.25)]
        rnd = random.Random(5)
        for layer in range(5):
            n = 6 - layer if layer < 4 else 1; rad = 0.42 * (1 - layer * 0.18)
            for k in range(n):
                a = k / n * 2 * math.pi + layer; rr = rad if n > 1 else 0
                sph(0.22, (math.cos(a) * rr, math.sin(a) * rr, 0.2 + layer * 0.3), col(cs[(k + layer) % 5], 0.5), r, seg=10)
    return r
plates = {("p", False): make_plate("pl_p", False), ("m", True): make_plate("pl_m", True), ("a", True): make_plate("pl_a", True), ("pb", True): make_plate("pl_pb", True)}
PL_SMALL, PL_M, PL_A, PL_PB = plates[("p", False)], plates[("m", True)], plates[("a", True)], plates[("pb", True)]

def cu(x, tz, d0, d1, side=0.0):
    """Head-and-shoulders close-up: camera d0 -> d1 in front of the face, looking at height tz (side shifts the camera sideways)."""
    return ((x + side, -d0, tz + 0.1), (x, 0, tz), (x + side, -d1, tz + 0.1), (x, 0, tz))
FZ = 1.55
XM, XA, XP = 1.4, -1.4, 0.0
SHOTS = {
    "cu_m": cu(XM, FZ, 5.0, 4.6), "cu_m2": cu(XM, FZ, 4.6, 5.0, 0.2),
    "cu_p": cu(XP, FZ, 5.0, 4.6), "cu_p2": cu(XP, FZ, 4.6, 5.0, -0.2),
    "cu_a": cu(XA, FZ, 5.0, 4.6), "cu_a2": cu(XA, FZ, 4.6, 5.0, 0.2),
    "med_m": ((XM - 1.0, -8.6, 2.6), (XM - 1.0, 0, 1.8), (XM - 1.0, -7.8, 2.6), (XM - 1.0, 0, 1.8)),
    "med_a": ((XA + 1.0, -8.6, 2.6), (XA + 1.0, 0, 1.8), (XA + 1.0, -7.8, 2.6), (XA + 1.0, 0, 1.8)),
    "three": ((0.3, -11.0, 3.0), (0.3, 0, 1.6), (0.3, -10.2, 2.9), (0.3, 0, 1.6)),
}
WHO = {"m": (mummy, "pm"), "a": (papa, "pa"), "p": (pappu, "pp")}
NAMES = {"mummy": "m", "papa": "a", "pappu": "p"}
for i, s in each_scene():
    shot(s["shot"], SHOTS)
    cam.data.lens = 24 if s["shot"] == "three" else 40; cam.data.keyframe_insert("lens", frame=S.f0); cam.data.keyframe_insert("lens", frame=S.f1)
    show_ = s.get("show", []); sh = s["shot"]; pl = s.get("plate", "")
    three = sh == "three"
    posd = {"m": (2.7, 0.0), "a": (-2.7, 0.0), "p": (0.0, 0.0)} if three else {"m": (XM, 0.0), "a": (XA, 0.0), "p": (XP, 0.0)}
    if three: posd = {"p": (-3.0, 0.0), "m": (0.0, 0.0), "a": (3.0, 0.0)}
    for k, (d, pk) in WHO.items():
        if k not in show_: hide(d); continue
        put_person(d, posd[k], "-y", s.get(pk, "stand"))
        if s.get(pk + "2"): pose_at(d, S.at(0.5), s[pk + "2"]); pose_at(d, S.f1, s[pk + "2"])
        if NAMES[s.get("say_by", "")] == k:
            nvoice = int(tim["voice_lens"][i] * FPS)
            for n, f in enumerate(range(S.f0, S.f0 + max(2, min(nvoice, S.n)), 3)):
                for mk, o in d["mouth"].items(): show(o, f, mk == ("o" if n % 2 == 0 else "flat"))
            endm = POSES[s.get(pk + "2", s.get(pk, "stand"))][3]
            for mk, o in d["mouth"].items(): show(o, min(S.f1, S.f0 + nvoice), mk == endm)
    # plates: Pappu holds his small plate with both hands in front; Mummy holds her mountain in her LEFT hand (screen left), Papa in his RIGHT hand
    for o in plates.values(): place(o, S.f0, HIDE); place(o, S.f1, HIDE)
    def arm(d, side, deg):
        e = d["sh"][side]; e.rotation_euler = (0, R(deg), 0)
        for f in (S.f0, S.at(0.5), S.f1): key(e, f, "rotation_euler")
    if "p" in pl and "p" in show_:
        px = posd["p"][0]; PL_SMALL.scale = (0.8, 0.8, 0.8); key(PL_SMALL, S.f0, "scale")
        for f in (S.f0, S.f1): place(PL_SMALL, f, (px, -0.62, 1.2))
    if "m" in pl and "m" in show_:
        mx = posd["m"][0] - 1.12
        arm(mummy, "L", 70); arm(mummy, "R", -10)
        for f in (S.f0, S.f1): place(PL_M, f, (mx, -0.05, 1.3))
    if "a" in pl and "a" in show_:
        ax = posd["a"][0] + 1.12
        arm(papa, "R", -70); arm(papa, "L", 10)
        for f in (S.f0, S.f1): place(PL_A, f, (ax, -0.05, 1.3))
finish(linear=("papa", "pappu", "mummy", "pl_"))
