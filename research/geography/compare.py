"""Measure modern reference points and two published dimensional models."""
import json
from math import cos, radians, sqrt
from pathlib import Path

data = Path(__file__).resolve().parents[1] / 'data'
points = {row['id']: row['geometry']['coordinates']
          for row in json.loads((data / 'locations.geojson').read_text())['features']}
lon0, lat0 = points['REF-FN']


def offset(lon, lat):
    # Spherical equirectangular approximation for this small area only.
    return complex(radians(lon - lon0) * cos(radians(lat0)), radians(lat - lat0)) * 6371000


xy = {key: offset(*point) for key, point in points.items()}
for key, v in xy.items():
    print(f'{key}  {v.real:6.0f} east  {v.imag:6.0f} north (m)')
south, rear = xy['REF-FS'], xy['REF-FC']
# Rotate to the north-to-south axis, with east of the line positive.
local = rear * south.conjugate() / abs(south)
print(f'Front pair {abs(south):.1f} m, rear {local.real:.1f} m along, {local.imag:.1f} m across')
for label, lat, lon, ref in [('Shevardino', 55.499236, 35.796789, 'REF-SH'),
                             ('Flèches', 55.505204, 35.827913, 'REF-FN'),
                             ('Great Redoubt', 55.519197, 35.826992, 'REF-RA')]:
    print(f'{label} note to {ref} {abs(offset(lon, lat) - xy[ref]):.1f} m')
for label, a, b, angle in [('Faces', 72, 72, 100), ('Central ditch', 50, 23.5, 145)]:
    chord = sqrt(a*a + b*b - 2*a*b*cos(radians(angle)))
    print(f'{label} end-to-end {chord:.1f} m')
