# Central review checks

Run on 22 December 2026 in Chromium on Linux. Baseline 12f0b87 was checked before changing the inputs. Python 3.12, pyproj 3.8.0, Shapely 2.2.0, PyMuPDF 1.26.6, OpenCV headless 5.1.0.95, SciPy 1.17.0, Pillow 13.0.0 and NumPy 2.3.5 were used. The old private build reproduced the saved Knyazkovo atlas byte for byte.

| Check | Result |
|---|---|
| Research register | 43 maps, 52 gazetteer entries, 15 Toll measurements, 62 field records, 137 sources, 207 people and 161 formations. Unchanged. |
| Existing geography and atlas | 33 settlement candidates, 37 D picks, 15 alignment observations, eight models, six common checkpoints. The additional four registrations replayed byte for byte. |
| Reconstruction | 1,361 recorded vertex entries including repeated nodes and warning corners. 155 unique observations. Source links, pixel bounds, projection round trips under 1 mm, study bounds, valid simple geometry, expected drainage joins, explicit road limits, shared road vertices and all ten water or gully intersections passed. No building mark intersected a road or water axis. No overlapping mapped land patches. |
| Browser | Checkout and both exports passed at 1380 × 860 and 393 × 852. Touch input, two-contact pinch, linked panning, layers, opacity, search, selection, measurement, four modes, workbench, no web requests. Separate workbench suite passed with the WebP. |
| Performance sample | Public standalone, 40 alternating pan steps at five-frame intervals, first five callbacks excluded. Desktop DPR 1 averaged 53.7 callbacks/s, median interval 16.7 ms, 95th percentile 33.3 ms. Phone-sized DPR 2 averaged 58.3, median 16.7 ms, 95th percentile 16.8 ms. Timing varies with host load. No hardware, Safari, memory ceiling or sustained frame-rate claim. |

These checks establish consistency. They cannot establish historical accuracy, an exact bank, or the correctness of a sign interpretation.

```sh
python3 -B research/check.py
for name in toll compare raevsky survey pressat pressat-editions pressat-area pressat-network geodetic targets drainage settlements stonets knyazkovo reconstruct
do
  python3 -B research/geography/"$name".py || exit 1
done
python3 -B atlas/build.py
node --check atlas/atlas.js
node --check atlas/landscape.js
node --check atlas/survey.js
python3 -B atlas/test_atlas.py
ATLAS_TIMING=1 python3 -B atlas/test_landscape.py
```

Set CHROMIUM to a local executable if needed. Pass the WebP to test_atlas.py to test loading. Pass a standalone HTML output to test_landscape.py to repeat against that export. See [plate replay](methodology.md) and [modern grid replay](modern.md).
