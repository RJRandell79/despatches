# The 1839 survey and the excavation grid

**Eight sheets and a separate overview cited for the edition.** The [National Library of Russia copy](https://kp.rusneb.ru/item/material/topograficheskaya-semka-okrestnostey-sela-borodina) resolves the question raised in SRC-NOTE-004, lines 9–15. The [national register, entry 9247](https://knpam.rusneb.ru/kp/item9247), describes eight sheets in a common frame mounted on cloth. This accounts for a single folded object and eight constituent sheets. The next test is where its roads and watercourses fall against independent terrain controls.

**Edition versus surviving object.** SRC-NOTE-007 line 384 points to SRC-MAP-FR-001, printed p. 165, note 191, item 8. The authors list eight sheets **and** a compilation sheet (сборный лист). The overview is not a ninth terrain tile. The register describes the mounted M27 copy. Whether M28 shows the overview or a reproduction of the mounted sheets is unresolved. Compare marginal titles, subdivisions and neatlines before assuming that the two digital views represent the same object. The separate plan of the 1839 troop gathering is item 3 in the note.

## Which map to open

| Record | Identification | Use and limit |
| --- | --- | --- |
| M05 | Rychkov and Sergeev, SRC-MAP-RU-002, PDF pp. 2–3, 11 | Their account identifies an instrumental survey published by the Military Topographical Depot on eight sheets in 1839 at 200 sazhen per inch. The regional triangulation included 1,029 points determined in 1837–40. The particular points used here are unknown. |
| M27 | National Library of Russia (РНБ), **К 2-Цтр 4/3**, inventory 11136, catalogue 012057802, SRC-MAP-RU-008–009 | Complete 1839 topographic lithograph digitised in 2020. [Open the reader](https://kp.rusneb.ru/item/reader/topograficheskaya-semka-okrestnostey-sela-borodina). The viewer timed out during this review. No control points were taken from it. |
| M28 | [Retromap 1418394](https://retromap.ru/1418394), SRC-MAP-RU-010 | The indexed title, depot, date, image size 46 × 64 cm, paper size 51 × 66 cm and folded size 25 × 16 cm match M27. Strong edition match. Those details cannot identify the source scan, licence or transformation. |
| M29 | [Retromap 131839](https://retromap.ru/131839), SRC-NOTE-004 line 11 | The attached account describes tinted camps for the 1839 assembly. Keep their outlines out of the 1812 deployment layer. Compare sheet margins with M30 before linking the scans. |
| M30 | [Russian State Library (РГБ)](https://rusneb.ru/catalog/000199_000009_005374990/), **Ко 11/V-4**, SRC-MAP-RU-011 | MARC 245 identifies the troop assembly, 255 gives 1:16,800, 300 gives one map 88 × 88 cm, 773 references parent 5374849 and 852 gives the shelfmark. This is a different catalogue description from M27. |

The nominal image extent of M27 at M05’s scale is **7.728 × 10.752 km**. Multiplying by eight would count the sheets twice. The calculation uses the image dimensions alone. A frame, gaps between panels and shrinkage can affect actual coverage. The 88 cm entry for M30 does not specify the dimensions of its neatline.

## Six layers and their checks

1. **Modern ground.** Start with the church building G02 and characteristic surviving terrain. Compare historical and modern building footprints first. Use [gazetteer](../data/gazetteer.csv) locations as search aids. Copernicus GLO-30 includes trees and buildings (SRC-MAP-TECH-001). Its cell size and vertical specification cannot certify a horizontal position. Keep Baltic heights, EGM2008 elevations and local excavation depths separate.
2. **Soviet mapping.** Seek the reported 1939 editions M31–M32, the southern quadrant M33 and the undated M34 for comparison. Check marginal dates, graticule, grid, native datum and the GeoTIFF metadata. A 1939 publication date cannot establish Pulkovo 1942. Use EPSG:28406 only if the actual data warrant that zone and datum. EPSG:1267 is a coordinate operation with a stated 4 m scope, not an accuracy estimate for a map. Check the operation’s current applicability and any previous transformation. Mozhaysk lies east of 36° E, across the nominal zone boundary.
3. **Air photographs.** Use [NARA’s GX degree-square guide](https://www.archives.gov/research/cartographic/aerial-photography/rg-373-gx-foreign-aerial-photography) to search 55N035E. This is a derived index key. No exposure number is known. SRC-NOTE-004 lines 48–52 identify August 1941, August or September 1942 and February 1943 as leads. Compare old channels, lost villages and woodland before reservoir construction. Mask wartime trenches, including the one beside Terrace III in A2 fig. 2. Record sortie, exposure and terrain correction before taking measurements.
4. **1839.** Start with M27. Retain the frame and seams. Compare M28 at the same landmarks and reserve checks on both sides of joins. Begin with one similarity fit, then compare an affine fit on the same withheld points. Check for local panel offsets before subdividing. Record source pixels, target coordinates, CRS, east and north differences, maximum and RMS by sector. The registration error of both copies is unknown.
5. **Battle plans.** Fit the 1812 French survey, its 1815 copy and Toll independently to verified shared terrain. Valuyevo had already shifted by 1839. Test Kolocha banks and the Voinka approaches as outcomes. A road crossing in 1839 cannot distinguish the pile and floating bridges destroyed on 7 September. The [Toll trial](toll.md) produced 362 m RMS on three withheld villages. An assumed 100 m tolerance would conceal this discrepancy.
6. **Excavations.** Fit a local inset through surveyed excavation controls independently of the broad map. The 1932 destruction and 1987 reconstruction affected the monument and grave marker (SRC-GEO-024). Verify the fence and the historical footprint before treating its corners as controls. A set of corners on one rebuilt object gives little independent evidence for absolute position.

## Where the Soviet sheets meet

At the nominal 55°30′ N division in the eastern half of N-36-24, the provisional Shevardino **village** G06 is 772 m north of the line, while its **redoubt** G24 is 52 m south. Request both N-36-24-Б and N-36-24-Г. Doronino and Utitsa are also south. Retain overlap because a datum change or a different marker may move a near-edge feature across the line. The reported 1939 holdings and delivery formats still require verification.

G22 to G24 measures about 2.89 km at 222.4° clockwise from north using the two provisional markers. This is a direction between sites. It cannot determine the orientation of a particular ditch face.

## Testing the two-metre grid

The supplied estimate concerns A2 Appendix B. That file ends inside its final image. As a separate check, I measured the red crosses on **C Appendix B** (SRC-GEO-021, PDF p. 17). This is another drawing from the same research programme. It cannot supply the missing part of A2.

Run `python3 research/geography/survey.py` to reproduce the checks from the [pixel observations](survey.py). The page is 3,168 × 2,304 pixels at 144 dpi. Count from the top left. The 10 m scale spans approximately 459 pixels. The table gives the measured runs. Their mean intervals range from 1.99 to 2.00 m.

| Block | Horizontal run | Vertical run | Row tilt clockwise on page |
| --- | ---: | ---: | ---: |
| Upper central | 10.00 m over 5 intervals | 3.99 m over 2 | 0° |
| Lower central | 9.96 m over 5 | 3.99 m over 2 | 0° |
| East | 7.98 m over 4 | 6.00 m over 3 | 2.5° |

**A two-metre interval is credible. A single continuous grid is unproved.** Project the upper lattice from pixel (1063, 721) at 91.8 px per step. The lower cross at (1055, 1130) falls about 0.93 m from the nearest predicted intersection. The eastern rows also turn slightly. These are differences in the printed drawing and could arise in assembly. They do not measure errors by the excavators. Preserve separate block origins pending the [archive plans](../sources/archaeology/reports.md). No bridge, find or trench coordinates have been added to the modern point layer.
