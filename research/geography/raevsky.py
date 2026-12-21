"""Local checks from published figures. All input values are in the repository."""
from pathlib import Path
import csv
import math

data = Path(__file__).resolve().parents[1] / 'data'
with (data / 'raevsky-sections.csv').open(encoding='utf-8', newline='') as stream:
    sections = list(csv.DictReader(stream))
for key in ('widthM', 'depthM'):
    values = [float(row[key]) for row in sections]
    print(key, min(values), 'to', max(values))
central = 50 + 23.5 + 16
print('Central ditch sum', central, 'm. Including known extensions at least', central + 54 + 25, 'm')
print('Fig. 6 model by element', [2, 3, 7, 6], 'total', 2+3+7+6)
print('Left face spacing model', round(50 / (3.2+4.2), 2), 'places')

# SRC-GEO-021, Appendix B, whole page at 144 dpi, width 3168 height 2304.
# Complex coordinates here retain the downward pixel y-axis.
scale = 10 / (1614 - 1155)
arrow = complex(392, 515) - complex(158, 827)
north = arrow / abs(arrow)
east = 1j * north
order = complex(2086, 1484)
tips = (complex(811, 1280), complex(642, 1540))
centre = sum(tips) / 2
print('North clockwise from page up', round(math.degrees(math.atan2(north.real, -north.imag)), 1))
for name, start in [('Upper arrow tip', tips[0]), ('Lower arrow tip', tips[1]),
                    ('Tip midpoint', centre), ('Ball symbol', complex(590, 1187)),
                    ('Horse callout', complex(621, 1137))]:
    delta = (order - start) * scale
    e = (delta * east.conjugate()).real
    n = (delta * north.conjugate()).real
    print(f'{name} to insignia symbol: {abs(delta):.1f} m, E {e:.1f} N {n:.1f}')
