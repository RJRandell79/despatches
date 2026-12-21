# Knyazkovo estate and tributary

21 December 2026 · U022 · [Atlas](../../atlas/README.md) · [Earlier Stonets pass](stonets.md)

**Keep PS13 as a search area.** No transformation, control weight, gazetteer location or terrain geometry changed. The best lead is an angular feature in a small grove west of a tree-lined drainage corridor. Its historic function remains unknown.

## Historical readings

SRC-MAP-FR-001, Russian monograph, printed pages. Page 62 places the Guards reserve near Knyazkovo. Pages 97 and 118 distinguish a tributary dam without an impoundment from a dug pond near a garden. Page 118 reports an outlined manor and no other houses drawn despite the 2 m. annotation. The cause or date of dismantling, material of the dam, pond shape, precise bank and order of tributaries require other evidence. The landscape key on pp. 127–128 and overview fig. 48 on p. 80 give context. **Fig. 69 on p. 105** shows the garden and valley at much greater detail. Its discussion of vegetation on fallow land also cautions against treating every tree line as an estate boundary.

[Native measurements](../data/drainage-picks.csv) use the 803 × 1128 JPEG, PDF object 295, origin upper left, x right and y down. North is approximately left. [Registration log](../data/pressat-knyazkovo.json) records 121 matches, 51 training inliers and 58 held-out matches. Similarity median 0.32 WebP px, 51 within 5 px, raw RMS 202.59 px including false matches. Affine median 0.30 with the same 51 within 5. Keep similarity. This tests reproduction transfer only. No assumption of a distortion-free board is needed.

| Pick | What was clicked | Frozen survey network prediction, lon / lat | Decision |
|---|---|---|---|
| D32 | Tributary floor at main corridor | 35.856891 / 55.526752 | 76 m from D17. Prefer this view for interpreting the junction. |
| D33 | Short transverse line about 200 m up the side valley | 35.856768 / 55.524958 | Possible dam. No corresponding modern bank demonstrated. |
| D34 | Hollow rectangle touching the garden | 35.857489 / 55.524200 | 199 m from D18. Retain D18 only as an earlier vicinity pick. |
| D35 | Rounded lobe beside garden | 35.858277 / 55.523983 | May be a gully head. |
| D36 | Regular tree grid centre | 35.858161 / 55.524518 | Garden context only. |
| D37 | Detached mark below lettering | 35.858321 / 55.523254 | Alternative suggested during inspection after D35 gave a poor match. May be lettering. |

## Modern test

[Search inputs and optical readings](../data/knyazkovo.csv) use WGS84. KS rows preserve the supplied hypotheses. KO rows are manual Google Maps context-menu readings, SRC-GEO-037, imagery credited to CNES / Airbus and Maxar Technologies. Display digits do not establish accuracy. Acquisition date, orthorectification error and season unknown. No imagery redistributed.

- [KO1](https://www.google.com/maps/@55.526624,35.859232,17z/data=!3m1!1e3) marks the approximate meeting of two wooded corridors. The actual stream intersection is obscured. The relief map (SRC-GEO-038/039) showed the broad fork. A verification prompt prevented spot-height readings. No fine DEM or quantitative profile was obtained.
- [KO2 and KO3](https://www.google.com/maps/@55.52304,35.8578,19z/data=!3m1!1e3) locate a grove and a dark angular patch with a light edge within it. They fall about 20 and 5 m from G10b. This was a **targeted inspection** of the known pond vicinity. Trees, shadow and later structures remain alternatives. G10 and G10b are inherited note proxies, with no verified survey lineage.
- The new search centre KS1 is 740 m southwest of KO1 and 686 m from D32. The supplied Gorki and Tatarinovo coordinates are 879 and 1,462 m from D30 and D19 respectively. D32 to D30 measures 403 m and D32 to D19 measures 1,768 m in a straight line. Confirm which crossing and which park before chaining these nodes. G10 lies 1,374 m from G03 Gorki and 2,304 m from G04 Semyonovskoye. The latter contradicts the suggested 1.0–1.2 km separation even allowing for ambiguous village centres.

### Can one local offset explain the differences?

Subtract each source's start position from its end position, then take the length of the difference of those two directed vectors. This cancels any common translation. All values below are metres under the frozen area model. None are independent ground accuracy estimates.

| Historical pair | Modern comparison | French chord | Modern chord | Remaining mismatch |
|---|---|---:|---:|---:|
| D32 → D34 | KO1 → G10 | 287 | 422 | 143 |
| D32 → D35 | KO1 → KO3 | 321 | 405 | 196 |
| D32 → D37 | KO1 → KO3 | 400 | 405 | 179 |
| D34 → D37 | G10 → KO3 | 118 | 96 | 196 |

D37 lies only 37 m from KO3 before shifting. Yet D35 and D37 are both east of D34, while G10b lies 93 m west of G10. The two near-agreements in length and position cannot establish the pond identity. Keep the alternative readings and reject a local correction for now.

## Archival test and replay

Pages 186–187 describe wartime imagery and terrain controls. Page 191 identifies Knyazkovo as a research target. [NARA GX guidance](https://www.archives.gov/research/cartographic/aerial-photography/rg-373-gx-foreign-aerial-photography) (SRC-MAP-US-001) gives the RG 373 overlay method. Search [55N035E](https://catalog.archives.gov/search?q=55N035E), northeast quarter, around 55°31′ N and 35°51′ E. No covering 1942–43 frame or sortie was verified. Record the overlay sheet, sortie, exposure, date and adjacent stereo frame before interpreting. Register on external terrain, withhold the estate and test whether the same frame shows a cross-bank, basin and garden in the correct order. A later pond alone cannot validate the manor.

Run from the root using the [existing dependencies](regional-review.md).

```sh
python3 research/geography/pressat-regions.py ../istor*.pdf ../IMG_5901.webp --knyazkovo > /tmp/k69.json
diff research/data/pressat-knyazkovo.json /tmp/k69.json
python3 -B research/geography/knyazkovo.py
python3 -B research/geography/drainage.py
python3 research/check.py
python3 -B atlas/build.py
node --check atlas/atlas.js
python3 atlas/test_atlas.py ../IMG_5901.webp
```

Checks passed for the existing 43-map catalogue, eight models and six common checks. Tested desktop 1380 × 860 and phone 393 × 852 layouts. The offline build decoded 16 plates and opened D37 from Places with the correct KO3 comparison link.
