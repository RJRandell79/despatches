# Structured historical data

This is the initial data contract, not an immutable schema. All JSON registers except the seed source catalogue are deliberately empty. Do not treat them as a historical baseline yet.

| File | Purpose | Suggested fields |
| --- | --- | --- |
| commanders.json | Individual identities | id, name, originalName, aliases, nationality, sourceIds |
| formations.json | Historically documented organisations | id, name, type, parentId, affiliation, sourceIds |
| appointments.json | Command relationships | id, commanderId, formationId, title, appointmentType, sourceIds |
| locations.geojson | Validated historical geographical features | Feature ID, geometry, name, featureType, confidence, sourceIds |
| sources.json | Source catalogue | id, author, title, type, language, url, reviewStatus, rightsStatus |
| historical-claims.json | Evidence-backed assertions | id, subjectId, property, value, confidence, evidence, uncertaintyId |

Use stable IDs. Each evidence reference should contain sourceId and a precise locator (where one is available); preserve the original-language date or wording if it is material to interpretation. Link disputed alternatives rather than overwriting them. Source IDs referenced by other records must exist in sources.json. Use null or an explicit unknown classification for unavailable information rather than inventing a value. GeoJSON follows longitude, latitude coordinate order.

Future schema and validation tooling should be introduced separately when the data model has been reviewed.
