"""Check catalogue dimensions, nominal sheet boundaries and local grid intervals."""
from math import atan2, cos, degrees, hypot, radians
import csv
from pathlib import Path

data = Path(__file__).resolve().parents[1] / 'data'
with (data / 'gazetteer.csv').open(encoding='utf8', newline='') as stream:
    places = {r['id']: (float(r['longitude']), float(r['latitude']))
              for r in csv.DictReader(stream) if r['latitude']}

# SRC-MAP-RU-008, 009 and 010. Neatline dimensions, excluding margins.
scale = 200 * 2.1336 / 0.0254
print('Nominal scale denominator', round(scale))
print('Nominal image dimensions (m)', *(round(m * scale) for m in (.46, .64)))
for key in ['G01', 'G06', 'G22', 'G23', 'G24', 'G07', 'G05']:
    lon, lat = places[key]
    assert 35.75 <= lon < 36 and 55+1/3 <= lat < 55+2/3
    side = 'Б' if lat >= 55.5 else 'Г'
    print(key, 'N-36-24-' + side, round(6371000*radians(lat-55.5)), 'm north of nominal seam')
lon, lat = places['G22']
x, y = places['G24']
east = 6371000*radians(x-lon)*cos(radians((y+lat)/2))
north = 6371000*radians(y-lat)
print('G22 to G24', round(hypot(east, north)), 'm', round(degrees(atan2(east,north)) % 360, 1), 'degrees')

# SRC-GEO-021 Appendix B at 144 dpi, 3168 by 2304, page origin upper left.
# Each pair spans several intervals between red crosses. Coordinates in pixels.
metres = 10 / (1614 - 1155)
upper = (1063, 721)
lower = (1055, 1130)
for name, start, end, count in [
        ('Upper row', upper, (1522, 721), 5),
        ('Upper column', upper, (1063, 904), 2),
        ('Lower row', lower, (1512, 1130), 5),
        ('Lower column', lower, (1055, 1313), 2),
        ('Eastern row', (2448, 457), (2814, 473), 4),
        ('Eastern column', (2448, 457), (2436, 732), 3)]:
    dx, dy = end[0]-start[0], end[1]-start[1]
    print(name, f'{hypot(dx,dy)*metres/count:.3f} m per interval, page angle {degrees(atan2(dy,dx)):.1f}°')
step = 2 / metres
def remainder(delta):
    return delta - step * round(delta / step)
offset = [remainder(b-a) for a, b in zip(upper, lower)]
print('Lower start to nearest upper lattice point', round(hypot(*offset)*metres, 2), 'm')
