# Ground, works and crossings

The settlement and fortification tables in SRC-NOTE-001, lines 162–208, mix modern landmarks, named villages and reported wartime positions. The [source catalogue](../bibliography.md) identifies the works checked below. Coordinates are candidate references in latitude, longitude order. The [reference layer](../data/locations.geojson) contains only modern reference points from SRC-BAT-001. See the [alignment results](alignment.md) for the comparison with the notes and the [fieldworks](fortifications/README.md) for W1–W8.

## Different places under similar names

| Feature | Evidence to keep | Outstanding check |
| --- | --- | --- |
| Borodino village | Notes line 168 quotes a position rounded to an arcminute. The village and the bridge are distinct features. | Locate the 1812 settlement edge and river course separately. |
| Maslovo, Gorki and the Russian right | Map the Maslovo works separately from the former settlement. Compare the Gorki batteries, command post and modern monument. | Check the numbered batteries and the reported long retrenchment against a dated plan. |
| Tatarinovo, Gorki, Mikhailovskoye | [Gorbunov’s evidence](settlements/README.md) fills part of the gap reported at line 181. | Distinguish each army’s quarters from the commander’s whereabouts. |
| Doronino, Shevardino, Fomkino and Valuyevo | SRC-BAT-001 locates the work between Doronino and Shevardino. SRC-BOOK-001, p. 35, names Fomkino in the 5 September crossing narrative. Check the alternative spelling Valuevo. | Identify historic village sites separately from the earthwork, headquarters and crossing. |
| Semyonovskoye and the flèches | Keep the former village, heights, stream, individual earthworks and later convent separate. | Test competing counts and outlines of the works (W4–W5) and the suggested Kamenka and Svitensky stream identifications (W10). |
| Kurgan Heights and Great Redoubt | Raevsky’s report and recollections distinguish the mound, redoubt, ravine and infantry positions (SRC-DOC-RU-004 and SRC-DOC-RU-005). | The reported 18 and 19 guns, rear closure and construction date remain open (W1–W3). |
| Utitsa | Village, mound, woods, abatis and reported flèche are different candidate features. | Check the Old Smolensk Road and woodland edge independently (U007, U014). |
| Wider area | Knyazkovo, Psarevo, Aleksino and the Kolotsky monastery need identification. Mozhaysk and Gzhatsk provide wider road context. Fili belongs to the later campaign. | Check variants before identifying Elnya with any similarly named village. |

## Coordinate comparison

- **Shevardino.** The notes give 55.499236, 35.796789 for the work and 55°30′25″ N, 35°47′48″ E for a Shevardino reference. The second becomes 55.506944, 35.796667, about 0.86 km north. SRC-BAT-001 gives 55.49921, 35.79664 for the redoubt. Agreement of modern references does not prove independence. The new [gazetteer](../data/gazetteer.csv) separates the village G06 from the work G24 by 824 m. This accounts for most of the apparent discrepancy. Treat the northern point as a probable village reference pending a check of the original caption.
- **Flèches.** The candidate 55.505204, 35.827913 in line 189 cannot fix three separate works. Check each footprint and its reconstruction history.
- **Great Redoubt.** Line 190 gives 55.519197, 35.826992, possibly the monument. Keep monument and work distinct. Extra decimal places indicate transcription precision only.

## Crossings

The [crossing register](crossings/README.md) develops these initial leads. Petrov’s account in SRC-GEO-002 distinguishes pile and floating bridges. It qualifies the single-bridge wording below.

| Evidence | What it establishes | What it leaves open |
| --- | --- | --- |
| SRC-BOOK-001, p. 35, Shevardino action | French engineers were building bridges on the Kolocha on 5 September. The passage also describes Compans crossing at Fomkino. | Which structure he used and what remained usable on the 7th. |
| SRC-BAT-001, 7 September, Delzons and the 106th | A narrative reports that the bridge at Borodino initially survived, then was destroyed following the counterattack. | Independent confirmation, any rebuilding and whether other passages were confused with it. |
| SRC-NOTE-001, line 204 | The battle order of 6 September independently establishes three intended bridges (K15). | Structure, precise sites, builders and whether the village bridge is counted. |
| SRC-OOB-FR-001, III Corps auxiliaries | 8th Company, 1st Pontoon Battalion. | Its project or location. |
| SRC-OOB-RU-001, Second Army artillery reserve and engineer headings | 4th Pontoon Company under Shishkin and a separate pioneer company under Zotov. | Which crossings either built or maintained. |

U006 remains in review. [K15–K19](crossings/README.md#three-counts-with-different-meanings) distinguish the order, communication routes, post-battle replacements and destruction sequence. An engineer unit on a roster provides no proof that a given bridge floated on pontoons. Avoid identifying the Moscow bridge of a similar name with a battlefield crossing.

## Map comparison

For a later atlas comparison, use the 1814 Toll plan (SRC-MAP-RU-001) alongside the [1852 Johnston plate](https://www.davidrumsey.com/luna/servlet/detail/RUMSEY~8~1~317694~90086545%3ABattle-of-Borodino%2C-7-September-181) (SRC-MAP-EN-001). The [Herder plan catalogue](https://maps.hungaricana.hu/en/HTITerkeptar/25730) and [Rickard overview](https://www.historyofwar.org/Maps/maps_borodino_battlefield.html) are leads from line 208. The Herder record and reported 1:40,000 scale await verification.

Compare stable features distributed across each sheet and reserve independent points for checking error. Using the very redoubts under investigation as the only anchors would obscure errors at those works. Record edition, date represented, transformations and local residuals before publishing a geometry.
