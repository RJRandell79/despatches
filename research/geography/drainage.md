# Drainage junctions and manuscript damage

21 December 2026 · U022 · [Regional review](regional-review.md) · [Atlas](../../atlas/README.md)

**Decision.** Retain all eight frozen models. Start modern checking at the confined Stonets bends D12 and D13. They avoid both the damaged central cross and the shifting Kolocha bed. Their exact thalwegs remain unknown. The initial [16 readings](../data/drainage-picks.csv) are repeated observations, alternatives and diagnostic marks on the drawing. None supplies an independent modern location. Keep G49–51 and individual summit coordinates unset. No terrain lines, troop placements or dated engineering states have been added.

## Reading the plates

Sources are the supplied 21 December synthesis and SRC-MAP-FR-001, Paramanova and Alexandrovskii, Russian edition, printed pages. Figures are already rotated differently in the PDF. The transforms put north roughly left on 51, 55, 58 and 100, roughly up on 52–54, 59 and 68. On 63 follow the printed arrow. The native WebP has north towards the left. Positions below use pixels from the upper left, x right, y down. Measurements refer to the main panel, excluding enlarged insets.

- **Semyonovsky and Voinka (pp. 89–94, 96–97).** D03 and D04 identify the southern valley outlet. D05 identifies the opposite approach. The authors' cross is a near-perpendicular pattern on opposing banks, not one intersection. Channel migration, pond works and bridge symbols make a single anchor unsafe. The 30–40 m floor locally widens to 60 m. The lower walls are steep. Table 1 note 4 records three widenings with dam remains on a tributary. Do not infer three working dams. The 30 m steep hollow in fig. 51 is interpreted as a possible recent landslide. Compare D14 and D15 but seek evidence of survival before using a scar.
- **Kamenka (pp. 89–90, 97, 132, 141).** The confluence with the Semyonovsky is supported. D01 is a working pick where the southern trough reaches the gorge near paper loss. D02 is a rival fork 197 m away on the trial scale. The earlier [fig. 146 transfer](pressat-network.md) puts D01 around (315,571) and D02 around (349,574), both beyond the 882 × 523 crop. Neither can be certified as a plotted node in that figure. Test modern upstream valley axes and their convergence independently. Distances of roughly 400 m to the ravine and 500 m from Kamenka to the lunettes concern extended features, not radii to a junction.
- **Ognik (pp. 91, 97, 132–133, 187).** D09–10 mark a possible dry valley exit into the Stonets corridor. Fig. 145 shows the floor reaching that corridor east of the Kolocha. A separate direct Kolocha mouth is unproven. The 20–30 m dry floor and the transverse work at D11 are useful for orientation. The description of a two-gun emplacement and three drawn guns cannot establish the number actually firing.
- **Stonets (pp. 93–94, 187).** The quotation on p. 93 calls it a left tributary. The supplied interpretation calls it right, consistent with the east-side approach and downstream arrow in fig. 63. Preserve that conflict. The acute approach, spur and confined road are better identifiers than a bank word. D06–08 distinguish alternate junctions near the split mill channel. For D12–13 compare the paired changes of direction and their order against a dated bare-earth profile. Reserve one bend for checking if the other is ever fitted. Their shared valley limits independence.

## What was measured

[Additional transfers](../data/pressat-drainage.json) use the [same spatial split](regional-review.md) as the previous six plates. Checks count all held-out descriptor matches, including false matches. Similarity estimates are source-image to WebP only.

|Figure|PDF object|Checks within 5 px / total|Median px|RMS px|
|---|---:|---:|---:|---:|
|51|240|15 / 17|0.40|188.53|
|59|262|50 / 52|0.30|142.86|
|63|273|57 / 65|0.33|221.95|
|100|409|237 / 260|0.62|199.85|
|146|558|22 / 29|1.66|259.68|

Fig. 145 (object 555) is a reconstruction with different symbology. No solution passed the six-inlier minimum. Its automatic transfer is excluded. Fig. 146 is available for visual comparison. The established patch transfer remains the reference for the extent test above.

|Paired picks|Separation in WebP px|Equivalent at 8.897 m/px|
|---|---:|---:|
|D03 / D04|0.57|5.1 m|
|D06 / D07|2.64|23.5 m|
|D09 / D10|4.81|42.8 m|
|D14 / D15|3.59|31.9 m|

These separations compare readings from related illustrations. Larger values can reflect different choices along a broad valley. For D01 the original and network models predict locations 107.7 m apart. This is model disagreement. Neither fit is ground truth.

## Sheet and repair model

At 1:14,400 each paper millimetre represents 14.4 m. The [area experiment](pressat-controls.md) uses the mapped extent. Multiplying the full 84 × 78 cm rectangle gives about 135.9 km² before excluding margins and legend. Do not force it to equal the reported 127 km².

Pages 82–84 and figs. 48–49 distinguish seven initial map pieces plus legend from the later strip and insert. Four 30 cm squares nominally span 4.32 km each way, two 20 × 30 cm pieces span 2.88 × 4.32 km and the 20 × 17 cm panel spans 2.88 × 2.448 km. The 7 cm addition spans 1.008 km and the insert 720 × 1,008 m. No individual measured scan scale follows from nominal sizes. Leave KR and the suspect loop outside control. Fig. 100 distinguishes red assembly lines, blue quadrant cuts, yellow damage and black pencil lines. The 11 × 23 cm packet and approximate 10–12 and 23 cm intervals describe fold spacing. They do not specify a displacement field.

|Zone, pp. 140–142|Quantitative test|Treatment|
|---|---|---|
|Central crush|Authors give about 65 m. Nominal 5 mm gives 72 m.|Width of lost detail, unknown translation.|
|Borodino, 12 × 10 cm|Nominal 1.728 × 1.440 km versus reported 1.85 × 1.53 km.|Retain the [two-point sensitivity test](pressat.md). No rigid solution.|
|Semyonovskoye, 10.5 × 6 cm|Nominal 1.512 × 0.864 km versus reported 1.6 × 0.9 km.|At ±2° about WebP (783.5,705.5) the movement would be 20.8 m at D01, 14.4 m at D02 and 17.3 m at D15. Membership and pivot are hypothetical.|
|Gryaz and adjacent legend|4–5 mm overlap gives 57.6–72 m or 6.47–8.09 WebP pixels.|Up the paper is approximately east. No automatic reversal.|
|Battery B, Utitsa and Golovino|No measured shear or overlap magnitude here.|Retain warnings and avoid anchoring to interrupted labels.|

**Local line test.** Two apparent rays from work 5 in fig. 55 were sampled on either side of a disruption. The [script](drainage.py) preserves hand-selected tracks and integer peaks of mean red minus green over five columns. Fit y on x separately and extrapolate to x 547 and 533 respectively. Left minus right gives +8.93 and +10.94 plate pixels (23.0 and 28.2 m equivalent) with slope differences −0.24° and −0.35° in image coordinates. The second extrapolates across a long gap. Different pen strokes, paper loss, uncertain line identity and short baselines preclude a physical rotation estimate. Neither displacement has been applied. A pre-damage matching copy or multiple surveyed controls on each side would enable a stronger test.

## Inventory reconciliation

[Source crosswalk](../data/pressat-index.csv) preserves the supplied sequence as 33 place rows and seven water rows. IDs identify readings. Existing gazetteer links identify candidates and convey no positional control. The p. 231 index has 32 place entries and six water entries. It includes Polibino and omits Putyatino, described separately on p. 123. Keep both pending comparison with the distorted manuscript edge. The name variants Ashchepkovo and Atchenkovo also need checking. The authors' aggregate 11 correct, 15 incorrect and six unnamed cannot be applied mechanically to the combined list. The working categories are 11 matched, 13 other, two generic, six absent and one lost. Rotovo for Makrushino belongs to the 1815 copy. Novo Selnia in the index varies from the prose spelling.

Marks reproduce the supplied house annotations including X and 50?. They are distinct from building counts and pre-battle occupancy. Condition leads retain the supplied interpretations only, including mixed and outline symbols. Polibino condition is unverified. No specific state on 5, 6 or 7 September follows from a post-battle symbol. Page 231 treats the Semyonovsky as unnamed, while p. 97 reports Avragick locally. Moskva is discussed in the text but absent from that index. The seven water entries are a label crosswalk, not a complete drainage inventory. See also [Table 1](../data/pressat-ru96.csv).

## Replay

Run from the repository root with the [regional dependencies](regional-review.md). No private inputs are needed for the first two commands.

```sh
python3 -B research/geography/drainage.py
python3 -B atlas/build.py
python3 research/geography/pressat-regions.py ../istor*.pdf ../IMG_5901.webp --drainage > /tmp/drainage.json
diff -u research/data/pressat-drainage.json /tmp/drainage.json
```

## Settlement register update

The supplied 21 December settlement CSV extends PS01–PS33 in place. The equivalent JSON paste had stray text inside Ratovo. Generate both derivatives from the same rows. The seven PW readings retain their original values. The cataloguing source is SRC-MAP-FR-001, Russian printed edition. Inventory pages identify the start of the description and indexPage identifies the p. 231 entry. These locators were checked against the edition. They do not substantiate every claim in the supplied notes.

Both lists contain 32 settlement entries. With the provisional PS03 spelling link, they share 31. PS20 Polibino appears only in the index and PS22 Putyatino only in the descriptive inventory. The union of 33 is a research register. The count of distinct 1812 sites remains open. Page 231 gives Ащепкова and p. 123 gives Атченково (Ащенково). Preserve the supplied PS03 equivalents alongside both readings. Knyazkovo's type differs between the two lists.

The supplied labelStatus, settlementType, nameRu, damageClass, symbol and notes record interpretations from the CSV. Preserve the earlier conditionLead separately. Do not infer a dated state, troop events or complete building totals. The supplied classes split the earlier 13 other labels into eight swapped and five incorrect. X and absent marks are null in numeric exports. Yelnya retains 50? alongside the supplied numeric 50. Makrushino's Rotovo is confined to label1815 in the research table and qualified explicitly in the interchange files. No new geographical control is implied.

From the repository root, validate or export to new files with Python 3. Numeric IDs 1–33 correspond in order to PS01–PS33.

```sh
python3 -B research/geography/settlements.py
python3 -B research/geography/settlements.py --json ../places.json --csv ../places.csv
```
