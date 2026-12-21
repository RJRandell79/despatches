# Stonets and lost settlements

21 December 2026 · U022 · [Atlas](../../atlas/README.md) · [Earlier readings](drainage.md)

**Retain the frozen fits.** The acute approach to the Kolocha, the road defile below work 10 and the turn past Gorki identify a reach. Different points on the same turn change its apparent spacing by over 100 m. A fixed valley can contain a shifting channel. No new surveyed position, bridge landing or historical footprint is established.

Page numbers refer to the [Russian study](pressat-russian.md), printed pagination. The [raw register](../data/drainage-picks.csv) adds 15 observations D17–31. M02 rows are native WebP pixels, other rows are embedded figure pixels, all from upper left, right and down. All remain possible, excluded from fitting and accuracy checks.

## Test against the published reconstruction

Use the survey network model (area). Compare against fig. 145 on p. 187 using the [existing convention](geodetic.md), 1034 × 776, north up, church (359,335) assigned to G02, 500 m per 111 px. The blue cross in the atlas holds this reading fixed. The violet ring follows the selected model. The table gives model minus published estimate, east and north in metres. The coordinates are predicted search centres in WGS84. Digits support replay only.

| Pick | Fig. 145 px | Longitude | Latitude | ΔE | ΔN |
|---|---|---:|---:|---:|---:|
| D07 western mouth | 329,395 | 35.81911 | 55.52395 | +202 | −102 |
| D08 channel split | 396,395 | 35.82150 | 55.52405 | +51 | −91 |
| D12 western turn | 645,282 | 35.83936 | 55.52926 | +57 | −19 |
| D13 eastern limb | 870,280 | 35.85777 | 55.52988 | +206 | +41 |
| D31 alternative shoulder | 870,280 | 35.85581 | 55.53051 | +82 | +111 |
| D17 tributary candidate | 904,345 | 35.85605 | 55.52626 | −55 | −69 |
| D18 estate vicinity | 897,430 | 35.85480 | 55.52326 | −102 | −20 |

The reconstruction incorporates historical mapping. Its church proxy, symbol sizes and scale reading limit absolute comparison. The straight chord cancels the common translation. D12–13 measures 1,164 m against 1,014 m. Trying the northern shoulder D31 **after** this comparison gives 1,048 m, still about 138 m from its comparison mark. D13–17 gives 417 versus 330 m and D17–18 gives 343 versus 384 m. No common translation resolves these differences. Preserve both readings. Acquire an independent dated terrain profile across both turns, define each apex by the same valley centreline criterion and reserve the eastern turn for checking.

## Four reaches

1. **Mouth** (pp. 93–94, 97, 187, figs. 59, 63). D06–08 retain competing junctions. The p. 93 quotation calls the tributary left, while the flow arrow and approach favour right. Exclude the mobile Kolocha and mill channels.
2. **Gorki** (pp. 95–96, table 1). D29 and D30 locate search corridors beside the large crossing and near the highway milestone. Verify the temporary track against dismantled houses and the highway. Four bridges, two labelled, five fords, one pond and two dams are inventory counts. Neither a specific retreat crossing nor a milestone transcription follows from these picks. Keep [Toll P14–15](toll.md) separate.
3. **Knyazkovo PS13** (pp. 118, 191). The fork below Kniaskovo and the outline beside the garden are distinct. Test neighbouring forks, the dry dam and the separate dug pond. The description does not uniquely select the first tributary. D18 lies 287 m from G10 and 191 m from G10b. The second distance compares unlike features. Page 191 proposes further work.
4. **Estates** (pp. 121–122, fig. 87). D19 is a possible dam stroke and D20 the park corner by Chateau (PS28). Check the southwest enclosure separately. G12 is a moved settlement. The downstream paired building D21 is the Mikhailovskoye candidate PS17 despite the French Tatarinovo label.

## Other places to inspect

| Record | Evidence and remaining test |
|---|---|
| PS01 Aleksinki D28 | Fig. 55, p. 118. Locate the long garden against the steep bluff. The patch above Chateau only frames the search. Check the Fomkino gully before picking any house. Aleksinky belongs to the Shevardino drawing. |
| PS22 Putyatino D26 | Fig. 49, pp. 84, 123. Two compounds and garden above the legend. Exclude the artificial loop and all inferred ground positions here. Seek estate boundaries and the real Moskva junction. |
| PS29 Kriushino D27 | Added strip, p. 122. Repeat KR from pressat-edge.csv. The [church catalogue](https://sobory.ru/article/?object=43138) records a lost church. Verify the footprint and brook banks before using its reported location. |
| PS21 Psarevo D22–23 | Fig. 81, p. 118. Match both ponds together with the U-shaped building and three proprietors. Check boundary banks independently. Keep FR10 untouched. |
| PS15 Maloye D25 | Fig. 61, pp. 95, 123. Compare the enclosure and high bank with Novoye across the bend. Mill, sand and ford arrows cannot fix the settlement. |
| PS24 Rykachevo D24 | Fig. 83, pp. 118–119. The small pond beside crossed plots is reported to survive. Check its margins and the caption variant Рогачево against Рыкачева before assuming an unchanged centre. |

## Map comparison and independence

- Fig. 103 (pp. 145–147) juxtaposes the district plan and Toll. Their shared settlement pattern makes the district-plan family a useful lead for Uspenskoye and Aleksinki. The authors propose dependence. Count these as related evidence. [M03](https://commons.wikimedia.org/wiki/File:Borodyno_1812_Toll_map_1.jpg) was composed in 1814 and issued in 1838. Keep Toll outside the terrain fit.
- Compare the northern loop in figs. 49 and 121 (p. 162). Repetition in the Khatov family cannot corroborate the channel. Pages 154–160 assign Bol. Sady to the 1815 copy, then corrected Gryaz and Tatarinovo and unnamed Mikhailovskoye to the proposed intermediary M40. Distinguish Khatov M42 from [M04](https://commons.wikimedia.org/wiki/File:1812_Borodino_Khatov.jpeg), catalogued from Bogdanovich, 1859.
- The repository contains catalogue links. The Commons previews opened at 3840 × 3754 and 3840 × 3433 but image capture timed out. Visual comparison here uses the published panels. No fresh Commons pixel correspondences, independently registered estate sheets, wartime aerial frames or fine DEM were obtained. Prioritise an identifiable 1942–43 frame and estate plan covering the Knyazkovo fork and the Gorki turn together.

## Replay

From the root, with the dependencies in [regional review](regional-review.md) and the atlas instructions, run

```sh
python3 research/geography/pressat-regions.py ../istor*.pdf ../IMG_5901.webp --stonets > /tmp/stonets.json
diff research/data/pressat-stonets.json /tmp/stonets.json
python3 -B research/geography/stonets.py
python3 -B research/geography/drainage.py
python3 research/check.py
python3 -B atlas/build.py
node --check atlas/atlas.js
python3 atlas/test_atlas.py ../IMG_5901.webp
```

The [match log](../data/pressat-stonets.json) retains rejected fig. 49 (similarity median 12.46 WebP px). For figs. 61, 81, 83 and 87 the held-out medians are 0.63, 0.74, 0.46 and 0.46 px. Only 18/30, 8/11, 33/37 and 12/18 fall within 5 px. False matches inflate RMS to 236–515 px. Use these overlays for visual inspection only. Check the local feature against the underlying sheet before measuring.

Validation passed for 43 catalogue maps, 15 Toll measurements, eight atlas models, six common checks and browser layouts 1380 × 860 and 393 × 852. All 15 private plates decoded. The private build retains the supplied source images outside Git.
