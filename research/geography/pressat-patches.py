"""Optional private-source replay. Only correlation measurements leave memory."""
import csv
import hashlib
import sys
from pathlib import Path

import numpy as np
import pymupdf
from PIL import Image
from scipy import ndimage, signal

# PDF object, approximate zoom, translation in clockwise view, patch radius,
# search radius and centres on the unmodified figure. Last four kept out.
windows = {
    44: (207, 1.65, 20, 9, 39, 35,
         [(390,735),(263,485),(206,166),(656,654),(597,208),(713,407),(493,232),
          (463,648),(331,321),(460,459),(274,582)]),
    46: (213, .59, 469, 455, 36, 34,
         [(185,500),(684,110),(606,600),(284,794),(879,874),(333,354),(822,401),(214,211),
          (520,175),(855,180),(660,756),(420,320)]),
    47: (218, 1.63, -4, 0, 35, 18,
         [(171,390),(396,414),(677,242),(868,256),(352,606),(726,626),(653,87),(162,577),
          (268,478),(475,374),(592,317),(218,782)]),
    146: (558, .64, 572, 391, 41, 35,
          [(483,160),(526,440),(255,227),(753,111),(181,125),(119,417),
           (142,268),(637,227),(393,330),(672,336)])
}


def texture(a):
    band = ndimage.gaussian_filter(a,.85) - ndimage.gaussian_filter(a,4)
    return np.clip(band / np.sqrt(ndimage.gaussian_filter(band**2,6)+5), -2, 2)


def measure(pdf, webp):
    target = texture(np.rot90(np.asarray(Image.open(webp).convert("L"), float), -1))
    writer = csv.writer(sys.stdout, lineterminator="\n")
    writer.writerow("figure role x y webpX webpY correlation".split())
    for fig, (xref, scale, dx, dy, r, k, points) in windows.items():
        pix = pymupdf.Pixmap(pdf, xref)
        a = np.asarray(Image.frombytes("RGB", (pix.width,pix.height), pix.samples).convert("L"), float)
        if fig == 44:
            a = np.rot90(a, -1)
        src = texture(ndimage.zoom(a, scale))
        for index, (x,y) in enumerate(points):
            u,v = (913-y,x) if fig == 44 else (x,y)
            i,j = round(u*scale), round(v*scale)
            l,m = i+dx,j+dy
            patch = src[j-r:j+r,i-r:i+r]
            area = target[m-r-k:m+r+k,l-r-k:l+r+k]
            energy = signal.correlate(area**2, np.ones_like(patch), "valid")
            scores = signal.correlate(area,patch,"valid") / np.sqrt(energy*(patch**2).sum())
            b,c = np.unravel_index(scores.argmax(), scores.shape)
            assert 0 < b < 2*k and 0 < c < 2*k
            role = "fit" if index < len(points)-4 else "check"
            writer.writerow([fig,role,x,y,m+b-k,1536-(l+c-k),round(scores[b,c],3)])


if __name__ == "__main__":
    pdf, webp = map(Path, sys.argv[1:])
    for file, digest in [(pdf,"0ff3c7602541462ea1e003d28ad16e19a9d4b283a073a9f370c20685c1a5411e"),(webp,"d0951381417502232331d95d1cf04495809d99f0b9304ce349cc2a0338ae4915")]:
        if hashlib.sha256(file.read_bytes()).hexdigest() != digest:
            raise SystemExit("Unexpected reproduction")
    with pymupdf.open(pdf) as doc:
        measure(doc, webp)
