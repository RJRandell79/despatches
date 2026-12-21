# Toll sheet 1 against present-day landmarks

**Scope update, U022.** Keep Toll for troop placements only. Earlier geometry tests below are retained as research history. Use the [French network trial](pressat-network.md) for the terrain review.

**Use this sheet for the relative arrangement of positions.** On a trial alignment, the Shevardino village symbol fell 549 m south of the provisional village point. Even the closest of three villages kept out of the calculation missed by 134 m. This is enough to confuse neighbouring works or put a crossing on the wrong watercourse. U022 remains open.

![Fomkino and Shevardino fit worse when the map is stretched. The third check is nearly unchanged.](checks.svg)

## Reproduce the test

Run `python3 research/geography/toll.py` from the repository root. The [script](toll.py) needs only the Python standard library. It reads [15 manually picked features](../data/toll-picks.csv), the [provisional gazetteer](../data/gazetteer.csv) and the [earlier reference layer](../data/locations.geojson). It writes no geographical features.

1. Use the [3,840 × 3,754 derivative](https://thumb.wikimedia.org/wikipedia/commons/thumb/3/3b/Borodyno_1812_Toll_map_1.jpg/3840px-Borodyno_1812_Toll_map_1.jpg) of [Toll sheet 1](https://commons.wikimedia.org/wiki/File:Borodyno_1812_Toll_map_1.jpg), SRC-MAP-RU-004, composed 1814, imprint 1838. The Commons original is 15,274 × 14,932. Use the whole derivative, including the margins and lower order of battle. The picks are on the upper map. Measure right and down from the top left at native derivative size. Add the viewport offset when panning. The integers are visual estimates within drawn symbols.
2. Treat the supplied decimal degrees as approximate modern coordinates. Convert offsets from 35.8° E, 55.51° N to local east and north in metres on a sphere of radius 6,371 km. Scale longitude by the cosine of the origin latitude. The historical projection and the exact points represented by the village blocks are unknown.
3. Fit P01–P04 equally by least squares. The church cross is a plausible building reference. Gorki, Doronino and Utitsa are proxies for settlements. Keep P05–P07 out of both fits. These checks are independent of fitting but share the limitations of the supplied data.
4. For the similarity fit, use the complex pixel coordinate `z = x − i y`. East plus imaginary north is approximately `(3.456438 + 1.272979i) z − 5543.573 + 2414.279i`. The fitted scale is 3.683 m per preview pixel and rotation is +20.22° after reversing the image y axis. This scale comes from the chosen landmarks. It cannot settle the printed scale of this or another panel.

## Results in metres

Offsets are transformed sheet position minus the provisional reference. Negative values mean west or south. RMS is the square root of the mean squared distance for the stated group.

| Pick | Feature | Use | East | North | Distance |
| --- | --- | --- | ---: | ---: | ---: |
| P01 | Borodino church | Fit | −138 | −59 | 150 |
| P02 | Gorki | Fit | +124 | −96 | 157 |
| P03 | Doronino | Fit | −139 | +45 | 146 |
| P04 | Utitsa | Fit | +153 | +109 | 188 |
| P05 | Fomkino | Check | +61 | −267 | 274 |
| P06 | Shevardino village | Check | 0 | −549 | 549 |
| P07 | Semyonovskoye | Check | +66 | −116 | 134 |
| P08 | Old Valuyevo | Relocated, excluded | +135 | −999 | 1,009 |
| P09 | Shevardino work | Target, excluded | −322 | −86 | 333 |
| P10 | Raevsky work | Target, excluded | +44 | −163 | 169 |

| Model | Fit RMS | Fit maximum | Check RMS | Check maximum |
| --- | ---: | ---: | ---: | ---: |
| Uniform scale and rotation | 161 | 188 | **362** | 549 |
| Affine, allowing independent stretch and shear | 39 | 54 | **436** | 590 |

The extra freedom improved agreement at the four chosen points but degraded prediction elsewhere. Leave each fit point out in turn and the similarity check RMS ranges from 329 to 402 m. Substituting the earlier Utitsa marker, 830 m from G05, pushes it to 562 m. Fomkino references differ by 296 m. The trial combines real settlement change, symbol choice, uncertain coordinates and drawing distortion. It cannot isolate an error intrinsic to Toll or measure how far Valuyevo moved.

## What the symbols can tell us

- P11–P13 give about 482 m between the outer angular marks on the fitted sheet. The modern northern and southern markers span [317 m](alignment.md#measured-checks). Neither measurement fixes the length of the original fortified front.
- P14 and P15 are two road and water intersections around Borodino about 637 m apart on the fitted sheet. Check the Voinka to the west and Kolocha to the east. They cannot identify Petrov’s [two neighbouring Kolocha bridges](crossings/README.md) forty paces apart.
- The working priority is to find immobile terrain features on the [instrumental surveys](../sources/cartography/README.md), then repeat the test by sector on those sheets and on the French plan. Keep the works and river crossings out of the control set. No historical point or polygon has been exported.
