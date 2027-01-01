"""Compare the registered approved front with its front render. Only the front may be overlaid."""
import argparse
import json
from pathlib import Path
from PIL import Image, ImageChops as C, ImageStat, ImageOps


def load(path):
    with Image.open(path) as source:
        return ImageOps.exif_transpose(source).convert("RGBA")


def matte(im):
    return Image.alpha_composite(Image.new("RGBA", im.size, "#808080"), im).convert("RGB")


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--view", required=True, choices=["front"], help="Confirm this pair is the approved front. Inspect all other angles side by side.")
    p.add_argument("reference", type=Path)
    p.add_argument("render", type=Path)
    p.add_argument("out", type=Path, help="new directory")
    p.add_argument("--threshold", type=int, default=128)
    p.add_argument("--crop", nargs=4, type=int, metavar=("X0","Y0","X1","Y1"))
    args = p.parse_args()
    a, b = load(args.reference), load(args.render)
    if a.size != b.size:
        p.error("Match the cameras and canvas sizes first. No automatic resize.")
    if not 1 <= args.threshold <= 255:
        p.error("threshold must be between 1 and 255")
    if args.crop:
        x,y,r,d = args.crop
        if not (0 <= x < r <= a.width and 0 <= y < d <= a.height):
            p.error("crop outside canvas or empty")
    masks = [im.getchannel("A").point(lambda v: 255 if v >= args.threshold else 0)
             for im in (a,b)]
    valid = all(m.getextrema() == (0,255) for m in masks)
    if args.crop:
        a,b = a.crop(args.crop), b.crop(args.crop)
        masks = [m.crop(args.crop) for m in masks]
    left,right = matte(a),matte(b)
    pair = Image.new("RGB",(2*a.width,a.height))
    pair.paste(left)
    pair.paste(right,(a.width,0))
    files = {"pair":pair,"overlay":Image.blend(left,right,0.5),
             "difference":C.difference(left,right)}
    report = dict(reference=args.reference.name, render=args.render.name,
                  size=a.size, crop=args.crop, threshold=args.threshold,
                  iou=None, shared_rgb_mae=None, minimum_iou=0.995,
                  silhouette_check="crop_only" if args.crop else "unverified")
    if valid:
        m,n = masks
        shared = C.darker(m,n)
        missing,extra = C.subtract(m,n),C.subtract(n,m)
        files["silhouette"] = Image.merge("RGB",(missing,extra,extra))
        both,miss,over = [im.histogram()[255] for im in (shared,missing,extra)]
        total = both+miss+over
        report.update(shared=both, missing=miss, extra=over, iou=both/total if total else None)
        if not args.crop and total:
            report["silhouette_check"] = "threshold_met" if both*1000 >= total*995 else "revise"
        if both:
            delta = C.difference(a.convert("RGB"),b.convert("RGB"))
            report["shared_rgb_mae"] = sum(ImageStat.Stat(delta,shared).mean)/3
    else:
        report["warning"] = "No usable foreground/background separation in one or both alpha channels."
    args.out.mkdir(parents=True,exist_ok=False)
    for name,im in files.items():
        im.save(args.out/(name+".png"))
    result = json.dumps(report,indent=2)
    (args.out/"metrics.json").write_text(result+"\n",encoding="utf-8")
    print(result)


if __name__ == "__main__":
    main()
