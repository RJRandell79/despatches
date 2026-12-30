"""Private replay of local image matches. Coordinates are native pixels only."""
import hashlib
import json
import sys
from pathlib import Path

import cv2 as cv
import numpy as np
import pymupdf

cv.setNumThreads(1)
sift = cv.SIFT_create(nfeatures=12000, contrastThreshold=.015)


def features(data):
    image = cv.imdecode(np.frombuffer(data, np.uint8), cv.IMREAD_GRAYSCALE)
    return sift.detectAndCompute(cv.equalizeHist(image), None)


def compare(src, dst):
    p, a = src
    q, b = dst
    matches = cv.BFMatcher().knnMatch(a, b, k=2)
    # Keep the strongest ratio per destination, reserving alternating spatial cells.
    pairs = {}
    for m, n in sorted(matches, key=lambda mn: mn[0].distance / max(.01, mn[1].distance)):
        if m.distance < .75 * n.distance:
            pairs.setdefault(q[m.trainIdx].pt, p[m.queryIdx].pt)
    result = dict(matches=len(pairs))
    if not pairs:
        return result
    x, y = np.array(list(pairs.values())), np.array(list(pairs))
    test = (np.floor(x / 128).sum(axis=1) % 2 == 1)
    result.update(checks=int(test.sum()))
    if min(test.sum(), (~test).sum()) < 4:
        return result
    for name, solve in [('similarity', cv.estimateAffinePartial2D), ('affine', cv.estimateAffine2D)]:
        mat, mask = solve(x[~test], y[~test], ransacReprojThreshold=5)
        if mat is None or mask.sum() < 6:
            continue
        delta = x[test] @ mat[:, :2].T + mat[:, 2] - y[test]
        d = np.linalg.norm(delta, axis=1)
        result[name] = dict(matrix=mat.round(7).tolist(), fitInliers=int(mask.sum()),
                            medianPx=round(float(np.median(d)), 2),
                            rmsPx=round(float(np.sqrt(np.mean(d**2))), 2),
                            within5px=int((d <= 5).sum()))
    return result


pdf, webp = map(Path, sys.argv[1:3])
assert hashlib.sha256(pdf.read_bytes()).hexdigest() == "0ff3c7602541462ea1e003d28ad16e19a9d4b283a073a9f370c20685c1a5411e"
assert hashlib.sha256(webp.read_bytes()).hexdigest() == "d0951381417502232331d95d1cf04495809d99f0b9304ce349cc2a0338ae4915"
target = features(webp.read_bytes())
results = {}
objects = [(52,241), (53,244), (54,247), (55,250), (58,259), (68,292)]
if sys.argv[3:] == ["--drainage"]:
    objects = [(51,240), (59,262), (63,273), (100,409), (145,555), (146,558)]
if sys.argv[3:] == ["--stonets"]:
    objects = [(49,232), (61,266), (81,343), (83,347), (87,357)]
if sys.argv[3:] == ["--knyazkovo"]:
    objects = [(69,295)]
if sys.argv[3:] == ["--central"]:
    objects = [(74,312), (78,330), (92,378), (94,388), (95,391)]
if sys.argv[3:] == ["--south"]:
    objects = [(66,284), (67,289), (70,298), (73,309), (75,315), (80,340), (97,399), (99,404)]
if sys.argv[3:] == ["--northeast"]:
    objects = [(65,281), (71,301), (72,306), (86,350), (90,372), (91,375), (96,394)]
with pymupdf.open(pdf) as doc:
    for fig, obj in objects:
        item = doc.extract_image(obj)
        assert item['ext'] == 'jpeg'
        results[fig] = dict(xref=obj, width=item['width'], height=item['height'],
                            **compare(features(item['image']), target))
print(json.dumps(results, indent=2))
