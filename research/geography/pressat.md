# Borodino | First registration of the French survey

**Milestone 2.1 · U022 · diagnostic only.** The WebP places the Shevardino village proxy 126 m west and 474 m south of G06. Both the French and Toll trials put it too far south. Before moving any earthwork or shifting a sheet, recover the historical settlement extent. The two maps share a modern reference and may share the same mismatch.

![Native WebP fitted to a local grid, showing ten comparisons and six caution areas](pressat.svg)

[Survey points and 127 km² test](pressat-controls.md) · [Russian edition follow-up](pressat-russian.md) · [Full plot](pressat.svg) · [Source and date audit](pressat-sources.md) · [Raw observations](../data/pressat-picks.csv) · [Matrices and residuals](../data/pressat-results.json) · [Modern references](../data/gazetteer.csv)

## What the measurements support

All distances are in metres. RMS is the square root of the mean **squared radial distance**. Each cell gives RMS / maximum. Common checks are Fomkino, Shevardino and Semyonovskoye. Extended checks add Bezzubovo, Novoye and Psarevo. The extended set includes the common three.

| Sheet and model | Fit (4) | Common (3) | Extended (6) |
|---|---:|---:|---:|
| WebP similarity | 84.57 / 120.68 | 296.11 / 491.02 | 279.50 / 491.02 |
| WebP affine | 66.08 / 93.61 | 340.47 / 523.53 | 335.16 / 523.53 |
| Fig. 53 similarity | 84.40 / 121.28 | 304.00 / 505.45 | 296.17 / 505.45 |
| Fig. 53 affine | 67.23 / 95.65 | 337.11 / 520.79 | 346.34 / 520.79 |
| Toll 1 similarity | 159.14 / 185.25 | 363.20 / 549.45 | — |
| Toll 1 affine | 39.16 / 54.51 | 436.40 / 590.71 | — |

The original [Toll experiment](toll.md) still gives 161 / 362 m fit/check RMS and 39 / 436 m affine on its sphere. Here the same P01–07 were reprojected onto the ellipsoid. The lighter model wins on every check set. Four points give affine just two scalar residual degrees of freedom. No piecewise fit has enough independent checks. The samples cannot establish an accuracy radius for an arbitrary spot.

| WebP point | Role | East error | North error | Distance | Interpretation |
|---|---|---:|---:|---:|---|
| FR01 Borodino church | Fit | +90 | +81 | 121 | Building candidate on repaired paper |
| FR02 Gorki | Fit | −102 | −33 | 107 | Roadside strip spans the repair |
| FR03 Doronino | Fit | +25 | −6 | 26 | Settlement gap, southern leverage |
| FR04 Utitsa | Fit | −13 | −42 | 44 | No independent southern check |
| FR05 Fomkino | Check | −100 | −75 | 125 | Western extrapolation, REF-FO gives 192 m |
| FR06 Shevardino | Check | −126 | −474 | 491 | Largest miss, village separate from work |
| FR07 Semyonovskoye | Check | +71 | −36 | 80 | G46 differs from G04 by about 122 m |
| FR08 Bezzubovo | Check | −293 | −177 | 342 | North-west extrapolation |
| FR09 Novoye | Check | +146 | +189 | 239 | Opposite sign to FR08 |
| FR10 Psarevo | Check | +9 | +177 | 177 | Eastern extrapolation |

Only FR07 falls inside the four-control quadrilateral. Use the central sector to compare the order of villages and valleys. Even here the error exceeds the width of many individual features. The sparse north, eastern margin, western approach and ground south of Utitsa cannot support placement. No control establishes a bank, gun line, field of fire, sightline or path. A single G05 → REF-UT substitution (about 830 m between references) raises common RMS to **452 m**, reversing the apparent advantage over the original Toll baseline. Keep both references.

## Measurement protocol

FR01–04 repeat the church and three separated settlement proxies of P01–04 for comparability. FR05–07 repeat P05–07. FR08–10 were reserved for geographical spread before fitting. None enters the optimisation. All use SRC-NOTE-002 via the reference column. These are held out of fitting but share reference provenance. FR11–12 preserve observations only. Exclude relocated Valuevo and Tatarinovo, including from scores. Retain G03 over G44 for continuity with P02 and the near-Borodino relationship. Their 5.3 km conflict remains unresolved.

1. Use the files and hashes in the [audit](pressat-sources.md). Read original image axes right and down from the top-left edge, integer estimates in pixels with no half-pixel adjustment. Keep margins. A clockwise inspection view of the WebP maps native (x,y) to (1536−y,x). Reverse this for picks. Figure 53 coordinates use the full embedded image including the right key. Visual readings are approximate, especially where lettering obscures the mark.
2. Match blocks, ravines and roads in figs. 24–41 and 53. Treat the dark Borodino square as a candidate, distinct from the village centroid. The [church catalogue](https://sobory.ru/article/?object=00458) gives 35.818016 E, 55.527303 N, within 3 m of G02. The [parish history](https://borodino.cerkov.ru/) records wartime intervention and restoration. Neither establishes a common surveyed building centre (SRC-GEO-026–027).
3. Convert references to the local plane. Fit equal-weight least squares using [Toll's functions](toll.py). For z = x − iy, q = E + iN, WebP q ≈ (0.6238694564 − 8.9963655906i)z + 6298.367626 + 6438.837476i. Invert with z = (q−b)/a. The JSON stores rows multiplying **[x,y,1] on downward-positive axes**, including affine. Subtract reference from prediction. Decimal precision supports replication only.
4. Plot local metres at 0.055 SVG units per metre from (455,465), with N up. The outer frame is the transformed raster. Inner frame, key and warnings are approximate visual guides. No pixels are distributed. No derived historical coordinates enter the gazetteer.

## Repair tests

English pp. 4–5, 56–58, figs. 1 and 52 correspond to Russian fig. 100 for damage. Follow the prose on p. 58 where internal numbering differs. [Plot code](pressat_plot.py) stores broad review windows on the original grid. These are not surveyed tear polygons.

- **A · Semyonovskoye.** The lettering, track and rays from work 5 indicate a clockwise skew. FR07 alone cannot separate translation from rotation or settlement change. A sensitivity test rotates it −2°, 0°, +2° about the warning centre (783.5,705.5). Errors are 80.27, 79.53, 82.06 m. The pivot and angles are assumptions. Obtain corresponding pencil lines and track segments on both sides before correction.
- **B · Borodino, lower Gorki and Raevsky.** Fit only Doronino and Utitsa and compare the FR01–02 pair. Matching their midpoint would require +71 E, −102 N, then +1.34° counterclockwise and a 1.138 scale factor about that midpoint. This two-to-two comparison has no redundancy. Gorki may straddle the tear. The large scale discrepancy precludes interpreting the result as a rigid repair. Check the displaced road, Stonets crossing of the tear and two pencil lines against M24 and M43. The 1911 photograph already shows major damage (PA p. 142). Keep work 6 out.
- **C · Gryaz.** The reported 4–5 mm overlap towards Bezzubovo implies 57.6–72 m at nominal scale, about 6–8 WebP pixels. No matched Gryaz control or internal baseline. Direction in page space matters. No estimated rotation or correction. The adjacent legend also moved.
- **D–F.** Fig. 1 flags the added eastern strip, the erroneous Moskva course and a western edge patch. Do not extend the central fit using these. The separately mounted Ilyinskoe detail needs its own test.

## Study area and coordinates

[Proposed extent](../data/study-area.geojson) spans 35.63–36.06° E and 55.44–55.61° N, roughly 27.2 × 18.9 km. This planning rectangle includes all 43 populated gazetteer coordinate pairs, even competing ones. G19 Kolotsky and G20 Mozhaysk give approach and withdrawal context beyond both Smolensk road corridors. G21 Yelnya and G05 Utitsa anchor the south, G41 and the river in fig. 53 motivate space for the Moskva north of Novoye and Bezzubovo. The reservoir point is modern.

Fomkino, Valuevo, Shevardino, Doronino, Borodino, Gorki, Semyonovskoye, Tatarinovo and Psarevo have working references. Allow for Aleksinki between Valuevo and Borodino, Knyazkovo near its manor proxy, Maloye north of Novoye and Maslovo near the northern works by relative placement in fig. 53. Their exact limits remain open. G15 is not a substitute for Maloye. Coverage of historical courses and approaches remains to be checked. No extrapolated sheet is used to fill this rectangle.

- GeoJSON uses WGS84 longitude then latitude in decimal degrees. Use explicit x/y order. No height datum or recovered historical projection.
- Choose ellipsoidal azimuthal equidistant centred on 35.82 E, 55.52 N. East and north are metres, zero false offsets. The origin is a fixed rounded location, independent of village changes. Forward projection takes geodesic distance s and initial azimuth θ clockwise from north to (s sin θ, s cos θ). Inverse uses the direct geodesic at atan2(E,N), distance hypot(E,N).
- Compare EPSG:32636, transverse Mercator, central meridian 33° E, k₀ 0.9996, false easting 500 km and northing zero. Use PROJ forward and inverse via WGS84. Origin maps to (678025.032,6156271.584) m, grid convergence +2.3252°. The eastern 0.06° extends into nominal zone 37. Keep one continuous local grid. Sampled principal scale departures are about 0 to +1.35 ppm locally and −63.39 to +59.62 ppm for zone 36. Projection choice is a small part of the error.
- Proposed simulation plane (X,Y) = (E,−N), metres from the same origin. Inverse (E,N) = (X,−Y). No display zoom, rounding or movement rules. [Code](pressat.py) tests both projections at the four corners, origin and 43 references. All 48 round trips per projection were under 1 mm and the sign inversion exact.

## Reproduce from the repository root

Based on [foundation PR #1](https://github.com/RJRandell79/despatches/pull/1) at `786b3ff`, still open at review. Use Python 3.10+ and pyproj 3.7.1 for the new test. Existing scripts remain standard library. Use a virtual environment if needed.

```sh
python3 -m pip install pyproj==3.7.1
python3 research/check.py
for study in toll compare survey raevsky pressat; do
  python3 -B "research/geography/$study.py" || exit 1
done
```

Run `python3 -B research/geography/pressat.py --write` to rebuild JSON and SVG. Without that flag the script compares both outputs, checks IDs, role order, bounds, references, extent and conversions. Use normal Python with assertions enabled. To inspect a private raster locally, run `python3 -B research/geography/pressat.py --overlay /outside/repo/IMG_5901.webp`. Open the new pressat-private.svg beside the source in a browser. The hash is checked and existing output is never overwritten. Keep it private.

Initial validation at `270f5a5` passed for 39 catalogue rows, 52 gazetteer records, 15 Toll picks, 8 modern reference points, 117 sources and the existing military registers. M02 adds 24 image observations of 12 candidate sites, including two excluded sites. M03 is the only other fitted map family. The 62 field observations remain 19 K, 6 T, 35 R and 2 F. No new crossing, settlement boundary or work reconstructed. Network, elevation and historical state checks await those datasets.

**Review gate.** For 2.2 show the source image only where authorised, with the control/check split, warning areas, uncertainty and source access visible at every zoom. Keep transformed points separate from historical features. Before tracing, secure independent terrain checks around each repair and outside the present hull, then compare held-out errors against this baseline.
