# Regional image matches and modern search centres

21 December 2026 · [U022](../uncertainty-register.md) · [Atlas](../../atlas/README.md)

The nine WGS84 suggestions supplied on 21 December are [search centres](../data/search-targets.csv). They have zero weight in every solution. Distances below compare different definitions of place. They are neither errors of the historical map nor confidence radii. Keep the [modern control decisions](geodetic.md), the [network](pressat-network.md) and six common checkpoints unchanged. No new dated terrain or Toll geometry enters the atlas.

## Coordinate audit

|ID|Comparison|Distance m|Decision|
|---|---|---:|---|
|T01|G02 church|405|Reject village core as tower. [Sobory catalogue 00458](https://sobory.ru/article/?object=00458) gives 35.818016 E, 55.527303 N, 406 m from T01. A church locator cannot identify a steeple axis.|
|T02|G24 restored redoubt|30|Check site only. Distinguish the monument, hill and earthwork.|
|T03|G03 village|50|Keep G26, G36 and G37 distinct.|
|T04|GH estimated canopy|177|From T03 the proposal is 450 m at grid bearing 008°, slightly east of north. Test the southern brow and full 60 m depression before choosing a centre.|
|T05|G31 whole hill|67|The [Alta-Soft station entry 17580](https://www.alta.ru/railway/station/17580/) at 35.862587 E, 55.495975 N places T05 985 m away at 218°. Check which station feature was intended.|
|T06|G31 whole hill|346|T06 is 335 m from T05 at 251°. UW and UE on the drawing span 162.4 m at 8.897 m/px. Do not constrain scale with this pairing.|
|T07|G21 Yelnya|1416|An angular planting is a lead. Seek a cadastral corner and a transverse ground profile.|
|T08|G06 Shevardino|1112|Village distance alone cannot establish the park perimeter.|
|T09|G11 Psarevo|1616|Test the intervening land parcels before assigning a bank.|

Both linked directories were consulted on 21 December 2026 as locators only. Their point definitions, datum realisations and accuracy remain unverified. No imagery from them is included. The previous optical and elevation checks remain the available modern evidence. No new dated leaf-off imagery or bare-earth profiles were obtained. A 30 m surface grid spans a 60 m hollow in roughly two nominal cells. See the [Copernicus product description](https://dataspace.copernicus.eu/explore-data/data-collections/copernicus-contributing-missions/collections-description/COP-DEM). No sub-metre absolute control or sub-10 m regional accuracy follows from these comparisons.

## What the regional plates support

SRC-MAP-FR-001, Russian edition, printed pages. Figures 44 and 46 model the survey and rays. Fig. 47 is a separate puncture record. No extra weight was given to a conjectured station or peripheral sketch. Fig. 100 and pp. 140–142 report approximately 5 mm of loss (authors' estimate 65 m), clockwise movement of the 10.5 × 6 cm Semyonovskoye piece and 4–5 mm overlap near Gryaz. The paper already moved before reproduction. A crop can include several fragments. No blanket correction was applied.

All six embedded objects are JPEGs. The [private replay](pressat-regions.py) extracts them directly in memory. Each is registered separately onto the native WebP. The [matrices](../data/pressat-regions.json) multiply column (x,y,1) in upper-left image coordinates, with x right and y down. The browser composes the similarity matrix with each existing ground fit.

|Fig. / page|Subject|Fit inliers / training matches|Checks within 5 px / all|Median px similarity / affine|All-check similarity RMS px|
|---|---|---:|---:|---:|---:|
|52 / 87|Gorki bluff|40 / 44|39 / 42|0.39 / 0.38|194.05|
|53 / 88|Doronino relief|24 / 28|15 / 18|0.37 / 0.35|351.32|
|54 / 89|Utitsa crowns|22 / 23|22 / 24|0.29 / 0.30|105.49|
|55 / 90|Semyonovsky and Kamenka banks|66 / 76|89 / 99|0.35 / 0.36|194.13|
|58 / 93|Kolocha drainage|58 / 71|78 / 82|0.28 / 0.35|155.08|
|68 / 104|Utitsa, Artemki and Myshino fields|123 / 132|143 / 151|0.25 / 0.23|180.63|

SIFT descriptor ratio below 0.75, strongest per destination coordinate. Reserve odd checkerboard cells of 128 source pixels before fitting. RANSAC threshold 5 WebP pixels. Include every reserved match, even gross mismatches. Low medians coexist with extreme RMS because automated correspondences include outliers. Nearby texture can be shared. No consistent affine benefit or independent ground support for a spline emerged. Use the overlays to inspect drawing detail only. Figure 68 suggests a possible relationship between angular tree belts and former boundaries. It supplies no verified Yelnya corner.

First request the authors' fig. 146 point export, feature definitions, original imagery dates, CRS, transformation and withheld errors. Ask the museum for dated terrain profiles, monument reference definitions and any permitted georeferenced survey extracts. Neither holding nor release terms have been confirmed. No external correspondence was sent.

## Replay

Run from the root. The first command needs pyproj. The second used OpenCV headless 5.0.0.93, NumPy 2.5.5 and PyMuPDF 1.26.6. Other builds may change detector output. Keep both inputs private.

```sh
python3 -B research/geography/targets.py
python3 research/geography/pressat-regions.py ../istor*.pdf ../IMG_5901.webp > /tmp/regions.json
diff -u research/data/pressat-regions.json /tmp/regions.json
```
