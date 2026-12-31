"""Find jumps in a 360 degree turn.

  python3 smooth_turn.py TURN

TURN is the turn video (needs ffmpeg) or a folder of PNG frames in order. Use one full, evenly timed
turn that starts at the front, with a still camera, a plain background and no writing, at least 120 frames.
The picture should change by about the same amount from each frame to the next. A frame that changes
much more than its neighbors is a jump: the model swapped its shape or paint there.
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
    size = (640, 360)
    if source.is_dir():
        for f in sorted(source.glob("*.png")):
            im = Image.open(f).convert("RGBA").resize(size, Image.Resampling.LANCZOS)
            back = Image.new("RGBA", size, (231, 230, 233, 255))
            yield np.asarray(Image.alpha_composite(back, im).convert("RGB")).astype(np.int16)
        return
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(source), "-vf", f"fps=30,scale={size[0]}:{size[1]}",
                          "-pix_fmt", "rgb24", "-f", "rawvideo", "-"], capture_output=True, check=True).stdout
    yield from np.frombuffer(raw, np.uint8).reshape(-1, size[1], size[0], 3).astype(np.int16)


def main():
    if len(sys.argv) != 2 or sys.argv[1] in ("-h", "--help"):
        sys.exit(__doc__)
    all_frames = list(frames(Path(sys.argv[1])))
    if len(all_frames) < 120:
        sys.exit(f"Only {len(all_frames)} frames. Use at least 120 for the full turn.")
    change = np.array([np.abs(b - a).mean() for a, b in zip(all_frames, all_frames[1:])])
    if change.max() < 0.02:
        sys.exit("Nothing turns in this video.")
    n, jumps = len(change), []
    for i in range(n):
        near = np.median(np.r_[change[max(0, i - 6):i], change[i + 1:i + 7]])
        ratio = change[i] / max(near, 0.05)
        if ratio > LIMIT:
            jumps.append((round(360 * (i + 0.5) / n), ratio))
    for angle, ratio in jumps:
        print(f"JUMP at about {angle} degrees: {ratio:.2f} times the change around it")
    if jumps:
        sys.exit("NOT DONE. The turn has to be smooth. Find what swaps at these angles and make it one shape with one paint.")
    print("No sudden jumps. Now watch the whole turn for doubled lines and parts that slowly change shape.")


if __name__ == "__main__":
    main()
