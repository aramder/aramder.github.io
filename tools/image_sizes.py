"""List the pixel size of every picture under images/ in _data/image_sizes.json.

_includes/sized-images.html puts these sizes in the pages, so the browser reserves
each picture's space before it loads. Run this after adding or resizing pictures:

    python tools/image_sizes.py

A picture missing from the list still shows; it just gets no reserved space.
Needs Pillow (pip install pillow).
"""
import json
import subprocess
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
TYPES = {".jpg", ".jpeg", ".png", ".gif", ".webp"}

sizes = {}
# Only files that are in git or about to be: ignored local files stay out of the list.
listed = subprocess.check_output(
    ["git", "ls-files", "-z", "--cached", "--others", "--exclude-standard", "images"], cwd=ROOT
).decode("utf-8")
for name in sorted(filter(None, listed.split("\0"))):
    path = ROOT / name
    if path.suffix.lower() not in TYPES or not path.exists():
        continue
    with Image.open(path) as img:
        width, height = img.size
        if img.getexif().get(274, 1) >= 5:  # stored on its side, shown upright
            width, height = height, width
    sizes["/" + path.relative_to(ROOT).as_posix()] = [width, height]

out = ROOT / "_data" / "image_sizes.json"
out.parent.mkdir(exist_ok=True)
lines = ",\n".join(f"  {json.dumps(k, ensure_ascii=False)}: {json.dumps(v)}" for k, v in sizes.items())
out.write_text("{\n" + lines + "\n}\n", encoding="utf-8", newline="\n")
print(f"{len(sizes)} pictures listed in {out.relative_to(ROOT).as_posix()}")
