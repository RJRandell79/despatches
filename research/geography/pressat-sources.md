# M02 | Source and date audit

[Diagnostic](pressat.md) · [Catalogue](../data/map-catalogue.csv) · [Bibliography](../bibliography.md) · [Existing sheet history](../sources/cartography/README.md)

Checked 20 December 2026. No connected Google Drive was available. Supplied copies, project records and public catalogues were used. No general redistribution grant was verified for the reproductions. Keep them outside Git. Linked records do not imply permission to host their imagery.

The [complete Russian edition review](pressat-russian.md) revises the M36 attribution, compares both printed bars and distinguishes the 1911 photographic surface from its later tactical overlay.

## One French survey, several witnesses to the paper

Pressat, Chevrier and Regnault, *Plan du champ de bataille des 5 et 7 septembre 1812*, September–October 1812. RGVIA 846/16/3803, sheet 1. The 1815 reduction M24, sheet 2, can document earlier paper condition but cannot independently confirm depicted events. Do not assume the [Vincennes record](https://www.servicehistorique.sga.defense.gouv.fr/node/489037) or SRC-MAP-FR-002 is this sheet.

SRC-MAP-FR-001 (PA) retains the Russian authors Парамонова and Александровский as Paramonova and Alexandrovsky. The supplied English edition credits A. A. **Paramanova** and A. L. **Alexandrovskii**, Peter G. A. Phillips as translator and Jeffrey Wesevich as compiler/editor. Its p. 1 identifies a selection chiefly from chapter four. Cite English and Russian pagination separately. The [2023 Moscow publication](https://heritage-institute.ru/wp-content/uploads/2023/02/istoriko-kartograficheskij-analiz-franczuzskogo-plana-borodinskogo-polya-1.pdf) includes registration work and archival appendices on correspondence and the engineers. No separable full-resolution supplement or coordinate table recovered. Seek the 600 dpi reproduction described on English p. 3, the museum photograph GBM-499, D-1767, no. 31244239, and the authors’ original tie points.

| Supplied object | Version and evidence |
|---|---|
| IMG_5901.webp | 444,494 bytes, 1373 × 1536, user-supplied derivative. No verified upstream scan, capture date or calibration. SHA-256 `d0951381417502232331d95d1cf04495809d99f0b9304ce349cc2a0338ae4915` |
| Plan Pressat Chevrier et Regnault.pdf | 63 pages. SHA-256 `19a814c8ca546d09fb6306286cec1f5f1d7db7902faff55ed5a9e5301d776d80` |
| Borodino-survey-indexed.pdf | 64 pages. Guide precedes the same 63 pages, all corresponding extracted texts match. SHA-256 `fac972cf9ab6f3904defc5df47db7f270628ce21b1246afb31728eed6ae0805b` |

**Orientation and scale.** The WebP shows outer mounting, an interrupted ruled border, north needle above the frame towards the left, the title and signatures at left over a faded key, horizontal and vertical joins, a pale central cross and losses at the lower edge. English pp. 3–5 and 56 distinguish nine assembled sheets including the legend, four main pieces and a later fold pattern of 32 parts. Do not treat all visible lines as original sheet boundaries. In raw coordinates Utitsa is right of Borodino and Gorki above it. The post road runs from the lower part towards the top. These relationships support leftward north before any rotation.

After a clockwise quarter-turn the two large losses now on the left and the central fold agree visually with fig. 53. Figure 53 retains the map frame but changes the outer surround and adds a separate English key, road emphasis, water arrows, names, work numbers and a metric bar. Exact border trimming and any local resampling are unknown. Use `pdfimages -f 63 -l 63 -png "Plan Pressat Chevrier et Regnault.pdf" /tmp/pa` outside Git. Select the 4000 × 2658 colour image, not its mask or a screenshot of the PDF page. In the indexed file use physical page 64.

| Test | Result |
|---|---|
| Manuscript as reported, English p. 3 | 84 × 78 cm, 200 toises per Paris inch, 1:14,400. Nominal long dimension 12,096 m. |
| WebP | Fitted 9.018 m/px and −86.033° after y reversal. Rough long frame span 1430 px would imply 8.46 m/px **if** it corresponded to 84 cm. Margins make this a weak check. No reliable native bar reading. |
| Fig. 53 | Fitted 4.661 m/px and +4.257°. Bar endpoints near (2588,2551) and (2786,2551) imply 800/198 ≈ 4.04 m/px. At the fitted scale the bar represents about 923 m. |

The two orientations differ by about 90.3°. The 15% bar discrepancy could involve editorial resizing, local drawing error or the proxies. Do not force the bar to match. Both fits reuse the same four references. No reproducible historical datum follows from these tests.

## What the plan dates

Gregorian 5, 6 and 7 September correspond to 24, 25 and 26 August Julian (+12 days). Retain intervals. The survey is a post-battle composite. In the following table figures and printed pages refer to the English edition.

| Evidence | 5 September | 6 September | 7 September |
|---|---|---|---|
| Relief and water, pp. 11–16, figs. 8, 10, 13–15 | Valley context for K11. No inference that K01 already stood | Check K19 against crew evidence | K07–10 are route and bridge hypotheses. No exact landing point |
| Land cover, pp. 21–26, figs. 18–23 | Broad cover candidate | No measured overnight clearance | Field and marsh symbols alone cannot date passage or establish trafficability |
| Roads, pp. 27–30, figs. 24–27 | Compare permanent alignments with cadastral plans | Temporary tracks may postdate this day | No time of formation for each new track |
| Buildings, pp. 31–42, figs. 28–41 | Village layouts plausible, later destruction visible | Do not backdate razing | Damage records an outcome, with no hour of loss |
| Works, pp. 45–52, figs. 42–48 | Shevardino ownership change in key | Check staged works against excavation | Arcs and numbered capacities cannot establish actual gun use |
| Camps and views, pp. 53–55, figs. 49–51 | J begins the 5–6 bivouac interval | J near Valuevo, no continuous presence established | C observation claim and K overnight site are separate |

Table 1, p. 16 reports 31 bridges, more than 74 fords, 19 weirs and four mills. Kolocha has nine bridges, eight annotated and eleven fords. K01–05 expand to seven in the current reading. Leave the two unmatched and keep K06, T01–02, movement reports and engineering orders separate under [U006](crossings/README.md). No automatic pontoon attribution. PA pp. 4–5 and 31–42 support contextual reading of the 32 settlements. The reported 11 correct, 15 misnamed and six unnamed remain a source inventory pending full reconciliation. Preserve Shevardina / Schevardina → Fomkino, Aleksinky → Shevardino and the two Chateau labels at Aleksinki and Tatarinovo only on this plan.

## Alternatives and exclusions

- **Land and relief.** Russian PA pp. 186–190, figs. 145–150 distinguish the mobile Kolocha from confined bends of the Voinka and Stonets. Seek the southern rim of the roughly 60 m depression north of Gorki (fig. 147), breaks of slope at tributary mouths and matching ravine heads on independent contours. Reject G51 until the historical channel is resolved. G34 needs a dated dam axis. Test the through-road centreline at a surviving branch against RGADA General Land Survey plans and Economic Notes (English pp. 3, 28 fig. 25, comparison at 1:8,400). No direct cadastral sheet or secure junction coordinate obtained.
- **Russian series.** M03 is a deployment comparison. PA Russian figs. 103–108 suggest related district-plan linework and different works. M05/M27, RNB К 2-Цтр 4/3, 1839, nominal 1:16,800, is the priority independent test. The [reader](https://kp.rusneb.ru/item/reader/topograficheskaya-semka-okrestnostey-sela-borodina) yielded no readable sheet. Retain M28 as an unverified scan relative and M29–30 as assembly material. Check the 55°30′ seam on M31–34 before using Soviet contours. M35 air photos still require sortie IDs. See [1839 and local grids](survey-1839.md).
- **Excavation.** [A1, A2, C and F](../sources/archaeology/README.md) correspond to Solovyov_Impregnable.pdf, Solovyov_Raevsky.pdf, Solovyov_Caulaincourt.pdf and Solovyov_Fortification.pdf (SRC-GEO-019–022). A1 figs. 3, 5 and 14, nine sections and five ditch elements constrain a local minimum sum near 169 m. C fig. 3 and Appendix B distinguish observed cuts, projected boundaries and finds. The local grids miss by 0.93 m in the existing lattice test. Neither an insignia nor a trace fixes the gorge, death point or assault route. F supplies engineering comparisons. A2 English bytes failed PDF parsing here. Consulted [Russian SRC-GEO-017](https://www.borodino.ru/wp-content/uploads/2020/10/11.-Gonyanyj-Solovev.pdf) and retained the existing English p. 9 fig. 6 count of 18 reconstructed symbols separately from six traces and the French eight-gun key. Withhold G22–26 and M26 pending excavation grid ties (U004–005, U023–024).
- **Narrative.** The supplied 510-page Cornell scan cu31924024323242.pdf and Gutenberg share [Foord, 1914](../sources/secondary/README.md), pp. 203–207, 213–214. His map needs its own source history. Keep command duties, appointments, formation returns and crossing claims distinct. None supplies control coordinates.
- **M22 revision.** [Rumsey 13200.087](https://www.davidrumsey.com/luna/servlet/detail/RUMSEY~8~1~317694~90086545%3ABattle-of-Borodino%2C-7-September-181) confirms plate 75, 1:70,000, Alison/Johnston, 1852 atlas. The record's 1812 date describes the subject. No common survey demonstrated.
- **M36.** [Pin 460141286926925831](https://uk.pinterest.com/pin/460141286926925831/) shows hachures, blue lettered blocks and numbered green blocks around the Aleksinki sector. No intact margin, scale, title or OOB key. The initial search yielded no parent sheet. Subsequent comparison with Russian fig. 121 favours the [Khatov family M42](pressat-russian.md), exact edition unknown.
- **M37.** [West Point atlas index](https://dhc.westpoint.edu/atlases/) lists the three situations. [06:30](https://www.emersonkent.com/map_archive/battle_of_borodino_01.htm), [09:30](https://www.emersonkent.com/map_archive/battle_of_borodino_02.htm) and [16:00](https://www.emersonkent.com/map_archive/battle_of_borodino_03.htm) are reproduction leads for one teaching series. No source-control use.
- **M38–39.** [2012 Olszewski](https://uk.pinterest.com/pin/579486677101234308/) and [2007 Napoleon, His Army and Enemies](https://i.pinimg.com/1200x/48/77/d2/4877d20b20b38ca24047e385291e543a.jpg) carry copyright credits. The latter is 669 × 793 despite the URL. Similar colours, bridge labels or arrows cannot establish independence. No upstream references verified.

Confidence follows [methodology](../methodology.md). Established maps to confirmed, probable and disputed retain their names, possible and inferred use estimated with reasoning, unknown remains unknown. Project choices are assumptions. For the picks, existence on the image is observed, identity and location are separate fields, exact 5–7 September dimensions, condition and military access remain unknown unless separately evidenced. No blank historical position has been filled by inference.
