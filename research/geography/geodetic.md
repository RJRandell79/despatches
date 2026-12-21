# Modern geodetic control at Borodino

**Milestone 2.1B · 21 December 2026 · U022.** Retain the previous alignments. The wooded hollow north of Gorki offers a useful local check. Adding its approximate centre to the terrain trial changes the six-village RMS by only +0.30 m. Keep both Utitsa summit fixes and all three boundary-bank fixes empty. No evidence here warrants moving historical geometry.

![Gorki boundaries, residuals at the hollow, Utitsa relief samples and six-check comparison](geodetic.svg)

[Review plate](geodetic.svg) · [Results](../data/geodetic.json) · [Previous experiment](pressat-network.md) · [Source register](../bibliography.md#modern-geodetic-control--21-december-2026)

## What the modern coordinates identify

Two official orders yield **15 unique corners of three protected areas**. Repeated closing rows add no observations. The [register readings](../data/msk50.csv) preserve the order, printed lengths and native coordinates. The [GeoJSON](../data/msk50.geojson) is a derived modern context layer. Neither the polygons nor their centres are historical control points. Keep them outside the 5–7 September 1812 date layers. Toll remains reserved for deployments.

| ID | Order, PDF pp. 3–5 | Vertices | Grid area | Maximum edge discrepancy |
|---|---|---:|---:|---:|
| MG1 | [Gorki batteries, parcel I](https://mosreg.ru/download/document/1271312), SRC-GEO-030 | 7 | 363 m² | 0.298 m |
| MG2 | Same, parcel II | 4 | 287 m² | 0.159 m |
| MU1 | [Utitsa 1971 memorial signs](https://mosreg.ru/download/document/1271301), SRC-GEO-031 | 4 | 57 m² | 0.031 m |

Read the page 5 tables visually, check the return to point 1 against page 3, and compare the outlines with page 4. The Gorki text extraction misreads the first easting as 1272191.05. The page image, closing row and description give 1272791.05. The Gorki I segments 3–4 and 4–5 measure about 5.00 and 7.31 m against 5.3 and 7.6 m in the description. Preserve the discrepancy. Check the original project before cadastral use. The source provides numbered parcels. Assigning a precise fieldwork face or instrument station to a boundary vertex would exceed the evidence.

**Wider coverage.** The search reached the following records. It did not recover a complete battlefield survey or the authors' GIS.

| Witness | Use and outstanding issue |
|---|---|
| [17th Infantry Division monument](https://mosreg.ru/download/document/1283800), SRC-GEO-032 | Reviewed pp. 3–5. Separate four-corner parcel. Full numerical transcription deferred pending verification of the small scan. |
| [Borodino church](https://mosreg.ru/download/document/1282954), SRC-GEO-033 | Reviewed pp. 3–5. The enclosure includes grounds. Its centre would bias the building comparison. The regional viewer denied enlargement. Retain G02. |
| [Raevsky battery](https://mosreg.ru/download/document/1282951), SRC-GEO-034 | Reviewed pp. 3–5. Reserve for archaeological comparison with restored works. No historical perimeter inferred. |
| SRC-GEO-042–045 | Indexed orders for Old Smolensk road sections, First Grenadiers, Pavlovsky and Staroye Selo church. Catalogue extracts only. Seek project ПГТ-047/2023, including the forest quarters in 34РВ-207. Modern road protection cannot establish the 1812 alignment. |

Source images remain external. Reuse of the underlying plans has not been assessed. Only observations, calculations and a schematic are included.

## Conversion and checks

The orders give MSK-50 with X north, Y east in metres. Mozhaysk district 50:18 lies in zone 1 (SRC-GEO-035). That page's MapInfo parameters and the [TerrainGIS zone 1 definition](https://terraingis.ru/msk-50.html) (SRC-GEO-036) agree on 35°29′ E. The former page also shows a conflicting PROJ meridian of 38°29′. Substituting it puts every corner east of 38° E, outside the study boundary.

Use the Krasovsky ellipsoid, transverse Mercator, latitude of origin 0°, unit scale, false easting 1,250,000 m and false northing −5,712,900.566 m. The full approximate seven-parameter datum conversion is in [the script](geodetic.py) and JSON. Pass (Y,X) to pyproj with always_xy, obtain WGS84 (longitude, latitude), then use the [local equidistant projection](pressat.md). Invert the same transformer and swap back for register order. GeoJSON rings start with point 1 and run counterclockwise. CSV preserves printed winding.

- Maximum forward/inverse discrepancy across all 15 vertices was 0.00012 m or less. This tests arithmetic. Absolute accuracy remains unknown without common surveyed marks.
- Use arithmetic vertex means only to locate each group for inspection. MG1 and MG2 are about 448 m apart. MG1 lies 17 m west of G36, consistent with the open ground west of the obelisk on [satellite imagery](https://www.google.com/maps/@55.531217,35.842481,19z/data=!3m1!1e3). G26 remains a group record.
- MU1 is 138 m from the single G31 hill proxy. Its mean lies 2.77 m from the [displayed foot-of-hill marker](https://www.google.com/maps/@55.49068,35.85373,19z/data=!3m1!1e3) at 35.853750 E, 55.490703 N. This is a coarse site check. Marker provenance and the uncertainty of the regional shift are unknown. No adjustment was fitted to the marker.

## Gorki hollow

[Terrain review](../data/terrain-review.csv) records a probable identification and estimated location. Compare PA (SRC-MAP-FR-001, Russian printed pp. 186–188, figs. 145–147) with the [modern view](https://www.google.com/maps/@55.5331,35.846,17z/data=!3m1!1e3). The treed depression is west of the lane beside the school, north of the houses and the bend in the main road. The canopy opening, southern edge and spur to the northwest correspond to the inset. The hand-selected centre of the rounded canopy is about **35.84606 E, 55.53353 N**. The ground minimum and southern rim remain unknown. The mark lies roughly 342 m northeast of MG1.

The modern reading used a visual match to the publication, without snapping to a transformed French point. The inspection region was chosen using the study. The imagery could share provenance with the published inset. Treat this as one external location comparison for the frozen fits, with no claim of a blind survey. For a separate check on figure reading, take fig. 145 (1034 × 776), north up, 500 m bar from x 871 to 982, church (359,335) at G02 and hollow (751,191). This gives a point about 46 m south of the canopy estimate. Both figures share the authors' reconstruction. Neither provides an independent survey.

| Frozen model | East error m | North error m | Distance m |
|---|---:|---:|---:|
| Original FR01–04 | −19.99 | −28.64 | 34.92 |
| Network, free scale | +68.97 | +21.46 | 72.23 |
| Network, area scale | +58.82 | −3.71 | 58.94 |
| Terrain, area scale | +28.06 | +10.25 | 29.87 |

Residuals are predicted GH minus the canopy estimate. The trial uses the existing native WebP pick (513,555). PA gives a diameter near 60 m. The 5 m difference between original and terrain distances is too small to distinguish them reliably. The 30 m ring on the plate illustrates size only.

## Utitsa and the surviving banks

PA p. 89 fig. 54 and pp. 104–105 figs. 68–69 distinguish two crowns and discuss possible linear tree markers. The [modern clearing](https://www.google.com/maps/@55.4898,35.853,17z/data=!3m1!1e3) shows access paths, woodland west of the road and several monuments. Shadows and labels cannot identify the highest ground.

[Five spot readings](../data/utitsa-relief.csv) from the [interactive relief map](https://ru-ru.topographic-map.com/map-hdr2mt/Бородино/?center=55.4898%2C35.853&zoom=16) give 231, 234, 234, 231 and 230 m from west to east. The slight changes in latitude follow the apparent ridge. This small sample does not resolve a saddle and two summits. SRC-GEO-040 lists 230 m for the hill as a whole without distinguishing the crowns. The vertical references cannot be assumed equivalent.

Elevation readings © [TessaDEM](https://tessadem.com/), [ODbL 1.0](https://opendatacommons.org/licenses/odbl/1-0/), via topographic-map.com, background © OpenStreetMap contributors (SRC-GEO-038/039). The provider describes a 30 m model with canopy correction and EGM96 heights. Displayed whole metres may be interpolated. Version, local vegetation bias and local vertical accuracy are unknown. Keep the CSV separately licensed under ODbL. No elevation surface was imported.

PA p. 186 reports pre-battle banks surviving at all three sites. The modern evidence is weaker for individual corners. Satellite inspection on 21 December 2026 used Google Maps, CNES / Airbus and Maxar Technologies where credited (SRC-GEO-037). Acquisition dates unknown.

- [Psarevo](https://www.google.com/maps/@55.5125,35.88056,16z/data=!3m1!1e3) has conspicuous tree belts west of the houses. A mosaic seam crosses the settlement. The pond and cultivation edges cannot identify an original bank corner.
- [Shevardino](https://www.google.com/maps/@55.50694,35.79667,16z/data=!3m1!1e3) has linear vegetation east of the houses. Roads and drainage are competing explanations. Both villages remain in the check set.
- [Yelnya](https://www.google.com/maps/@55.47083,35.77083,16z/data=!3m1!1e3) shows tracks converging east of the pond. No unique pre-1812 junction could be demonstrated. Do not substitute G21.

Paramanova's [wartime map account](https://www.borodino.ru/wp-content/uploads/2024/10/Paramonova.pdf#page=12) discusses boundary banks and German photographs, including an August 1942 extract and February 1943 evidence at the monastery. No georeferenced frame covering the three candidate corners was recovered. Seek the flight index, unwarped frames, cadastral corners and bare-earth profiles before using these features. Today's parcel lines carry no presumption of survival.

## Separate sensitivity runs

After scoring the frozen predictions, use GH as an experimental tie. The six existing village checks FR05–10 remain excluded throughout. All models use equal weights, the previous survey pixels, and either free similarity or the 127 km² estimate of 8.897 m/px. BO and SS are the two church candidates. The southern tie is the drawn crest midpoint paired with G31.

| Controls | Free fit / check RMS m | Fixed fit / check RMS m | Fixed check maximum m |
|---|---:|---:|---:|
| BO, SS, southern tie | 133.70 / 307.01 | 193.72 / 236.89 | 362.19 |
| Add GH | 118.30 / 307.79 | 168.26 / 237.19 | 367.02 |
| BO, SS, GH alone | 49.79 / 483.89 | 185.19 / 233.56 | 330.96 |

Moving the GH estimate by 30 m at ten-degree intervals gives 236.61–237.97 m for the four-tie fixed check and 231.06–236.73 m without the southern tie. These are sensitivity ranges, with no probability attached. The northern-only free fit expands to 9.742 m/px and misses G31 by 465 m. Even at fixed scale Fomkino worsens from 61 to 166 m. The smallest overall RMS is insufficient grounds to replace the baseline. Maintain the original and area comparisons. No piecewise correction.

## Reproduce and review

Based on [foundation PR 1](https://github.com/RJRandell79/despatches/pull/1) at 786b3ff, still open. Run from the repository root with Python 3.10+ and pyproj 3.7.1. The private imagery and network are unnecessary for replay.

```sh
python3 research/check.py
for study in toll compare raevsky survey pressat pressat-editions pressat-area pressat-network geodetic; do
  python3 -B research/geography/$study.py || exit 1
done
```

Use `python3 -B research/geography/geodetic.py --write` to regenerate only the modern GeoJSON, JSON and SVG. The script checks IDs, sources, bounds, vertex order, ring topology, round trips, discrepancies, missing fixes, previous metrics and output stability. JSON residuals give east, north and radial distance in metres. Fit and check summaries give count, RMS and maximum. Numeric precision supports replay.

For atlas review, keep the modern boundaries optional and label the Gorki observation as canopy. Preserve the original caution areas and separate residuals for each fit. First seek the authors' point export with coordinate system and imagery dates, then a western terrain check and a surveyed cross-section over both Utitsa crowns. No new historical settlement, crossing or fortification geometry was adopted.

Validation on 21 December 2026 passed the register checks (137 sources, 43 maps, 52 gazetteer records), all nine study scripts and a byte-identical replay of the 45 [image matches](pressat-network.md#replay). The original French and Toll measurements are unchanged.
