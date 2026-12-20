# What the complete Russian edition changes

[Milestone 2.1](pressat.md) · [Source audit](pressat-sources.md) · [Map catalogue](../data/map-catalogue.csv) · U022, U006

The supplied PDF is the 2023 Moscow monograph already catalogued as SRC-MAP-FR-001 (PA), ISBN 978-5-86443-410-9. It adds evidence to the English selection without adding another survey. References below use printed pages. Add one for the PDF viewer in the main text. Figure 48 is the wide plate immediately before printed p. 81, at PDF page 81. The other wide plate, PDF page 25, is a regional sheet at 1:500,000 (fig. 8). Several numerals in extracted captions are corrupt. Read them from the page image.

## Sheet register and dependence

| ID | Witness | What the authors establish or propose |
|---|---|---|
| M40 | Undated RGVIA 846/16/3803 sheet 3 | PA pp. 155–158, figs. 113–117. North up. The authors call it PShR-1823 and propose an engraving intermediary derived from M24. The date and purpose are inferred. |
| M41 | J.-M. Hacq, plate 6, French Buturlin | PA pp. 160–161, 164, figs. 119–120. Shares the M40 terrain lineage. Separate deployment interpretation. |
| M42 | A. I. Khatov, plate 4, Russian Buturlin, St Petersburg, 1823–24 | PA pp. 160–164, figs. 119, 121–122. Shares M40 terrain. The flèches resemble Toll's version. M04 is a related reproduction lead. |
| M43 | Borodino museum photograph, D-1767, state catalogue 31244239 | PA pp. 181–185, figs. 138–144. The 1911 photograph carries added dispositions associated with the 1912 centenary. The authors could not verify the exhibition history from accession records. |

The distinction matters when comparing positions. Figure 134 (p. 178) separates the French survey and copies from the cadastral tradition behind Toll. The centenary overlay combines both. PA p. 184 describes adjustments to fit the terrain, including an artillery symbol north of the mapped redan and a 90° change at the Ognik. Treat the ink, watercourse highlighting and photographed surface as separate observations.

**M36 revision from unidentified to probable Khatov family.** Compare [the crop](https://www.pinterest.com/pin/460141286926925831/) with the complete plate in fig. 121 (printed p. 162, PDF 163). In the 886 × 789 embedded image inspect x 295–555, y 343–575 from the upper left. Look for the three slanted bars at the river bend, the adjacent split blue group, the pairs of narrow dark columns south of Aleksinki and the stepped groups beside the ravine. Their sequence and spacing agree. The crop lacks title, imprint and edges. The colouring differs. The [M04 record](https://commons.wikimedia.org/wiki/File:1812_Borodino_Khatov.jpeg) assigns 1824 but cites Bogdanovich's 1859 volume. Do not identify the particular impression, assign the crop to Toll or count it as independent terrain evidence.

## Scale and condition

Page 81 describes a 600 dpi working scan. The supplied 238-page PDF (29,985,069 bytes, SHA-256 `0ff3c7602541462ea1e003d28ad16e19a9d4b283a073a9f370c20685c1a5411e`) has no embedded files. Its annotated fig. 48 is 2213 × 1486 including the key. Neither the full scan nor a GIS control export is supplied. Keep the PDF and extracted images private.

| Object | Conflicting readings | Decision |
|---|---|---|
| M02 original | 84 × 78 cm on p. 81, 84 × 76 cm in fig. 109 on p. 151 | Both retain the 84 cm long dimension. Unknown frame convention. No aspect correction. |
| M24 copy, sheet 2 | p. 152 gives 1:28,200 and a half reduction. Fig. 134 gives 1:28,800, consistent with doubling 14,400. | Keep both. Check the toise and verst bars on fig. 112 or the original. |
| M40 copy, sheet 3 | p. 156 compares scale to M24, fig. 134 gives 1:30,000 | Check its own verst bar. Do not transfer the sheet 2 scale. |

**Bar test.** Extract the colour images with `pdfimages -f 81 -l 81 -png russian.pdf /tmp/ru` and the equivalent command for physical page 63 of the unindexed English study. Use the entire image including the key. Run `python3 research/geography/pressat-editions.py` to replay the stored integer readings without either PDF. Divide horizontal map frame width near the bottom by the length of each bar, then multiply by 800 m. This compares the same printed feature at different reproduction sizes. It does not measure the distance between surveyed endpoints.

The implied widths agree within about 1%. Tick selection alone can explain that difference. Both give roughly 11.2 km compared with about 12.9 km using our English fit. Uniform resizing cancels from this ratio. The discrepancy therefore cannot be explained by uniform resizing of the English plate alone. Shared editorial calibration, differential resizing, drawing distortions and provisional ground references remain open. Keep the existing matrices and residuals unchanged.

**Repair priority.** PA p. 142 reports that the main damage was already visible in 1911. The date of individual repairs remains uncertain. The 87 × 80 cm photographic object in fig. 139 comprises four mounted pieces and has its own joins. Use it to compare damage. To test earlier continuity, request sheet 2 dated 5 March 1815 and compare surviving road and drainage strokes across each tear. Allow for copied simplification and corrections. Do not use the copy to set an absolute position.

[Survey diagrams and Chapter 4 area check](pressat-controls.md) distinguish the modelled traverses, physical punctures and modern registration. The reported 127 km² supports the fitted scale over the printed bars.

## Control and identity decisions

- **Maloye.** PA pp. 121, 123 and 231 assign the French word *Maloe* to Goroshkovo. Actual Maloye has no name on the manuscript. PA describes a fold, mill and downstream ford on the Kolocha. This supports the identity test for K08, not exact coordinates. Keep G15 separate. The editorial names on fig. 48 may differ from the original ink.
- **Gorki.** PA pp. 186–191, figs. 145–150 show the authors' registration network and comparison with relief. Fig. 147 supplies three views of the roughly 60 m depression. Check the south rim against imagery before picking a consistent point. Fig. 149 illustrates partial agreement at smaller gullies. The authors also identify an incised slope edge near Gorki missing from their digital base. A 2 m contour interval cannot certify plan accuracy. No new tie point enters either fit.
- **Dates.** Appendix 1 (pp. 194–213) concerns map supply. Appendix 2 (pp. 214–216) lists Pressat, Chevrier and Regnault on assignment on 24 September 1812. This entry alone gives neither a work site nor a survey date for any feature. Appendix 3 (pp. 217–229) points to SHD/DAT GR 9 YG 94, 40 and 96 respectively. The bilingual list on p. 231 is an index to sheet-specific readings, not a global alias table.

Review limited to the source, controls and scale of Milestone 2.1. No raster published, geographical features moved or tactical layers added.
