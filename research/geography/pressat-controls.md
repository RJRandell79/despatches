# Reading the survey networks and testing the map scale

**U022 · Milestone 2.1 follow-up.** The area figures on printed p. 98 support keeping the provisional similarity scales. They cannot locate an individual symbol. The survey diagrams are usable now as image observations. The [existing fits](pressat.md) and all reserved checkpoints remain unchanged.

All references are to the supplied Russian SRC-MAP-FR-001, [edition and digest](pressat-russian.md). Use Russian printed pages throughout. English figures have different numbers. The findings below supplement the earlier search for numerical coordinates.

## Which points do the illustrations record?

| Figure | Printed / PDF page | Native pixels | What to measure |
|---|---|---|---|
| 44 | 74 / 75 | 829 × 913 | Proposed plane-table traverses. The key separates main and supplementary stations, reference points, connections and sightings towards bell towers. The authors propose the two Smolensk roads as principal routes (pp. 74–75). |
| 46 | 76 / 77 | 1034 × 1038 | Modelled sighting lines to visible landmarks from outside the central combat zone. A ray intersection can be a target. It need not be a table station (pp. 76–77). |
| 47 | 78 / 79 | 950 × 846 | Physical punctures observed under magnification and plotted by the authors. They expressly allow later handling as a cause for some marks. Their concentration in broken terrain and Utitsa Wood is discussed on p. 79. |
| 146 | 188 / 189 | 882 × 523 | Modern registration network on a partial sheet. Visible junctions recover the graphic layout. The picture supplies neither a point-by-point modern coordinate table nor the transformation settings. Fig. 147 illustrates one feature north of Gorki. |

The first fourteen [sample picks](../data/pressat-network-sample.csv) record symbol centres or line junctions in each independent raster, x right and y down from the upper left, estimated to whole pixels. To repeat, use e.g. `pdfimages -f 189 -l 189 -png russian.pdf /tmp/pa189` and select the matching dimensions. Repeat for the PDF pages above. Use the embedded image, including margins, without rotating. The word “western” in screen descriptions means image left only. IDs do not assert correspondence between figures. The sample is a feasibility test, not a station count.

The [network trial](pressat-network.md) adds nine readings and tests this proposal. Original plan for the pass follows. First, locate the same unambiguous drawing features on either side of each repair in the figures and the working reproduction. Register each illustration separately, with unused image checks. Compare the projected model points to the observed punctures. Independently identify the corresponding terrain on surveyed imagery before assigning world coordinates. A modelling decision shared by figs. 44 and 46 cannot confirm a historical station twice. Using fig. 146 to reproduce the authors' alignment would also disqualify those same points as independent tests of it. Keep works, crossings and FR05–10 out of fitting.

## Upper Gorki and the new framework

SRC-NOTE-007 lines 63, 184 and 310–332 led to a closer reading of Chapter 4. PA p. 108 proposes the New Smolensk road as the principal traverse. Page 134 states that **the hill of upper Gorki battery 11 served as a survey reference**. The authors also associate it with Kutuzov's opening observation point. This is stronger evidence for the hill than an arbitrary road junction. It does not tell us where the instrument stood on the hill.

PA46-4 records the convergence of coloured rays at the road below the Gorki lettering, about (862,135) in the 1034 × 1038 image. Recheck in the native crop x 764–1033, y 0–219. The nearby red dot to the east is a different mark. Keep four distinct references:

- PA46-4 is an estimated image pick on a model. Its exact relation to the instrument remains unknown.
- R11 is the historical upper battery observation. G26 covers two batteries.
- FR02/G03 is our village proxy. Replacing it with the ray junction would change the experiment.
- The hollow north of Gorki in fig. 147 is a separate modern registration candidate.

PA p. 186 also identifies surviving pre-battle boundary banks at Psarevo, Shevardino and Yelnya (framework line 319 cites p. 187). Look for a distinctive bend or intersection on the old and modern surfaces. Avoid selecting an arbitrary point along a bank. Psarevo and Shevardino already serve as checks, so reserve other sectors for validation if fitting nearby features in a future trial. The framework's village coordinates repeat the gazetteer proxies. The Raevsky monument, railway settlement and Retromap viewport centre in lines 25 and 43 supply no station tie. Its error estimates in lines 354–370 are planning assumptions. Retain the measured residuals in [the first trial](pressat.md).

## A whole-sheet test from Chapter 4

PA p. 11 gives the extent as 127 km². On p. 98 the five mapped classes sum to the same figure. These are linked readings of the survey. The cadastral comparison in Table 2 is a separate series. In particular the printed plan woodland share is 40.9% in the table, 40.5% in the prose on p. 99 and about 40.94% from 52/127. The written-source comparison for 1812 is 40.7%. Retain these distinctions.

| Plan class, p. 98 | km² |
|---|---:|
| Forest and timber woodland | 7 |
| Other woodland and scrub | 45 |
| Settlements and kitchen gardens | 2 |
| Arable and other open land | 53 |
| Floodplains and meadows | 20 |
| **Total** | **127** |

The [calculation](pressat-area.py) uses six visual corners per reproduction. Follow the terrain frame around the title and legend recess. Include damaged areas inside the frame, exclude the modern key and margins. Inspect at 686 × 767 (WebP), 980 × 886 (English fig. 53, left crop of a one-third preview starting at 0,0) and 820 × 743 (Russian fig. 48, left crop of a half-size preview starting at 0,0). The script converts these readings back to native image units and uses polygon area times the square of the scale. No rescaling of the working map was performed.

| Reproduction | Scale implied by 127 km² | Area at fitted scale | Area at printed bar |
|---|---:|---:|---:|
| WebP | 8.897 m/px | 130.48 km² | — |
| English fig. 53 | 4.670 m/px | 126.51 km² | 95.06 km² |
| Russian fig. 48 | 8.351 m/px | — | 96.32 km² |

The English fitted area falls within 0.4% of the published total. The WebP result is 2.7% high. Moving each of the six English corners by ±1 preview pixel per axis in every combination gives 125.82–127.19 km² at the fitted scale and 94.55–95.57 km² at the bar scale. This sensitivity test covers corner choice only. It assumes a uniform scale and that the published total covers the same frame. It cannot identify the cause of the bar discrepancy or establish local accuracy. The six WebP checks still give **279.5 m RMS**.

## Inventory check and limits

[Russian Table 1 transcription](../data/pressat-ru96.csv) preserves 14 watercourse rows from p. 96. Empty cells mean blank in print. The second bridge field counts explicit Pont annotations. The rows give 31 bridges, 10 annotated, more than 74 fords and four mills. The pond total is 15 or 18 including the three Semyonovsky tributary widenings with dam remnants (note 4). Other Kolocha tributaries include the Chubarovsky and Kudinsky ravines (note 2).

**U006.** The dam column (плотины, English “weirs”) adds to **20**, against **19** in the printed total in both editions. Note 3 identifies one breached Voinka dam near Borodino. Excluding it would reconcile the arithmetic, but the authors do not explicitly say they did so. Preserve the discrepancy. PA p. 186 also mentions roughly 50 water-control structures in the context of registration (framework line 318). The counting basis is unclear. Keep this separate from Table 1. This is separate from the nine Kolocha bridges versus seven in the prose. No physical site or date-specific usability follows from the totals.

For later extraction, distinguish plan measurements from the comparative material on pp. 85–97 (terrain and water), 98–113 (land and routes), 114–126 (buildings and survey criteria), 127–138 (works and batteries) and 139–142 (damage). For example, p. 141 reports approximately 5 mm of central fold damage as 65 m. At nominal 1:14,400 the conversion gives 72 m. Neither figure measures displacement across the fold. This audit samples the quantitative evidence and does not digitise those layers.

Run `python3 research/geography/pressat-area.py` from the repository root. The standard-library checks validate the table arithmetic including the published discrepancy, sample metadata and pixel bounds. The source PDF is unnecessary for replay.
