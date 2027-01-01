"""Make a visual review sheet of eight unblended pairs in a new folder.

Use 000.png, 045.png, ..., 315.png in both input folders. Supply complete
frames from one turn with fixed framing. Only overlay.py --view front can
check the registered front. This sheet never fits or scores drawings.
"""
import argparse
import hashlib
import json
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont, ImageOps

ANGLES = tuple(f"{a:03}" for a in range(0, 360, 45))


def read_image(path):
    with Image.open(path) as source:
        image = ImageOps.exif_transpose(source).convert("RGBA")
    if not image.getchannel("A").getbbox():
        raise ValueError(f"Empty image {path}")
    return image


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for arg in ("pictures", "renders", "out"):
        parser.add_argument(arg, type=Path)
    args = parser.parse_args()
    paths = {n: [folder / f"{n}.png" for folder in (args.pictures, args.renders)]
             for n in ANGLES}
    missing = [str(p) for files in paths.values() for p in files if not p.is_file()]
    if missing:
        parser.error("Missing files " + ", ".join(missing))
    if args.out.exists():
        parser.error("Choose a new output directory")
    width, height, header, gap = 580, 860, 48, 16
    sheet = Image.new("RGB", (4*width+gap, 4*(height+header)), "#1d232a")
    draw = ImageDraw.Draw(sheet)
    try:
        font = ImageFont.load_default(size=22)
    except TypeError:
        font = ImageFont.load_default()
    report = {}
    aspect = None
    for i, (n, files) in enumerate(paths.items()):
        guide, render = map(read_image, files)
        if guide.size == render.size and guide.tobytes() == render.tobytes():
            parser.error(f"{n} needs independent artwork. The two inputs are identical.")
        ratio = render.width / render.height
        if aspect is None:
            aspect = ratio
        if abs(ratio - aspect) > .002:
            parser.error(f"{n} changed the render aspect ratio. Check the camera.")
        x, y = i % 2 * (width*2+gap), i // 2 * (height+header)
        for col, im in enumerate((guide, render)):
            left = x + col*width
            title = "Gray or painted render" if col else ("Approved front" if n == "000" else "Volume guide")
            draw.text((left+14, y+9), f"{n}   {title}", fill="white", font=font)
            # Letterbox the full canvas. Never calculate a subject mask, shift or best fit.
            panel = Image.new("RGB", (width-2, height), "#5d6570")
            view = ImageOps.contain(im, panel.size, method=Image.Resampling.LANCZOS)
            panel.paste(view, ((panel.width-view.width)//2, (height-view.height)//2), view)
            sheet.paste(panel, (left, y+header))
        report[n] = {
            "role": "approved front" if n == "000" else "visual depth guide only",
            "picture_sha256": hashlib.sha256(files[0].read_bytes()).hexdigest(),
            "render_sha256": hashlib.sha256(files[1].read_bytes()).hexdigest(),
            "review": "pending visual inspection",
            "observations": {key: "" for key in (
                "head and hair", "chest and pelvis", "clothing and limbs",
                "attachments and gaps", "continuity", "open issues")}
        }
    args.out.mkdir(parents=True)
    sheet.save(args.out / "sides.png")
    (args.out / "sides.json").write_text(json.dumps(report, indent=2)+"\n", encoding="utf-8")
    print("Inspect all eight pairs and the continuous turn. Check the front separately.")


if __name__ == "__main__":
    main()
