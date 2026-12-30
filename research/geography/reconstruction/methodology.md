# From paper to geographical features

The primary witness is M02, RGVIA 846/16/3803 sheet 1, interpreted with SRC-MAP-FR-001. See [source and edition audit](../pressat-sources.md). Russian printed figures and pages are used throughout unless expressly marked English. The English selection by Phillips and Wesevich supplies cross-checks. Reproductions of this survey are a single evidence family.

## Reading and replay

Inspect the full WebP, English fig. 53 (4000 × 2658, object 288) and the Russian regional JPEGs at native resolution. Manually follow the centre of the ink or wash on each registered plate, changing plates where the first crop runs out. Use the detailed comparison view for checking turns, junctions, the orchard, road fork, church and fieldwork strokes. A hand trace is a reading. It can be disputed independently of the survey. Red rays, modern arrows, labels and an enlarged inset in fig. 51 are excluded. The 600 dpi research scan described by the authors was not supplied.

- Each line of central.jsonl, south.jsonl or northeast.jsonl has a stable observation ID and ordered runs of [figure, vertices]. Each vertex is [x, y] in native pixels of that embedded object, or the original WebP for M02. Do not rotate a figure before reading. Join runs in order. A change of plate can include an interpreted short link. Preserve shared vertex pairs on both lines at junctions. Polygon closure and winding are handled during export.
- Each sector CSV keys the interpretation to O- plus the feature ID. Evidence joins the old field, settlement and water registers, drainage readings and alignment picks. The joins give context. In particular a D reading does not imply an accepted ground control. The five initial disputed records are HY05, HY07, HY13, CR05 and FT06. The dispute on FT06 concerns the footprint of the work.
- Trace means direct visual transcription at the available resolution. Composite joins several plate readings. Interpolation bridges a damaged section. Interpretation marks approximate limits, ambiguous symbols, or correspondence to named features. Estimate denotes an inspection window. These are whole-feature judgements. Exact breaks under folds are unknown.
- The compiler applies [reference v0.1](reference-v0.1.md), checks the local geometry and converts each vertex to WGS84. Unknown distances and dates are null. Confidence describes each assertion separately. Date and condition refer to the battle period. Red, hollow and black sign readings are post-battle observations. The optional browser snapshot is rebuilt from the checked GeoJSON.
- Warning polygons use the six inherited comparison windows and coarse extensions to inspect the fold, the adjacent legend and other interruptions. They cannot define exact fragment membership. Selection reports any overlap, even if only a small part of a long line enters the window.

## Plate selection

| Russian figures | Purpose and checks |
|---|---|
| 51, 52, 55, 59 | Channels, lower village, banks, dry floor, plateau, works and gully forks. Fig. 51 main panel only. Compare 63 for direction. |
| 64–71 | Wash, woodland pattern and planting. Compare English pp. 19–26. A blank patch cannot establish arable use. Figs. 68–69 concern specific settings. |
| 74, p. 111 | Central route interpretation. Compare uncoloured strokes and English figs. 24 and 26, pp. 27–29. The editorial red route network is not an independent survey. |
| 78, p. 115 | Borodino interpretation, English fig. 30. Only four held-out matches and no accepted solution. Positions taken from 59 and 94. |
| 92–95, pp. 130–134 | Inspect 55 against 92–93 and 59 against 94–95. A plan sign is not a measured ditch profile. |
| 100, pp. 140–142 | Paper condition. Compare English fig. 52, pp. 56–58. |

The [new private matching experiment](../../data/pressat-central.json) reuses the existing spatial hold-out. Held-out matches within five M02 pixels and median residuals were 222/233 and 0.32 px for fig. 74, 69/83 and 0.34 for 92, 61/68 and 0.35 for 94, 80/84 and 0.27 for 95. False matches remain in the totals. Four accepted plates bring the private build from 16 to 20. The [southern extension](south.md) adds six more to reach 26. The [northern and eastern pass](northeast.md#registration-audit) adds five to reach 31. None changes the eight models.

## Reproduce

Run from the repository root, without Python optimisation. Use Python 3.10+, pyproj and Shapely 2. Private matching also requires PyMuPDF, NumPy and OpenCV. Paths below refer to files outside the checkout.

```sh
python3 -B research/geography/pressat-regions.py "$RUSSIAN_PDF" "$WEBP" --central > ../central-check.json
diff -u research/data/pressat-central.json ../central-check.json
python3 -B research/geography/pressat-regions.py "$RUSSIAN_PDF" "$WEBP" --south > ../south-check.json
diff -u research/data/pressat-south.json ../south-check.json
python3 -B research/geography/pressat-regions.py "$RUSSIAN_PDF" "$WEBP" --northeast > ../northeast-check.json
diff -u research/data/pressat-northeast.json ../northeast-check.json
python3 -B research/geography/reconstruct.py --write
python3 -B atlas/build.py --write
```

Omit the first six commands to use the registered matrices without private sources. Omit both write flags to check generated files. Hand observations are the digitisation input. The scripts reproduce the transfers and derived products, not the operator's interpretation.

The renderer composites five secondary woodland washes on a single 8 m display grid. A separable triangular filter softens the joins over eight cells on each side. Seeded sampling scatters whole crowns across the margins. Timber symbols remain clipped to their stands. The renderer draws timber and cuttings with sharp edges above the wash. Selection and area calculations use the unfiltered vectors. Tree counts and hatch length have no historical meaning. Gentle rounding of joins excludes shared vertices. Bank width, road width, point symbols and labels are scaled for reading. The metric vectors remain unchanged.
