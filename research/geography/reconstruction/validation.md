# Atlas checks

## Northern and eastern extension · 30 December 2026

Reproduced the research, derived geometry, atlas build and checkout browser checks at 47ccc07 before editing. All seven registration experiments replayed byte for byte. Five are enabled in the private build. See the [audit and measurements](northeast.md) and [cumulative coverage](coverage.md).

| Check | Result |
|---|---|
| Research register and original workbench with WebP | Passed. 43 maps, 52 gazetteer entries, 137 sources, 15 Toll measurements. The eight transformations, 15 alignment observations and six common checkpoints are unchanged. |
| Reconstruction and public snapshot | Passed. 683 native records, 669 landscape features, 14 warnings and 37 distinct road crossing sites. Coordinates, topology, identity joins, shared river and road vertices, allowed open ends, crossing records and building exclusions checked. |
| New geographical checks | HY32, HY33, HY39 and RD27 meet their previous reaches. Both proposed shoals fall on the intended reach near their respective settlements. Each curtain touches its flank and the central sign. No duplicated settlement ID among the 25 envelopes. |
| Chromium checkout and both standalone exports | Passed at 1380 × 860 and touch-emulated 393 × 852. Includes the seven new views, the Maslovo, Bezzubovo and Tatarinovo captions, inspection of FT16, CR47, ST22 and CR50, pinch, measurement, synchronised comparison and return from alignment. |
| Source separation | No embedded WebP or JPEG in the public HTML. Private export has one WebP and 31 JPEGs. Confirmed that 90 and 91 are absent. Reviewed figure 96 beside the Maslovo works. Neither export nor the comparison image is in Git. |

For a repeatable sample set `ATLAS_TIMING=1` when running `atlas/test_landscape.py` with the public HTML as its argument. The 40-step overview pan on this Linux host in isolation gave 14.7 and 16.3 callbacks/s respectively, with median intervals of 66.6 and 50.1 ms and p95 around 133 ms. With competing browser runs, rates fell to 13.2 and 13.9. The overview can stutter. Profile the wide view before adding further coverage. No physical iPhone or Mobile Safari test was performed.

## Southern revisions · 27 December 2026

Reproduced the c5adfca data, build, research and landscape checks before editing. The two figure 53 runs add 23 vertices. The compiler now checks 414 observations, 403 landscape features, 11 warnings and the same 25 road crossing sites. It tests the pentagon against the northern kame, both villages and both B works. It also checks for a single marsh southwest of Utitsa.

The research register, reconstruction, atlas build and original WebP workbench checks passed. Checkout, public HTML and private HTML passed in Chromium at 1380 × 860 and touch-emulated 393 × 852. The browser tests tap the painted text for A, the village, both B works and WA06 and check the inspector IDs. The overview test repeats A and WA06. The private comparison with fig. 53 was also reviewed visually. The public export contains no WebP or regional plates.

One 40-step public pan sample on this host averaged 23.7 and 26.5 callbacks/s with median intervals of 49.9 and 33.3 ms respectively. The older southern export also ran slower here than in December's first run (21.7 and 29.6 callbacks/s). Host load varied. These runs establish functionality only. Smoothness on a physical iPhone and Safari remains unverified.

## Southern review

The 0e60bb6 baseline was checked before extending the inputs. The full suite below passed on 22 December 2026. The 26 private plates include six new matches replayed byte for byte. The study now has 2,890 native vertex entries in 412 records. There are 25 distinct road crossing sites, including dry valley passages. The compiler tests paired bridge sites against both the Kolocha and their road connections, the Utitsa bridge and two Old Road settlement intersections, and the 162.4 m interval between the two existing crown picks. Roads and building signs avoid the mapped pool and marsh polygons.

Checkout, public export and private export passed both viewport sizes, including the new sector menu, French labels, K01, UW and private Fig. 70 comparison. The same 40-step public pan sample gave median intervals of 16.7 ms at both sizes and p95 of 33.4 / 33.3 ms respectively, about 46 / 52 callbacks per second. These are Linux Chromium tests, including a touch emulation at 393 × 852. No physical iPhone or Mobile Safari was tested.

## Original central pass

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
