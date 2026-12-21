# Despatches — Phase 2: Historical Battlefield Reconstruction

**Repository** · [RJRandell79/despatches](https://github.com/RJRandell79/despatches)  
**Historical period** · 5–7 September 1812, Gregorian calendar  
**Location** · Borodino, Russian Empire  
**Working branch** · `feature/battlefield-reconstruction`

## 1. Project objective

Reconstruct the landscape in which the Battle of Borodino took place over three days. Build an interactive research atlas that can eventually supply the terrain for a deterministic browser-based simulation with delayed communications, subordinate commanders, limited visibility and imperfect intelligence.

The geographical database should support historical exploration, scenario reconstruction, military movement, artillery range, sightlines and courier routing. Preserve source traceability and uncertainty throughout.

**Execute Milestone 2.1 only in this session.** The remaining milestones describe the intended scope of Phase 2. Present the initial alignment and its limitations for review before large-scale digitisation. Keep combat mechanics, artificial intelligence, unit movement, courier behaviour, fog of war and playable scenarios outside this milestone.

## 2. Review existing research

Review the repository, its instructions, relevant branches and open pull requests. Read the research methodology, bibliography, uncertainty register, gazetteer, geographical datasets, orders of battle and commander records. Examine the existing map alignment experiments, crossing records, archaeology, fortification reconstructions and 1839 survey research.

Start with `research/geography/README.md`, `alignment.md`, `toll.md`, `survey-1839.md` and `crossings/README.md` in the geography directory. Reproduce the Toll experiment and inspect the existing checks before changing their inputs.

Retain identifiers, citations and competing interpretations. Record any revision and the evidence that prompted it. If the foundation pull request remains open, base the new working branch on its latest relevant head and document the dependency. Reuse the working branch if already present. Commit reviewable changes and leave merging into `main` for explicit approval.

## 3. Principal historical sources

### 3.1 Pressat, Chevrier and Regnault

Use the French post-battle survey as the principal historical terrain reference. Establish what each feature can tell us about 5, 6 and 7 September separately. The original scale is reported as 1:14,400. Check scale and orientation independently on each reproduction.

Consult *Historical and Cartographic Analysis of the 1812 French Map of the Borodino Battlefield*, by A. A. Paramanova and A. L. Alexandrovskii, from the 2023 Russian study. Peter G. A. Phillips translated the text and Jeffrey Wesevich compiled and edited the English edition. Reconcile spelling variants with `SRC-MAP-FR-001`.

| Supplied material | Use |
|---|---|
| `Plan Pressat Chevrier et Regnault.pdf` | English study and figure references |
| `Borodino-survey-indexed.pdf` | Navigable copy of the same study. Cite the printed pages. |
| `IMG_5901.webp` | Supplied reproduction of the French plan. Inspect its margins, compass, title, legend, folds and sheet joins. |

Record the WebP’s native dimensions and provenance. The visible north arrow points towards the left edge. Verify this against identifiable features before rotation. Preserve the original pixel grid. Compare the image with the annotated Figure 53 and check for rotation, cropping and editorial changes. Treat these as related versions of one survey. Seek the highest-resolution archival reproduction, the original Russian publication and its supplements. If a file is unavailable, report the gap and proceed with suitable material.

| Figures | Research use |
|---|---|
| 1, 52 | Sheet assembly, topographical discrepancies, folds, repairs and losses |
| 8, 10 | Elevation and drainage |
| 13–15 | Cavalry crossings, bridge views and middle Kolocha crossings. See also Table 1. |
| 18–23 | Woodland, marshes and agriculture |
| 24–27 | Roads, tracks and bridge pairs |
| 28–41 | Settlements, buildings and their condition |
| 42–48 | Symbols, defensive works and firing arcs |
| 49–51 | French positions, bivouacs and headquarters |
| 53 | Complete annotated plan with English key |

### 3.2 Russian maps and archaeological research

Compare Toll’s plans composed in 1814, the 1839 survey material, Russian military topographical maps and eighteenth-century General Land Survey records. Trace the [unidentified Russian map extract](https://pin.it/7kRMqJdPU) to its full sheet and assess whether it derives from Toll or another known source.

Review the existing research on the following publications. Use excavated sections and find distributions to constrain geometry. Record where the published outlines depend on interpretation.

- D. B. Solovyov, *An Impregnable Fortress or a Feeble Fortification?*
- M. I. Gonyany and D. B. Solovyov, *The Raevsky Battery as an Artillery Position*.
- D. B. Solovyov, *The Mystery Surrounding the Death of Auguste Caulaincourt*.
- D. B. Solovyov, *Russian Field Fortification in the Era of the Napoleonic Wars*.

### 3.3 Additional cartography and discovery

- [Johnston’s 1852 map](https://www.davidrumsey.com/luna/servlet/detail/RUMSEY~8~1~317694~90086545:Battle-of-Borodino,-7-September-181), plate 75, 1:70,000.
- [West Point atlas](https://dhc.westpoint.edu/atlases/). Locate the 06:30, 09:30 and [16:00 situations](https://www.emersonkent.com/map_archive/battle_of_borodino_03.htm).
- [Olszewski’s 2012 map](https://pin.it/6HUHDSAej).
- [Napoleon, His Army and Enemies, 2007](https://i.pinimg.com/1200x/48/77/d2/4877d20b20b38ca24047e385291e543a.jpg).

Treat modern tactical illustrations as leads. Check their original sources before counting apparent agreement as corroboration. Search connected Google Drive where available for relevant maps, papers, engineering documents, books and contemporary accounts. Search in French, Russian, English and German as appropriate. Record publication details, pages, figures, archive references, access and reuse conditions. Keep private files and restricted reproductions out of the public repository unless redistribution is authorised.

## 4. Reconstruction stages

### A. Coordinate system and historical map alignment

Use WGS84 longitude and latitude for interchange. Compare WGS84 / UTM zone 36N with a local projection centred on Borodino. Document units, axis order, origin, orientation, conversion and round-trip tests for the projected and simulation coordinates.

Propose a boundary covering Fomkino, Valuevo, Aleksinki, Shevardino, Doronino, Borodino, Gorki, Semyonovskoye, Utitsa, Bezzubovo, Novoye, Maloye, Maslovo, Knyazkovo, Tatarinovo and Psarevo. Include the Moskva, both Smolensk roads and sufficient space for approach and withdrawal routes.

Investigate churches, confluences, historic road junctions, archaeological features, persistent terrain and stable settlement sites. Check reconstruction, relocation, river migration and naming errors. Identify exactly what point each symbol represents.

1. Record source version, dimensions, native pixel origin and axes, unmodified pixel picks, reference coordinates, evidence and reliability.
2. Reserve geographically distributed checkpoints before fitting. Keep disputed bridges and battery outlines available for independent examination.
3. Start with a similarity transformation. Compare affine and local or piecewise alternatives only where the evidence supports them. Evaluate performance on held-out points.
4. Use Figures 1 and 52 and printed page 58 to identify displaced pieces around Semyonovskoye, Borodino, lower Gorki, Raevsky and Gryaz. Test their local offsets and rotations. Flag areas where control is insufficient.
5. Publish parameters, residual vectors, fit and checkpoint errors in metres, sample sizes, coverage and limitations. Explain which questions each alignment can resolve.
6. Preserve raw observations alongside derived geometry. Leave unsupported locations unset. Document every processing step so another researcher can reproduce the preview.

### B. Rivers, streams and drainage

Trace the Kolocha, Moskva, Voinka, Stonets, Semyonovsky stream, Kamenka, Ognik ravine, Yelenka, Utitsa stream, tributaries and drainage channels. Record course, width, depth, bank gradient, floodplain, seasonal condition, crossing suitability and later changes where supported. Distinguish natural drainage from ponds, dams, causeways, weirs, marshes and deliberate inundation.

### C. Bridges, pontoons and fords

Reconcile Table 1 with individual symbols and accounts. The study reports 31 bridges, more than 74 fords, 19 weirs and four mills across the surveyed area. The Kolocha row reports nine bridges, eight annotated, and eleven fords. Resolve the gap between the inventory and the seven structures readily accounted for in the prose without inventing missing sites.

Investigate the pairs west of Fomkino and south of Valuevo, Aleksinki, Redachi Wood, the Borodino mill dam, the pile bridge and adjacent floating bridge, the Stonets, Novoye, Maloye and the Voinka near Bezzubovo. Cross-check existing K and T records.

Distinguish a physical structure from a crossing event, movement report or engineering order. Record construction, engineers, location, dismantling, destruction, repair, replacement and date-specific usability by infantry, horses, guns and wagons. Require specific evidence before identifying a pontoon structure.

### D. Roads and communications

Reconstruct both Smolensk roads, postal routes, permanent roads, village tracks, agricultural and woodland paths, temporary military roads, artillery access and supply routes. Build a connected network with documented junctions and crossing points. Record width, surface, slope and seasonal suitability when known. Separate pre-existing roads from tracks created during fighting.

### E. Settlements and buildings

Reconcile the study’s 32 settlements, including eleven judged correctly named, fifteen misnamed and six unnamed. Retain original Russian and French labels, transliterations, aliases, modern names and stable identities. Check the plan’s *Aleksinky* against Shevardino and *Shevardina* against Fomkino.

Record limits, dwelling counts, churches, estates, mills, orchards, gardens, outbuildings and access. Date damage, burning and dismantling where possible. Distinguish original structures from replacements and memorials.

### F. Woodland and agricultural landscape

Decode land-use markings against cadastral surveys. Distinguish mature, dense and sparse woodland, edges, scrub, regrowth, orchards, arable land, meadows, grazing, marshes and wet or cleared ground. Prioritise Utitsa, Maslovo, Shevardino, the flèches, northern Borodino and uncertain movement corridors. Check evidence of change before using modern boundaries.

### G. Elevation and terrain

Evaluate suitable modern elevation data against historical heights and relief. Record native resolution, vertical datum, accuracy, vegetation effects and processing. Check the Great Redoubt, Shevardino, Gorki, both Utitsa summits, Semyonovsky ravine, Kamenka valley, Ognik, the northern Kolocha banks and French gun positions.

Identify changes from roads, railways, farming, quarrying, buildings, memorials, reconstructed works and later military activity. Produce terrain, contours, slopes, shaded relief, profiles and preliminary visibility tests. Report uncertainties carried through interpolation.

### H. Fortifications and artillery positions

Record each work separately. Prioritise Shevardino, Sorbier and Foucher, the southern and northern Bagration lunettes and rear redan, Raevsky, Ognik, the Borodino bridgehead and infantry trenches, both Gorki batteries, right-flank works, Maslovo, abatis and Beauharnais’s positions.

Capture footprint, orientation, face and flank lengths, parapets, ditches, entrances, gorge, palisades, wolf pits, platforms, firing sectors, construction, damage, archaeology and restoration. Keep survey annotations, estimated capacity and actual gun deployment separate. Investigate the eight-gun legend and eighteen-gun reconstruction for Raevsky. Preserve competing interpretations of the gorge and French, Saxon and Polish assault routes. Distinguish field measurements from engineering norms.

### I. Headquarters and observation

Trace Napoleon’s headquarters on 5–6 September, his command and observation positions on the 7th and his overnight site. Check J, C and K in Figure 51. Investigate Kutuzov, Barclay de Tolly, Bagration, Eugène and other corps headquarters. Record time windows, elevation, sightlines, routes, distances and communication obstacles. Represent movement and uncertainty.


## 5. Temporal reconstruction

Use these Gregorian reference points for exploration. Keep event times as intervals where the evidence is uncertain.

| Date | Times and situations |
|---|---|
| 5 September | Morning defences, afternoon approach and Shevardino fighting, evening aftermath |
| 6 September | Morning reorganisation and evening preparations |
| 7 September | 05:00 pre-battle, 06:30 opening, 09:30 assaults, 12:00 midday, 15:00 afternoon attack, 16:00 later dispositions, 18:00 closing stages, night withdrawal preparations |

Track changes to bridges, works, settlements, woodland, roads and accessibility. Store alternative sequences where accounts conflict. Preserve original calendar dates and record conversions.

## 6. Geographical database

Use GeoJSON for vector interchange, suitable georeferenced raster formats for elevation and structured CSV or JSON for evidence. Adapt the following layout to existing conventions and avoid duplicate datasets.

```text
research/
  geography/
    methodology/
    cartography/
    georeferencing/
    elevation/
    hydrography/
    crossings/
    roads/
    settlements/
    land-cover/
    fortifications/
    headquarters/
    visibility/
    reconstruction/
  data/
    geography/
      control-points/
      transformations/
      terrain/
      hydrography/
      crossings/
      roads/
      settlements/
      land-cover/
      fortifications/
      headquarters/
      historical-states/
tools/
  geography/
    import/
    alignment/
    validation/
    export/
atlas/
  index.html
  src/
  styles/
  assets/
```

Each feature should support a stable ID, type, names, aliases, geometry where known, source references, time validity, positional uncertainty, confidence, reconstruction method, alternatives and notes. Keep historical observations separate from future simulation parameters such as movement penalties.

## 7. Confidence and uncertainty

Extend the existing vocabulary consistently. Map these terms to project conventions where necessary.

| Status | Meaning |
|---|---|
| Established | Strong corroboration |
| Probable | Good evidence with limited uncertainty |
| Possible | Plausible interpretation |
| Disputed | Conflicting evidence |
| Inferred | Derived through historical or geographical reasoning |
| Unknown | Insufficient evidence |

Assess existence, identity, location, dimensions, condition, date and military accessibility independently. A bridge may be well documented while its landing points remain unknown. Link outstanding disputes to the uncertainty register.

## 8. Interactive historical atlas

From Milestone 2.2, develop a lightweight browser atlas with smooth pan and zoom, historical overlays, opacity controls, layer visibility, settlement search, feature selection, source inspection, distances, coordinates, scale and north indicator. Add time selection, confidence filtering, side-by-side or swipe comparison, control points and residual vectors as data becomes available.

Use a restrained nineteenth-century military atlas style with warm ivory, engraved linework, subdued woodland, blue waterways, fine hachures, readable typography, subtle relief and period-inspired symbols. Check legibility and touch controls on desktop and mobile, including iPhone 16.

For future tactical overlays use French blue `#31558A`, Russian green `#426847` and unidentified grey `#85847D`. Include symbols and outlines so allegiance remains readable without colour. Preserve national identity, military establishment and documented uniform details independently.

## 9. Validation and reporting

Automate checks for coordinate validity, polygon topology, duplicate IDs, broken source references, name conflicts, network connectivity, unexplained river crossings, temporal consistency, missing confidence assessments, transformation residuals and elevation provenance. Run existing project checks and document commands, inputs and results.

Report sources examined, maps catalogued and aligned, settlements identified, crossings documented, works reconstructed, errors, unresolved disputes and missing evidence. Distinguish counts of observations from counts of distinct features. Trace significant conclusions to their sources.

## 10. Milestones

| Milestone | Reviewable result |
|---|---|
| 2.1 | Source audit, coordinate framework and initial map alignment |
| 2.2 | Interactive atlas foundation |
| 2.3 | Rivers, drainage, bridges and fords |
| 2.4 | Roads and settlements |
| 2.5 | Woodland and historical land use |
| 2.6 | Elevation and terrain |
| 2.7 | Fortifications and archaeological reconstruction |
| 2.8 | Headquarters and visibility |
| 2.9 | Historical landscape changes |
| 2.10 | Consolidated reconstruction and validation |

## 11. Immediate assignment — Milestone 2.1

1. Review the repository and reproduce the existing geographical baseline.
2. Catalogue the supplied maps and documents, recording which share a source.
3. Seek higher-resolution originals and record any gaps in access or provenance.
4. Propose a battlefield boundary and explain its coverage.
5. Choose coordinate systems and document forward and inverse transformations.
6. Publish candidate control points, rejected points and held-out checkpoints with reasons.
7. Fit an initial alignment to the Pressat plan. Keep raw and transformed measurements reproducible.
8. Compare with Toll and modern references. Account for displaced fragments and unreliable names.
9. Quantify errors in metres. Explain which sectors support interpretation and which need more evidence.
10. Produce a visual preview with north, scale, source attribution, fitted points, independent checks, residuals and damaged areas. Show uncertainty even if only a partial alignment is defensible.
11. Commit the research, data, scripts and validation results. Provide the branch or pull request link, reproduction instructions, preview, limitations and recommendations for Milestone 2.2.

**Stop for review after Milestone 2.1.** If the available controls cannot support a defensible fit, deliver the attempted alignment as a diagnostic result and identify what additional evidence would resolve it.
