# Geographical Reference v0.1

22 December 2026 · provisional construction grid for M02 · U022

Use **area** from [the network solution](../../data/pressat-network.json). PA46-5, SS and the midpoint of the two Utitsa pinpricks set orientation and translation at the fixed area-derived scale. The reported 127 km² and [area test](../pressat-controls.md) support this scale over the divergent printed bars. On FR05–FR10 it gives 238.85 m RMS against uncertain modern proxies, compared with 290.65 m for the free network. This is a reproducibility decision. It does not establish the best local fit, an error radius, or the absolute positions of either summit. Keep the original and six other alternatives in the alignment workbench.

1. Read native pixels right and down from the upper left. Apply the stored Russian plate **similarity** matrix to [x,y,1] to obtain M02 pixels, or use the original WebP coordinates directly. Check the crop and avoid insets. Registration medians refer to reproductions of related ink.
2. For M02 use z = x − iy, q = az + b, a = 0.5157636 − 8.8820379i and b = 6369.185673 + 6345.1093361i. Real q is east, imaginary q north, in metres. Recover z = (q − b)/a. No local rotations, offsets, rubber sheeting or Toll input.
3. Use pressat.LOCAL, WGS84 azimuthal equidistant at 35.82° E, 55.52° N. Export longitude then latitude. [BOR-AOI-01](../../data/study-area.geojson) limits the project, not the extent already traced. Decimal precision serves replay.
4. Recheck with python3 -B research/geography/pressat-network.py and python3 -B atlas/build.py. For a successor reference, version the model selection and coefficients, regenerate from native observations, and retest topology and residuals. Keep the historical inputs and alternatives.

[Damage](../drainage.md) remains visible as approximate search windows. Neither the lost 65 m at the central fold nor the estimates of overlap specify a vector to apply. D01–37 remain hypotheses. In particular D32–37 and the Knyazkovo imagery candidates contribute no fit or accuracy checks.
