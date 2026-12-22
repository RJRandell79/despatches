"""Build a small modern DSM comparison in the same AEQD grid as the vectors."""

import argparse
from hashlib import sha256
import io
from pathlib import Path
import sys

import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter, map_coordinates

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from pressat import DATA, LOCAL

parser = argparse.ArgumentParser()
parser.add_argument("tile", type=Path)
parser.add_argument("--write", action="store_true")
args = parser.parse_args()
assert (
    sha256(args.tile.read_bytes()).hexdigest()
    == "a2ee39667c757bebfb24bee5409e7ca438f1e88c77afe5b130d595ed22be9cc1"
)
tile = Image.open(args.tile)
assert tile.size == (2400, 3600) and tile.tag_v2[33922][3:5] == (35, 56)
# PixelIsPoint. Sample centres in a 10.5 km square, x [-4800,5700], y [-5400,5100].
x, y = np.meshgrid(np.arange(-4785, 5700, 30), np.arange(5085, -5400, -30))
lon, lat = LOCAL(x, y, inverse=True)
assert 35 < lon.min() < lon.max() < 36 and 55 < lat.min() < lat.max() < 56
z = map_coordinates(np.array(tile), [(56 - lat) * 3600, (lon - 35) * 2400], order=1)
assert np.isfinite(z).all() and 0 < z.min() < z.max() < 500
# Signed light from NW. Contrast enhancement is purely illustrative.
dy, dx = np.gradient(gaussian_filter(z, 0.8), 30)
light = np.clip(128 + 670 * (dx + dy), 0, 255).astype(np.uint8)
buf = io.BytesIO()
Image.fromarray(light).save(buf, format="PNG")
dest = DATA / "geography/modern-shade.png"
if args.write:
    dest.write_bytes(buf.getvalue())
assert dest.read_bytes() == buf.getvalue()
print(
    "Verified modern DSM intensity grid",
    light.shape,
    round(float(z.min()), 1),
    round(float(z.max()), 1),
)
