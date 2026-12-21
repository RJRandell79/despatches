"""Image registration helpers shared by independent experiments."""
import csv
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / 'data'


def read(name):
    with (DATA / name).open(encoding='utf-8', newline='') as source:
        return {row['id']: row for row in csv.DictReader(source)}


def fit(pairs):
    """Least-squares direct similarity, allowing one scale, rotation and translation."""
    origin = sum(p for p, q in pairs) / len(pairs)
    centre = sum(q for p, q in pairs) / len(pairs)
    a = sum((p-origin).conjugate() * (q-centre) for p, q in pairs)
    a /= sum(abs(p-origin)**2 for p, q in pairs)
    return a, centre - a * origin


def affine(pairs):
    """Return a general linear map plus translation from centred pixel pairs."""
    centre = sum(z for z, q in pairs) / len(pairs)
    mean = sum(q for z, q in pairs) / len(pairs)
    rows = [(z.real-centre.real, z.imag-centre.imag, q-mean) for z, q in pairs]
    xx = sum(x*x for x, y, q in rows)
    yy = sum(y*y for x, y, q in rows)
    xy = sum(x*y for x, y, q in rows)
    xq = sum(x*q for x, y, q in rows)
    yq = sum(y*q for x, y, q in rows)
    det = xx*yy - xy*xy
    u = (yy*xq - xy*yq) / det
    v = (xx*yq - xy*xq) / det
    return lambda z: mean + u*(z-centre).real + v*(z-centre).imag
