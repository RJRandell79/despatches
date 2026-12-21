# Borodino survey marks and surviving terrain

**Milestone 2.1 · U022 · review plate.** Keep the [original French alignment](pressat.md) as the reproducible starting point. The scale inferred from 127 km² deserves a second layer for comparison. Six old village proxies cannot choose between that layer's two versions. Neither fixes a crossing, a gun platform or a route.

![Three trial ties and six unchanged checks, with enlargements at Gorki and Utitsa](pressat-network.svg)

## What changed

SRC-NOTE-007 and the [published network](pressat-controls.md) prompted a direct measurement of the overlap between reconstructions, physical marks and surviving landforms. The source is Paramanova and Alexandrovskii, SRC-MAP-FR-001, Russian printed pages unless specified. The post-battle drawing supplies a common landscape hypothesis for 5–7 September Gregorian. These tests date no condition or event.

**Toll is reserved for troop placements only.** No Toll pixels, references, geometry, scale or inferred topology enter either French script. The earlier comparison remains in history at 98ce044 and the standalone Toll experiment remains reproducible. The shared maths moved to [registration.py](registration.py). No gazetteer coordinates or historic FR picks changed.

## Do the marks coincide on the sheet?

[23 readings](../data/pressat-network-sample.csv) include the original 14 plus nine labelled additions. Transfer each diagram to the 1373 × 1536 WebP independently. Fit a direct similarity on matching image texture and reserve four windows per figure. The affine comparison changes check RMS by at most 0.13 WebP pixel. Retain the simpler model for every transfer.

| PA figure | Fit windows | Fit RMS px | Check RMS px | Check maximum px | Check RMS at 8.897 m/px |
|---|---:|---:|---:|---:|---:|
| 44 · proposed traverses | 7 | 2.62 | 3.07 | 3.71 | 27 m |
| 46 · proposed rays | 8 | 1.73 | 2.42 | 3.52 | 22 m |
| 47 · puncture diagram | 8 | 2.85 | 4.36 | 6.92 | 39 m |
| 146 · modern registration | 6 | 1.66 | 0.89 | 1.45 | 8 m |

These are drawing comparisons. The metre equivalents are useful for judging symbol separation only. Windows may share texture, their search scales were explored on the same reproductions and the sample is small. Checks were omitted from the solves. They are not blind replications. All four diagrams share a cartographic ancestor. Fig. 47 records marks the authors inspected with magnification (pp. 78–79). Later handling could explain some. We did not inspect the physical sheet or obtain the 600 dpi master.

- **Gorki.** PA46-4 is 3.82 WebP pixels from PA47-4 and 28.08 from PA47-5. The western puncture is consistent with the proposed ray junction. The registration node PA146-3 is 0.98 px away from PA46-4. PA44-4 is 18.56 px away, so retain a separate reference. None identifies an instrument at R11. Page 134 refers to the hill. G26 groups two works and G36 is a later monument.
- **Hollow north of Gorki.** The blue depression in fig. 146 transfers within 1.55 px of GH, the round feature picked directly above the road. Fig. 147 compares its position with a modern tree-ringed hollow. GH lies about 211 m north of the ray junction on this trial grid. It is the best next ground check. Obtain a georeferenced bare-earth rim and define the centre from it. The satellite panel has no usable coordinate grid. Leave the world fix empty.
- **Utitsa.** PA p. 89 fig. 54 shows two summits. West and east punctures PA47-6/7 fall 2.32 and 3.15 px from the respective pale crowns UW and UE. Both separations are smaller than the fig. 47 check RMS. This supports the pairing on paper. The modern G31 entry does not distinguish summits. Treat the midpoint as one hypothetical tie. Never count the two marks as independent modern matches.
- **Borodino.** PA46-5 is 13.88 px from FR01 and 15.12 from the northern red alternative. PA44-5 is 33.56 px from FR01. The fold, ambiguous symbol and different targets matter. Keep all three candidates separate. The green mark's low fit error in one stress test cannot establish a church identity.
- **Other ground.** Keep the p. 186 boundary banks near Yelnya, Shevardino and Psarevo pending surveyed corners. The latter two sectors already supply checks. Do not snap the Yelnya ray to G21 village, a moving channel to a modern bank or bridge, or G10b/G34 to an unverified historical dam.

## Ground experiment

Start from the [landmark picks](../data/pressat-landmarks.csv). The three hypotheses are the Borodino ray at church G02, the square at Staroye Selo at G45, and the Utitsa puncture midpoint at G31. All three locations are **possible**, with unknown survey precision. Staroye Selo is labelled Novoe by the Moskva, distinct from FR09 and the Staroe label at Ilinskoe (English §§6.3–6.4 and fig. 53). SRC-GEO-029 lists a 1788–90 church about 6 m from G45. That supports a site candidate, with no guarantee of symbol centre or accurate river geometry. The triangle is narrow and poorly covers the west. The south and north ties dominate rotation.

All rows use the same six FR05–10 checks. Distances are radial metres, fitted minus reference. The firstArea row reuses FR01–04 at fixed scale.

| Trial | m/px | Fit RMS | Check RMS | Check maximum |
|---|---:|---:|---:|---:|
| Original, four controls | 9.018 | 84.57 | 279.50 | 491.02 |
| Ray, square and puncture pair | 9.205 | 141.17 | 290.65 | 479.57 |
| FR01, square and drawn crest midpoint | 9.263 | 133.70 | 307.01 | 500.01 |
| Original controls, firstArea | 8.897 | 91.26 | 268.51 | 475.11 |
| Ray, square and puncture pair, area (plate) | 8.897 | 184.46 | 238.85 | 370.26 |
| FR01, square and drawn midpoint, terrainArea | 8.897 | 193.72 | 236.89 | 362.19 |
| Ray, square and puncture pair, Yelnya scale | 8.547 | 290.42 | 242.75 | 275.60 |

The [whole-sheet area](pressat-controls.md) gives 8.897 m/px if the outline covers the same 127 km². A separate sensitivity test reads the longer fig. 47 ray as 30 cm at 1:14,400 (4,320 m), divided by the transferred separation PA47-8 to PA47-3. This is a diagram annotation, not a field baseline. Its large tie error warns against extrapolating one local scale.

The plate reduces the baseline RMS by 40.65 m, with smaller errors at Fomkino, Shevardino and Bezzubovo and larger errors at Semyonovskoye, Novoye and Psarevo. Shevardino still misses by 42 m west and 368 m south. With the area fixed, drawn and puncture trials differ by only 1.96 m RMS. The six checks have now been examined repeatedly. Do not infer a general improvement from the best score. Free-scale western and eastern crest alternatives yield 319.64 and 300.50 m RMS respectively. Fitting two church candidates exactly gives 527.38 m on checks. No local warp is justified.

**Eastern strip D** provides a useful counterexample. English §6.4 questions surveying at Kriushino. The [excluded symbol](../data/pressat-edge.csv) falls only 82 m from the catalogue location of the lost church (SRC-GEO-028) under the area model. Neither the point's provenance nor the surrounding channel is secure. Keep it out of every fit and score. Retain all [six damage warnings](pressat.md), with no corrections to fragment angles.

## Replay

From the project root with Python 3 and pyproj (tested 3.7.1), run the following checks. No private inputs are required.

```sh
python3 research/check.py
for name in toll compare raevsky survey pressat pressat-editions pressat-area pressat-network; do
  python3 -B research/geography/$name.py || exit 1
done
```

[Patch observations](../data/pressat-patches.csv) give native edge pixels, right and down from top left. For optional independent extraction use NumPy 2.3.5, SciPy 1.17.0, Pillow 13.0.0 and PyMuPDF 1.26.6. Supply the [Russian PDF](pressat-russian.md) and original WebP outside the repository. The script checks both hashes.

```sh
python3 research/geography/pressat-patches.py "$RUSSIAN_PDF" "$WEBP" > /tmp/patches.csv
diff -u research/data/pressat-patches.csv /tmp/patches.csv
```

The [extractor](pressat-patches.py) rotates working arrays clockwise for the WebP and fig. 44. For native edge (x,y) the view is (height−y,x). It resamples each diagram at the listed approximate scale, subtracts Gaussian smooths, normalises local contrast, then finds the maximum normalised dot product in the stated search box. Returned WebP centres undo rotation. The low 0.328 peak at the Borodino fold is a retained check. No figure mark, modern point or check residual drives a local correction.

[Replay code](pressat-network.py) writes the [matrices, vectors and alternatives](../data/pressat-network.json) and SVG with `--write`. Image output is origin + x·dx + y·dy in (WebP x, negative y). Vectors follow CSV order within role. webpXY uses positive down. For ground models z = x − iy and E + iN = az + b on the [local WGS84 grid](pressat.md). Fixed scales retain the fitted angle and recalculate translation from centroids. Invert by subtracting b and dividing by a. Stats are count, RMS and maximum. Ground vectors are east, north and distance in metres. Extra decimals support replay only.

**Review gate.** For 2.2 keep the first fit and this plate separately switchable with residuals and masks. First seek independent coordinates for the Gorki hollow, both Utitsa crowns, Yelnya bank intersections and an additional western ravine junction. Reserve new terrain checks before any refit. No digitisation or atlas implementation in this pass.

Validation on 21 December 2026 passed the register checks (121 sources, 43 maps, 52 gazetteer entries), all eight geography commands above and a byte-for-byte replay of all 45 image matches. The sample adds no settlements, crossing sites or reconstructed works.
