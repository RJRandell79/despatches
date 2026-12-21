"""Test the Toll sheet against provisional references. No historical coordinates exported."""
import csv
import json
from cmath import phase
from math import cos, degrees, radians, sqrt
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / 'data'


def read(name):
    with (DATA / name).open(encoding='utf-8', newline='') as source:
        return {row['id']: row for row in csv.DictReader(source)}


def local(row):
    # Spherical approximation in metres relative to 35.8 E, 55.51 N.
    east = radians(float(row['longitude']) - 35.8) * cos(radians(55.51))
    north = radians(float(row['latitude']) - 55.51)
    return 6371000 * complex(east, north)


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


def main():
    places = read('gazetteer.csv')
    target = {k: local(v) for k, v in places.items() if v['longitude']}
    picks = read('toll-picks.csv')
    pixels = {k: complex(int(v['x']), -int(v['y'])) for k, v in picks.items()}
    anchors = [k for k, v in picks.items() if v['role'] == 'fit']
    checks = [k for k, v in picks.items() if v['role'] == 'check']

    def solve(keys):
        return fit([(pixels[k], target[picks[k]['reference']]) for k in keys])

    def differences(a, b):
        return {k: a*pixels[k] + b - target[v['reference']]
                for k, v in picks.items() if v['reference']}

    def summary(errors, keys):
        distances = [abs(errors[k]) for k in keys]
        rms = sqrt(sum(d*d for d in distances) / len(keys))
        return f'RMS {rms:.0f} m, max {max(distances):.0f} m'

    a, b = solve(anchors)
    print(f'{abs(a):.3f} m/px, rotation {degrees(phase(a)):.2f} degrees')
    print(f'a = {a:.6f}, b = {b:.3f}')
    errors = differences(a, b)
    print('Toll minus modern reference (metres)')
    for k, d in errors.items():
        print(f'{k} {picks[k]["role"]:6} E {d.real:5.0f} N {d.imag:5.0f} distance {abs(d):5.0f}')
    print('Fit', summary(errors, anchors))
    print('Checks', summary(errors, checks))
    project = affine([(pixels[k], target[picks[k]['reference']]) for k in anchors])
    other = {k: project(pixels[k]) - target[picks[k]['reference']] for k in anchors + checks}
    print('Affine fit', summary(other, anchors))
    print('Affine checks', summary(other, checks))
    for k in checks:
        print(k, f'affine distance {abs(other[k]):.0f} m')
    for omitted in anchors:
        trial = solve([k for k in anchors if k != omitted])
        print(f'Checks without {omitted}', summary(differences(*trial), checks))
    for u, v in [('P11','P13'), ('P14','P15')]:
        print(u, v, f'{abs(a*(pixels[u]-pixels[v])):.0f} m on fitted sheet')
    for u, v in [('G03','G44'), ('G36','G37'), ('G06','G24'), ('G29','G31'),
                 ('G01','G42'), ('G02','G01'), ('G04','G46')]:
        print(u, v, f'{abs(target[u]-target[v]):.0f} m between modern points')

    layer = json.loads((DATA / 'locations.geojson').read_text(encoding='utf-8'))
    published = {}
    for row in layer['features']:
        lon, lat = row['geometry']['coordinates']
        published[row['id']] = local(dict(longitude=lon, latitude=lat))
    for key, ref in [('G05', 'REF-UT'), ('G08', 'REF-FO'), ('G22', 'REF-RA'),
                     ('G24', 'REF-SH'), ('G23', 'REF-FN')]:
        print(key, ref, f'{abs(target[key]-published[ref]):.0f} m between sources')
    variant = dict(target, G05=published['REF-UT'])
    c, d = fit([(pixels[k], variant[picks[k]['reference']]) for k in anchors])
    print('Checks with REF-UT', summary(differences(c, d), checks))


if __name__ == '__main__':
    main()
