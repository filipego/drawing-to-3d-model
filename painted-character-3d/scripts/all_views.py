"""Compare every side and back picture with the 3D render from the same angle.

  python3 all_views.py PICTURES RENDERS OUT

PICTURES and RENDERS are folders with one transparent PNG per angle, turning from the front:
000 045 090 135 180 225 270 315. PICTURES holds the paintings: the front is the exact target, the others guide the shape. RENDERS holds
new renders of the current model in the same pose. OUT must be a new folder.

Clean floor lines and shadows out of the pictures first, they count as outline.
Each pair gets the same treatment: crop to the figure, one uniform scale, one shift. Nothing is warped.
Writes sides.png (pictures above, 3D below, overlap on each) and sides.json. Exits with an error until
every view passes: 99.5% for the front, 95% for the sides and back, 90% in between. Never change shape or paint by viewing angle to pass.
An outline that passes can still hide a wrong face, hair or paint, so look as well. Run smooth_turn.py too.
Needs Pillow and NumPy.
"""
import argparse
import hashlib
import json
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont

ANGLES = ["000", "045", "090", "135", "180", "225", "270", "315"]
NEEDED = {"000": 99.5, "090": 95.0, "180": 95.0, "270": 95.0}  # the angles in between: 90
TALL = 900


def figure(path):
    im = Image.open(path).convert("RGBA")
    solid = im.getchannel("A").point(lambda v: 255 if v >= 128 else 0)
    if solid.getextrema() != (0, 255):
        sys.exit(f"{path}: needs a transparent background")
    box = solid.getbbox()
    im = im.crop(box)
    return im.resize((max(1, round(im.width * TALL / im.height)), TALL), Image.Resampling.LANCZOS)


def mask(im):
    return np.asarray(im.getchannel("A")) >= 128


def best(picture, render):
    """Highest overlap over small uniform scales and any shift."""
    a, top, middle = mask(picture), (0, None, 0, 0), 1.0
    steps = [0.97, 0.98, 0.99, 1.0, 1.01, 1.02, 1.03]
    for n in range(13):
        if n == 7:  # finer steps around the best one
            steps += [middle + d for d in (-0.006, -0.004, -0.002, 0.002, 0.004, 0.006)]
        s = steps[n]
        im = render.resize((round(render.width * s), round(TALL * s)), Image.Resampling.LANCZOS)
        b = mask(im)
        size = (a.shape[0] + b.shape[0], a.shape[1] + b.shape[1])
        c = np.fft.irfft2(np.fft.rfft2(a, size) * np.conj(np.fft.rfft2(b, size)), size)
        y, x = np.unravel_index(c.argmax(), size)
        both = round(float(c[y, x]))
        share = 100 * both / (int(a.sum()) + int(b.sum()) - both)
        if share > top[0]:
            middle = s
            top = (share, im, int(x if x < a.shape[1] else x - size[1]), int(y if y < a.shape[0] else y - size[0]))
    return top


def same_art(picture, render, x, y):
    """True when the picture is really the model's own render."""
    pad = Image.new("RGBA", picture.size)
    pad.paste(render, (x, y))
    m = mask(picture) & mask(pad)
    a, b = (np.asarray(i.convert("RGB"), float)[m] for i in (picture, pad))
    return bool(len(a) and np.abs(a - b).mean() < 2)


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("pictures", type=Path)
    p.add_argument("renders", type=Path)
    p.add_argument("out", type=Path)
    a = p.parse_args()
    gone = [str(f / f"{n}.png") for f in (a.pictures, a.renders) for n in ANGLES if not (f / f"{n}.png").exists()]
    if gone:
        sys.exit("NOT DONE. Missing: " + ", ".join(gone))
    a.out.mkdir(parents=True)
    wide = 480
    sheet = Image.new("RGB", (wide * 8, TALL * 2 + 160), (231, 230, 233))
    draw, font = ImageDraw.Draw(sheet), ImageFont.load_default(40)
    rows, bad = {}, []
    for i, n in enumerate(ANGLES):
        pic, ren = figure(a.pictures / f"{n}.png"), figure(a.renders / f"{n}.png")
        share, fitted, x, y = best(pic, ren)
        copy = n != "000" and same_art(pic, fitted, x, y)
        ok = bool(share >= NEEDED.get(n, 90.0) and not copy)
        rows[n] = {"overlap": round(float(share), 2), "passes": ok, "picture_is_a_render": copy,
                   "picture_sha256": hashlib.sha256((a.pictures / f"{n}.png").read_bytes()).hexdigest()}
        if not ok:
            bad.append(n)
        print(f"{n}  {share:6.2f}%  " + ("this picture is a render of the model, use the painting" if copy
                                        else "ok" if ok else "REBUILD the parts that are off" if share < 90 else "keep going"))
        for im, top in ((pic, 20), (ren, TALL + 40)):
            im = im.copy()
            im.thumbnail((wide - 10, TALL))
            sheet.paste(im, (i * wide + (wide - im.width) // 2, top), im)
        draw.text((i * wide + wide // 2, TALL * 2 + 100), f"{n}   {np.floor(share * 10) / 10:.1f}%", font=font,
                  fill=(20, 110, 50) if ok else (180, 30, 30), anchor="mm")
    sheet.save(a.out / "sides.png")
    (a.out / "sides.json").write_text(json.dumps(rows, indent=1) + "\n", encoding="utf-8")
    if bad:
        sys.exit(f"NOT DONE. {len(bad)} of 8 views are too far from their picture: {', '.join(bad)}. Fix the one shared shape.")
    print("All 8 outlines pass. Now run smooth_turn.py on the turn, and compare the face, hair, clothes and paint in sides.png by eye.")


if __name__ == "__main__":
    main()
