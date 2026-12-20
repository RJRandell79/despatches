# Research registers

The registers describe the evidence available for 5–7 September 1812. Earlier strength observations appear only as dated comparators. Use the [bibliography](../bibliography.md) to resolve source IDs.

| File | Contents |
| --- | --- |
| [commanders.json](commanders.json) | One person per PER ID. Display names can be incomplete. Rank is the working period reading. Civil, royal and imperial distinctions are separate. Nationality may be null. |
| [unit-returns.json](unit-returns.json) | Selected Borodino roster entries. Each UNIT ID identifies a reported quantity or an unquantified listing, with a parent formation, service label and source locator. |
| [formations.json](formations.json) | Selected parent relationships following the roster headings. Intermediate levels can be missing. Labels preserve national, regional or service designations. Empty labels mean unclassified. |
| [appointments.json](appointments.json) | APT records join people and formations. A dated attestation is evidence on one day only. Null means the source gives insufficient day-level resolution. |
| [responsibilities.json](responsibilities.json) | DUT records refer to appointments. An office remit describes the normal scope implied by a post. Reported duties reflect specific evidence, including rival claims. |
| [historical-claims.json](historical-claims.json) | STR records identify source, date, subject, population, qualifier and value in persons. Range arrays are inclusive. Null dates require a scope note. |
| [sources.json](sources.json) | Catalogue of works. An extract review covers only relevant passages. Rights to reproduce material remain unassessed. |
| [locations.geojson](locations.geojson) | Published modern reference points in longitude, latitude order. Unknown accuracy is null. A relatedRecord identifies the relevant sector or work, without asserting exact coincidence. |
| [gazetteer.csv](gazetteer.csv) | Candidate references from SRC-NOTE-002 and SRC-NOTE-003 with line numbers. A blank coordinate pair means unlocated. Wikidata IDs are leads. Longitude precedes latitude. Keep group points separate from individual works. |
| [archive-reports.csv](archive-reports.csv) | One row per checked catalogue entry. File numbers are separated by vertical bars. Work year is the season, left blank when ambiguous. Report year follows the archive. Scope summarises title metadata. See [report conflicts](../sources/archaeology/reports.md). |
| [map-catalogue.csv](map-catalogue.csv) | One row per map lead. The review column distinguishes direct measurement, catalogue inspection, a study, an illustrated excerpt and an unchecked lead. Blank access URLs refer to supplied PDFs. The link may lead to a study. A blank sourceId leaves only the note as provenance. |
| [toll-picks.csv](toll-picks.csv) | Whole-image pixels on the 3,840 × 3,754 derivative of SRC-MAP-RU-004. Only fit rows estimate the transformation. See the [method and results](../geography/toll.md). |
| [raevsky-sections.csv](raevsky-sections.csv) | Nine ditch profiles in metres from SRC-GEO-019 fig. 14. Depths include cuts below the inferred finished surface. |
| [field-evidence.csv](field-evidence.csv) | Observations of crossings and works. Each row gives its source, locator and open question. Period describes the observation or event, never guaranteed availability. See the [field guide](../geography/README.md). |

The hierarchy is partial and organisational. A parent may represent the nearest catalogued ancestor. The two Spanish detachments share a regimentalGroup key. Each district roster count is a component of STR-025. No parent or child strength should be blindly added to the other.

## Unit returns

Use the [reading guide](../armies/organisation.md). A unitId points to the same unit already present in formations. The formationId groups it under the relevant division or higher headquarters. A count is in the stated measure. A null count means no squadron figure was transcribed. An absent regimentalGuns field makes no claim about guns. Rows cover the Borodino roster as a whole. They do not imply attendance on every day or engagement in combat. The source field identifies the published compilation, not an original archival return.

## Reading the records

Where a biography exists, the person’s profile path is relative to the commanders directory. Birth and death years describe the individual’s lifetime. When birthYearClaims is present, birthYear is the working year for display. Each candidate year has a source ID and locator. Preserve the alternatives when exporting a profile. See the [Russian command study](../commanders/russian/README.md) and U017. The [French profiles](../commanders/french/README.md) distinguish later honours from distinctions held during the study period.

A predecessorAppointmentId links successive holders of the same formation command. It establishes sequence only. Caulaincourt’s July headquarters appointment supplies background to his September service. Dated responsibilities identify reported actions on a particular day.

Resolve a PER ID through every matching commanderId, then look up the appointmentId in responsibilities. Listed posts provide a starting point. Nominal, absent, chef and appointment-only records carry no presumption of effective control. Concurrent, acting, interim and succeeding roles can overlap. Claimed and contested records are alternatives. No appointment implies a continuous date range or physical presence.

Reported and recalculated strength figures describe the source’s numbers. Confidence in recording a number is independent of how accurately it represents attendance. Components are additive only inside that record. A subsetOf relation records inclusion, including rounded totals, and should never trigger addition across records.

IDs are permanent. Append new IDs without renumbering. Run `python3 research/check.py` from the repository root to check the registers and index. Use `python3 research/check.py --write-index` to refresh the [officer index](../commanders/index.md) after edits.
