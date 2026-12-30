# Borodino · Battlefield reconstruction · 2.3A

Open **index.html** locally. **Reconstructed 1812** is independent of the French image. Select a feature to see its evidence. **Find** accepts English, Russian, French labels and IDs. Follow the link in Find to search all 33 settlement candidates. **Alignment** opens the previous workbench. **Atlas** returns to the sector.

Choose **Northern sector**, **Voinka**, **Lower Kolocha**, **Maslovo** or **Moskva** to follow the river system. Search CR41 and CR47 for two possible fords. Inspect FT16 against private figure 96. Choose **Eastern sector** or **Stonets estates** for the post road, Kriushino fork and the two properties with easily confused labels.

Choose **Shevardino** for the redoubt, batteries and ravines, **Ponts** for the western crossings, or **Utitsa** and **Twin summits** for the Old Smolensk Road. Choose **Mzhut marsh** to inspect WA06 southwest of Utitsa or **Yelnya** for the western end. The redoubt label points to A, the pentagon on the ridge. Tap B · Sorbier or B · Fouché for the separate eastern works. In Layers, turn on Historical labels for inscriptions. Try Find with CR14, Stara Selnia, RL30 or HQJ. On overlapping features, use Also here to inspect a second reading.

Try **Compare**, then choose a second view. Both maps share their centre and scale. Use **Layers** for manuscript opacity, private detail plates, the grid, labels and uncertainty. Use the ruler for straight-line distances, the target to reset the selected sector, or Layers for the whole project extent. Blank areas await tracing. Modern hillshade has its own [source, terms and limitations](../research/geography/reconstruction/modern.md).

[Evidence and data](../research/geography/reconstruction/README.md) · [validation](../research/geography/reconstruction/validation.md). See [north and east](../research/geography/reconstruction/northeast.md) and [south](../research/geography/reconstruction/south.md) for limitations. Python builds now also need Shapely 2. Browser use needs no installation. Create either self-contained export at a new path outside Git.

```sh
python3 -B atlas/build.py --output ../Despatches-North-East.html
python3 -B atlas/build.py --private "$WEBP" --plates "$RUSSIAN_PDF" --output ../Despatches-North-East-Private.html
python3 -B atlas/test_landscape.py
```

The private edition now contains 31 plates. Keep it and any comparison screenshots private.

## Alignment workbench · 2.2 archive


Choose **Alignment** or open index.html#alignment. The observation grid works offline. For the historical background choose **Load plan** and select the original 1373 × 1536 IMG_5901.webp. The browser checks its SHA-256 locally. If local file verification is unavailable, run `python3 -m http.server 8000 --bind 127.0.0.1 --directory atlas` from the repository root and open http://localhost:8000/. Keep the reproduction and any embedded copy outside the checkout. No map tiles or file uploads are required.

## Investigate a discrepancy

1. Begin with Shevardino (FR06). Select **Focus**. The two maps show the same local grid under different registrations of the same post-battle survey. The original fit places the pick 126.5 m west and 474.4 m south of the reference. The network fit puts it 41.9 m west and 367.9 m south.
2. Fade either image to see the vectors. With no image loaded the sliders fade the vectors. In **Layers**, choose true scale to inspect endpoints. On small screens the initial 2× magnification applies only to arrows. Amber boxes reproduce the approximate warning windows in pressat_plot.py. The modern protected areas become visible at close zoom around Gorki and Utitsa.
3. Tap a symbol, label or vector, or use the point list to centre both panes. **Evidence** shows the native pick and reference ID. Multiple picks share a reference at Borodino and on Utitsa hill. Selection takes priority, followed by the current model’s controls. There are 15 observations at 13 reference locations. Neither hill midpoint fixes an individual summit.
4. Drag, pinch, scroll or use the arrow and +/− keys on a focused map. The chain toggles linked navigation. The extent button includes the outer ties. On phones A sits above B.
5. Compare Terrain landmarks and Terrain + hollow at GH. Its role changes from comparison to control. Header RMS always uses FR05–FR10. GH is a canopy proxy, excluded from that statistic. A smaller residual at a fitted control cannot establish its identity.

[Survey and network](../research/geography/pressat-network.md) · [Modern references](../research/geography/geodetic.md) · [Image provenance](../research/geography/pressat-sources.md)

Each map uses the published complex similarity q = a(x − iy) + b, with native pixels right and down. Residuals are q minus the modern proxy in east and north metres on the local WGS84 azimuthal equidistant grid (35.82° E, 55.52° N). These comparisons include uncertain reference positions and damaged paper. No local corrections or historical geometry have been adopted. Toll remains reserved for deployment research.

## Reproduce

Run from the repository root with Python 3.10+ and pyproj. The checked-in survey.js is a derived browser snapshot. Regenerate with `python3 -B atlas/build.py --write` after reviewing changes to the research tables. The default check recomputes control and check distances and RMS for all eight models and detects a stale snapshot.

```sh
python3 -B atlas/build.py
node --check atlas/atlas.js
python3 atlas/test_atlas.py
```

The smoke test requires Python Playwright with Chromium installed. Set CHROMIUM for a custom executable. Optionally pass the WebP path as the first argument to exercise local loading. To make a private standalone copy, choose a new output path outside the project.

```sh
python3 -B atlas/build.py --private ../IMG_5901.webp --output ../Borodino-Atlas.html
```

Verification on 21 December 2026 passed at 1380 × 860 and 393 × 852 in Chromium with the supplied plan, including touch selection, role changes, opacity, linkage, layer controls, rejection of a mismatched file and no HTTP requests. Also passed research/check.py and the geography scripts toll, compare, raevsky, survey, pressat, pressat-editions, pressat-area, pressat-network and geodetic. Physical iOS Safari remains untested.

## Regional review

Open **Layers**, choose a search centre and press **Show on both maps**. The blue cross is the proposed location. The blue ring is a comparison proxy. Their separation never enters the residual statistics. The bottom panel continues to describe a historical observation. See the [coordinate audit and match diagnostics](../research/geography/regional-review.md).

The optional private build with PyMuPDF adds sixteen JPEG detail plates from the supplied Russian edition. Choose **Detail plate** in Layers. With both options set the search centre takes navigation priority. Set the search centre to Off to frame the whole plate. The blue border marks a reproduction crop, independent of the repair warning windows. Keep the HTML private.

```sh
python3 -B atlas/build.py --private ../IMG_5901.webp --plates ../istor*.pdf --output ../Borodino-Regional-Atlas.html
```

## Drainage review

Select D01–D37 in the point menu or choose **Layers → Manuscript pick → Show on both maps**. The violet ring follows the same native observation through each fit. The panel shows predicted local metres. The separation between fits is independent of arrow magnification. Choose a control to return to residuals. The optional private plate build now contains sixteen figures. Keep a pick active and switch to figure 100 to inspect damage at that location. [Evidence, measurements and replay](../research/geography/drainage.md).

## Settlement lookup

Use **Places** (magnifier) to search the 33 combined records by English or Russian name, French inscription, alternate spelling or ID. Try Aleksink for the name swap and Chateau for the two generic labels. Only 15 rows currently link to gazetteer coordinates. The blue ring locates an existing reference in both views. It can represent a moved village, manor or disputed locator. Inspect the reference type before using it. Where there is no matching historical observation, the bottom panel continues to report the previously selected observation.

[Source and export notes](../research/geography/drainage.md#settlement-register-update)

## Stonets comparison

Compare D12, D13 and D31 from the point menu. The fixed blue cross is a reading of the published reconstruction in fig. 145. The dashed line shows the unexaggerated separation from each violet prediction. Use Places → Kniaskovo → Inspect D17 for the proposed tributary, D18 for the estate. Show reference uses a separate gazetteer proxy. The [audit](../research/geography/stonets.md) covers all nine settlement links and replay.

## Knyazkovo

Choose Places → Kniaskovo → Inspect D32 to load the fig. 69 junction in the private build. Compare D33–37 in the point selector. Blue crosses on this plate are visual candidates KO1 and KO3 or the earlier manor proxy G10. Open the evidence panel to inspect the corresponding satellite view online. [Measurements and rejection criteria](../research/geography/knyazkovo.md).
