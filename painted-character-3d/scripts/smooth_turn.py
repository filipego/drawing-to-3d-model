"""Find jumps in a 360 degree turn.

  python3 smooth_turn.py TURN

TURN is the turn video (needs ffmpeg) or a folder of PNG frames in order. Use one full, evenly timed
turn that starts at the front, with a still camera, a plain background and no writing, at least 120 frames.
The picture should change by about the same amount from each frame to the next. A frame that changes
much more than its neighbors needs inspection. A spike alone cannot identify the cause.
It can't see a slow blend between two shapes or paintings. Watch the turn for doubled lines and for
parts that change shape, and check that nothing in the model depends on the camera angle.
Needs Pillow and NumPy.
"""
import subprocess
import sys
from pathlib import Path

import numpy as np
from PIL import Image

LIMIT = 1.2


def frames(source):
    size = (480, 480)
    if source.is_dir():
        for f in sorted(source.glob("*.png")):
            with Image.open(f) as src:
                im = src.convert("RGBA")
                im.thumbnail(size, Image.Resampling.LANCZOS)
                if im.size != size:
                    pad = Image.new("RGBA", size)
                    pad.paste(im, ((size[0]-im.width)//2, (size[1]-im.height)//2))
                    im = pad
            back = Image.new("RGBA", size, (231, 230, 233, 255))
            yield np.asarray(Image.alpha_composite(back, im).convert("RGB")).astype(np.int16)
        return
    # Keep every decoded frame. Constant output size, no change in aspect ratio.
    vf = "scale=480:480:force_original_aspect_ratio=decrease,pad=480:480:(ow-iw)/2:(oh-ih)/2"
    cmd = ["ffmpeg", "-v", "error", "-xerror", "-i", str(source), "-map", "0:v:0",
           "-vf", vf, "-fps_mode", "passthrough", "-pix_fmt", "rgb24", "-f", "rawvideo", "-"]
    stride = size[0] * size[1] * 3
    with subprocess.Popen(cmd, stdout=subprocess.PIPE) as proc:
        while True:
            raw = proc.stdout.read(stride)
            if not raw:
                break
            if len(raw) != stride:
                proc.kill()
                raise ValueError("Incomplete video frame")
            yield np.frombuffer(raw, np.uint8).reshape(size[1], size[0], 3).astype(np.int16)
        if proc.wait():
            sys.exit("Video decode failed. Review the input file.")


def main():
    if sys.argv[1:] in (["-h"], ["--help"]):
        print(__doc__)
        return
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    # Stream frames, then compare the last one with the first.
    changes = []
    first = previous = None
    for frame in frames(Path(sys.argv[1])):
        if first is None:
            first = frame
        else:
            changes.append(np.abs(frame - previous).mean())
        previous = frame
    if first is None:
        sys.exit("No frames found.")
    changes.append(np.abs(first - previous).mean())
    change = np.asarray(changes)
    n = len(change)
    if n < 120:
        sys.exit(f"Only {n} frames. Use at least 120 for the full turn.")
    print(f"Checked {n} frames including the loop seam.")
    if change.max() < 0.02:
        sys.exit("No measurable motion. Check framing and playback.")
    flags = []
    neighbors = np.r_[-6:0, 1:7]
    for i, delta in enumerate(change):
        near = np.median(change[(i + neighbors) % n])
        ratio = delta / max(near, 0.05)
        if ratio > LIMIT or (delta == 0 and near > 0.05):
            flags.append((i, ratio))
    for i, ratio in flags:
        boundary = " (loop seam)" if i == n - 1 else ""
        print(f"Review frames {i} to {(i+1)%n}{boundary}, relative change {ratio:.2f}")
    if flags:
        sys.exit("Inspect flagged changes or holds in context before approval.")
    print("No abrupt changes flagged. Inspect the full turn for gradual shifts and clipping.")


if __name__ == "__main__":
    main()
