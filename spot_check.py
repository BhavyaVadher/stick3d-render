"""Check a FIND-1-DIFFERENCE pair: exactly ONE region differs, small enough to be hard, big enough to be fair.

  python3 spot_check.py DIR      (DIR has A.png, B.png from blender3d/spot_scene.py)

Prints SPOT OK / SPOT FAIL with the region box + area and writes DIR/answer.png (B with the region circled, for QA only).
Rules: 1 region (pixels with a channel diff > 18, merged within 6 px); area 60..6000 px of the 1000x840 image;
not touching the outer 4% border (the edges get cropped/covered on phones).
"""
import json, os, sys
import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage

d = sys.argv[1]
A = np.asarray(Image.open(os.path.join(d, "A.png")).convert("RGB")).astype(int)
B = np.asarray(Image.open(os.path.join(d, "B.png")).convert("RGB")).astype(int)
m = np.abs(A - B).max(axis=2) > 18
m = ndimage.binary_dilation(m, iterations=6)
lab, n = ndimage.label(m)
regions = []
for k in range(1, n + 1):
    ys, xs = np.where(lab == k)
    regions.append({"area": int(len(xs)), "box": [int(xs.min()), int(ys.min()), int(xs.max()), int(ys.max())]})
def near(a, b, g=70):   # a change and its own shadow count as ONE difference
    return not (a[2] + g < b[0] or b[2] + g < a[0] or a[3] + g < b[1] or b[3] + g < a[1])
merged = True
while merged and len(regions) > 1:
    merged = False
    for i in range(len(regions)):
        for j in range(i + 1, len(regions)):
            if near(regions[i]["box"], regions[j]["box"]):
                a_, b_ = regions[i], regions.pop(j)
                a_["area"] += b_["area"]; a_["box"] = [min(a_["box"][0], b_["box"][0]), min(a_["box"][1], b_["box"][1]), max(a_["box"][2], b_["box"][2]), max(a_["box"][3], b_["box"][3])]
                merged = True; break
        if merged: break
H, W = m.shape
ok, why = True, []
if len(regions) != 1: ok = False; why.append(f"{len(regions)} regions (need exactly 1)")
for r in regions:
    x0, y0, x1, y1 = r["box"]
    if not 60 <= r["area"] <= 6000: ok = False; why.append(f"area {r['area']} outside 60..6000")
    if x0 < W * .04 or y0 < H * .04 or x1 > W * .96 or y1 > H * .96: ok = False; why.append("touches the border")
im = Image.open(os.path.join(d, "B.png")).convert("RGB"); dr = ImageDraw.Draw(im)
for r in regions:
    x0, y0, x1, y1 = r["box"]; cx, cy, rr = (x0 + x1) / 2, (y0 + y1) / 2, max(x1 - x0, y1 - y0) / 2 + 18
    dr.ellipse([cx - rr, cy - rr, cx + rr, cy + rr], outline=(255, 0, 0), width=5)
im.save(os.path.join(d, "answer.png"))
json.dump({"ok": ok, "regions": regions, "why": why}, open(os.path.join(d, "check.json"), "w"), indent=1)
print(("SPOT OK " if ok else "SPOT FAIL ") + json.dumps(regions) + (" | " + "; ".join(why) if why else ""))
sys.exit(0 if ok else 1)
