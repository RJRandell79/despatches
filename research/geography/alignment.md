# Aligning the Borodino maps

**Scope update, U022.** Keep Toll for troop placements only. Earlier geometry tests below are retained as research history. See the [French network trial](pressat-network.md) and [modern control audit](geodetic.md).

Use the French survey for local terrain and Toll for successive deployments. Their differences matter most on the Russian left. Matching by the word *Schevardina* would send the researcher to Fomkino. Matching the earthworks themselves would hide the discrepancy we want to measure.

![Modern reference points and local spacing of the three flèches](references.svg)

## What has been aligned

The [sheet register](../sources/cartography/README.md) identifies the editions. This comparison aligns named features and tests their relative layout against eight published modern positions. It draws on Paramonova and Alexandrovsky’s published overlay and terrain analysis (SRC-MAP-FR-001, here **PA**). A separate [test of Toll sheet 1](toll.md) uses provisional points from SRC-NOTE-002. The similarity and affine models miss withheld villages by 362 m and 436 m RMS respectively. Neither establishes surveyed 1812 coordinates. The [subsequent M02 trial](pressat.md) tests two reproductions. A direct fit of the archival master is still outstanding.

### Read the landscape before the lettering

| French text as transcribed | Working identification | Check on the ground or plan | PA reference |
| --- | --- | --- | --- |
| Barodina | Borodino | Road, mill pool and junction of the Voinka and Stonets valleys with the Kolocha | pp. 115–116, fig. 78 |
| Schevardina | Fomkino | Steep right bank, pond, dam and paired bridges on the western edge | p. 118, fig. 82 |
| Aleksinky | Shevardino | Settlement split by a stream, two ponds and three dams, near work 1 | p. 117 |
| Chateau | Aleksinki | Manor and long garden along the steep bank | p. 118 |
| Stara Selnia | Utitsa | Old Smolensk Road. The repaired label has lost detail | pp. 117, 139–142 |

These are contextual identifications on this particular sheet. Do not enter them as interchangeable village names in a general gazetteer.

### Results by sector

| Test | Finding | Consequence |
| --- | --- | --- |
| Toll against the district plan | PA, fig. 103 and pp. 147–150, find similar road and drainage directions, especially at the edges. The area of woodland between Utitsa and the flèches is smaller on Toll. | Agreement of those roads is weak evidence for two independent surveys. Leave the forest margin open under U007. |
| Shevardino | Toll puts a rectangular symbol across the road between the villages. The French survey gives a pentagon. PA, fig. 107. | Reject the rectangle as a footprint or common control point. |
| Flèches | Toll advances the central work and loses the turn of the rear defence. PA report archaeological support for the French placement. The patch near the Semyonovskoye label is rotated clockwise, affecting lines from work 5. PA, figs. 100 and 107. | Prefer the staggered layout. Check the repair locally before estimating an azimuth. |
| Borodino and Gorki | A reattached piece spans Borodino, lower Gorki and the Raevsky Battery. A road shifts across its edge. A fold removes part of work 6. Toll omits works shown by the Voinka and near Gorki. PA, pp. 132, 141–142, 149–150, figs. 100, 105 and 108. | Compare both sides of the tear independently. An absent symbol on Toll carries little weight here. |

## Measured checks

Run `python3 research/geography/compare.py` from the repository root. [Input positions](../data/locations.geojson) come from SRC-BAT-001. The calculation treats them as decimal degrees on a sphere of radius 6,371 km, using the northern flèche as origin and its latitude for longitude scaling. The source gives no positional accuracy or surveyed reference point within a work. Distances below are rounded.

- The southern marker lies 31 m west and 316 m south of the northern marker. Projecting the central marker onto their 317 m line puts it 85 m along from the north and 135 m to the east of that line. This is consistent with a rear work for defenders facing west. It cannot distinguish parapet edges or establish the orientation of any face.
- The single flèches point in SRC-NOTE-001 falls about 6 m from the **northern** reference. The notes’ redoubt positions fall about 10 m from Shevardino and 8 m from Raevsky. These are source-to-source separations, not accuracy estimates. The other Shevardino reference [differs by about 860 m](evidence.md#coordinate-comparison).
- At 1:14,400 a millimetre represents 14.4 m. PA p. 141 describes a damaged central strip about 5 mm across and gives about 65 m. Nominal conversion gives 72 m. Neither number measures the displacement of a particular bridge. A 22 m face would span only 1.5 mm on the original.

## Controls for a full overlay

Use the [1839 copy and control sequence](survey-1839.md) for the next fit. The library record resolves the physical sheet count. Registration residuals for this map are still unknown.

PA, pp. 186–190, figs. 145–150, used a modern base with 2 m contours, satellite imagery and 1942–43 air photographs. They found better correspondence for large landforms than for small gullies. Their example north of Gorki is a roughly 60 m depression with a lip on its south side. The contour interval measures height and gives no horizontal error bound.

1. Identify the exact scan, crop and scale bars. Start the east-up French sheet with a clockwise quarter-turn, then check its north arrow. Treat each Toll panel separately.
2. Use distributed ravine junctions and confined bends of the Voinka and Stonets. Check surviving boundary banks near Shevardino, Psarevo and Yelnya. Exclude the mobile Kolocha channel, target works, bridge symbols and memorials from the fit.
3. Record scan pixels, ground coordinates, reference system and feature descriptions for each pair. Reserve independent checks including the Gorki depression if identifiable. Fit rotation, translation and uniform scale first. Compare an affine fit on the same withheld checks.
4. Publish per-point errors in metres, maximum error and root mean square error by sector. Check both repaired pieces before accepting a single transformation. Preserve evidence gaps where the scan is broken.

See the [crossing register](crossings/README.md) and [fortification study](fortifications/README.md) before drawing a line or polygon.
