# Modern reference relief

The separate **Modern landscape** view uses SRC-MAP-TECH-001. Its shaded surface is produced using Copernicus WorldDEM-30 © DLR e.V. 2010-2014 and © Airbus Defence and Space GmbH 2014-2018 provided under COPERNICUS by the European Union and ESA; all rights reserved.

[Provider and terms](https://dataspace.copernicus.eu/explore-data/data-collections/copernicus-contributing-missions/collections-description/COP-DEM) · [DOI](https://doi.org/10.5270/ESA-c5d3d65) · [N55 E035 source tile](https://copernicus-dem-30m.s3.amazonaws.com/Copernicus_DSM_COG_10_N55_00_E035_00_DEM/Copernicus_DSM_COG_10_N55_00_E035_00_DEM.tif).

Save the GeoTIFF outside Git. Run `python3 -B research/geography/reconstruction/shade.py ../tile.tif` to verify the stored PNG. Append `--write` to regenerate. The script checks SHA-256, point convention, tile bounds and dimensions. It uses NumPy, SciPy, pyproj and Pillow. The derivative stores illumination only. It is not a height grid.

| Candidate | Assessment |
|---|---|
| Copernicus GLO-30 | Modern surface including vegetation, buildings, water editing and fills. EGM2008. The inspected tile has 2400 columns × 3600 rows, 1.5″ by 1″. Bilinear sampling at 30 m on the local grid over 10.5 km gives a range of 173.8–274.8 m before shading. No ground controls added. |
| [FABDEM v1.2](https://doi.org/10.5523/bris.s5hqmjcdj8yo2ibzi9b4ew3sn) | Approximately 30 m. Estimates building and canopy removal from Copernicus. Check datum against the supplied release before comparison. The non-commercial, share-alike terms need separate review before reuse. No samples included. |
| [SRTM 1″ Global](https://www.usgs.gov/centers/eros/science/usgs-eros-archive-digital-elevation-shuttle-radar-topography-mission-srtm-1) | Open distribution, nominal 30 m, EGM96. Radar returns and filled voids need inspection. Do not subtract from GLO-30 before reconciling vertical datums and grid spacing. |
| [Existing profile evidence](../geodetic.md) | The five readings around Utitsa and excavation sections at Kurgan Height have different reference frames. Neither is a control network for a historical DEM. |

At the scale of these grids the floor of a 20–30 m ravine can occupy one sample. Roads, dams, modern woods and restored earthworks can all create false highs or lows. Use broad valley orientation for comparison. Do not infer Gorki’s hollow, the twin summits, individual banks, bridge levels or 1812 contours. Historical relief is qualitative. Terrain modelling remains in 2.6.
