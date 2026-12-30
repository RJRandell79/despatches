"""Compile the battlefield studies from native M02 and Russian figure pixels."""

import argparse
from collections import Counter
import csv
import json
from pathlib import Path

from shapely.geometry import LineString, Point, Polygon, mapping, shape
from shapely.geometry.polygon import orient
from shapely.validation import explain_validity

from drainage import apply, plates
from registration import DATA, read
from pressat import forward, inverse

ROOT = DATA.parents[1]
BASE = DATA / "geography"
MODEL = json.loads((DATA / "pressat-network.json").read_text())["groundModels"]["area"]
A, B = (complex(*MODEL[k]) for k in ("a", "b"))
SOURCE = "SRC-MAP-FR-001"
KINDS = {
    "HY": "river stream channel ravine gully hollow pond",
    "WA": "pond marsh",
    "BN": "bank hedge crest",
    "HQ": "site",
    "RD": "road old post temporary track",
    "ST": "village",
    "BL": "burned intact outline church structure",
    "WD": "wood scrub timber coppice sparse thicket",
    "AG": "garden meadow arable field",
    "FT": "work abatis",
    "RL": "slope scarp rise kame swale shoulder",
    "CR": "bridge pair crossing dam ford",
    "UZ": "warning",
}
POLYGONS = "hollow pond village wood scrub timber coppice sparse thicket marsh garden meadow arable field warning church intact".split()
DISPUTED = {
    "HY05",
    "HY07",
    "HY13",
    "CR05",
    "FT06",
    "FT02a",
    "FT02",
    "BLK01",
    "ST12",
    "FT16",
    "FT17a",
    "HY31",
    "HY32",
    "HY41",
    "ST20",
    "ST21",
    "ST25",
    "BLKR",
    "CR41",
    "CR47",
    "CR50",
    "HY18",
    "HY19",
}
# One open end per listed index. All others must meet another route.
LIMITS = {
    "RD02": [-1],
    "RD04": [-1],
    "RD07": [-1],
    "RD08": [-1],
    "RD09": [-1],
    "RD10": [-1],
    "RD13": [0],
    "RD14": [0, -1],
    "RD19": [0],
    "RD20": [-1],
    "RD21": [0, -1],
    "RD22": [-1],
    "RD23": [0],
    "RD27": [-1],
    "RD28": [-1],
    "RD29": [-1],
    "RD30": [0],
    "RD31": [0],
    "RD32": [-1],
    "RD33": [-1],
    "RD34": [-1],
    "RD35": [-1],
    "RD38": [-1],
    "RD39": [0, -1],
    "RD40": [0, -1],
    "RD41": [0, -1],
    "RD42": [0, -1],
    "RD43": [-1],
    "RD44": [-1],
    "RD45": [-1],
}


def extra_plates():
    data = json.loads((DATA / "pressat-central.json").read_text())
    data.update(json.loads((DATA / "pressat-south.json").read_text()))
    # 90 is an annotated synthesis, 91 has a poor held-out match.
    matches = json.loads((DATA / "pressat-northeast.json").read_text())
    for key in ("65", "71", "72", "86", "96"):
        item = matches[key]
        fit = item["similarity"]
        assert fit["medianPx"] < 1 and fit["within5px"] >= 10
        data[key] = item
    return {k: v for k, v in data.items() if "similarity" in v}


def native(runs, figures):
    for fig, points in runs:
        for x, y in points:
            if fig == "M02":
                p = complex(x, y)
            else:
                plate = figures[fig]
                assert 0 <= x <= plate["width"] and 0 <= y <= plate["height"], (
                    fig,
                    x,
                    y,
                )
                p = apply(plate, x, y)
            assert 0 <= p.real <= 1373 and 0 <= p.imag <= 1536
            q = A * p.conjugate() + B
            assert abs(((q - B) / A).conjugate() - p) < 1e-8
            lon, lat = (round(t, 9) for t in inverse(q))
            assert abs(forward(lon, lat) - q) < 0.001
            yield (q.real, q.imag), (lon, lat)


def intersections(g, h):
    hit = g.intersection(h)
    if hit.is_empty:
        return []
    assert hit.geom_type in ("Point", "MultiPoint"), hit
    return [hit] if hit.geom_type == "Point" else list(hit.geoms)


def topology(db, kinds):
    def group(prefix):
        return {k: g for k, g in db.items() if k.startswith(prefix)}

    water, roads, crossings = group("HY"), group("RD"), group("CR")
    joins = {
        (1, 2),
        (1, 3),
        (1, 4),
        (1, 7),
        (2, 12),
        (3, 6),
        (3, 7),
        (3, 8),
        (3, 9),
        (4, 5),
        (4, 10),
        (4, 11),
        (1, 17),
        (17, 18),
        (17, 19),
        (17, 20),
        (17, 24),
        (17, 25),
        (18, 26),
        (22, 23),
        (17, 27),
        (17, 28),
        (17, 29),
        (23, 30),
        (27, 28),
        (1, 32), (1, 35), (2, 33), (3, 39), (3, 46),
        (31, 32), (31, 36), (31, 37), (31, 38), (31, 45),
        (32, 43), (32, 47), (33, 34), (35, 44),
        (39, 41), (39, 48), (39, 49), (40, 46),
    }
    found = set()
    for i, g in water.items():
        for j, h in water.items():
            if i >= j:
                continue
            for p in intersections(g, h):
                assert p.coords[0] in g.coords and p.coords[0] in h.coords
                assert p.coords[0] in (h.coords[0], h.coords[-1])
                found.add((int(i[2:]), int(j[2:])))
    assert found == joins, found ^ joins
    used = set()
    for i, g in roads.items():
        ends = {0, -1}
        for j, h in roads.items():
            if i == j:
                continue
            for p in intersections(g, h):
                assert p.coords[0] in g.coords and p.coords[0] in h.coords, (i, j)
                ends -= {e for e in ends if g.coords[e] == p.coords[0]}
        assert ends == set(LIMITS.get(i, [])), (i, ends)
        for j, h in (water | group("WA")).items():
            if h.geom_type == "Polygon":
                assert g.disjoint(h), (i, j)
                continue
            for p in intersections(g, h):
                assert p.coords[0] in g.coords and p.coords[0] in h.coords, (i, j)
                hits = [
                    k for k, v in crossings.items() if v.equals(p) and kinds[k] != "dam"
                ]
                assert len(hits) == 1, (i, j, hits)
                used.update(hits)
    # A weir and a passage are distinct records even where they coincide.
    assert crossings.keys() - used == {
        "CR02",
        "CR05",
        "CR47", "CR48", "CR49", "CR50",
        *(f"CR{i}" for i in range(28, 35)),
    }
    for route, crossing in [("RD15", "CR13"), ("RD16", "CR14")]:
        assert kinds[crossing] == "pair"
        assert roads["RD13"].intersects(roads[route])
        assert crossings[crossing].intersects(roads[route])
        assert crossings[crossing].intersects(water["HY17"])
    assert roads["RD14"].intersects(crossings["CR15"])
    assert roads["RD14"].intersects(db["ST06"])
    assert roads["RD14"].intersects(db["ST09"])
    for k, channel in zip(range(28, 35), [18, 18, 18, 19, 19, 17, 22]):
        assert crossings[f"CR{k}"].intersects(water[f"HY{channel}"])
    for k, channel in enumerate([18, 18, 19, 21, 17], 1):
        assert db[f"WA0{k}"].intersects(water[f"HY{channel}"])
    assert db["WA07"].intersects(water["HY22"])
    for pool, channel in zip(range(8,12), (33,41,42,39)):
        assert db[f"WA{pool:02}"].intersects(water[f"HY{channel}"])
    for key, channel in zip(range(47,51), (32,33,39,40)):
        assert crossings[f"CR{key}"].intersects(water[f"HY{channel}"])
    assert roads["RD27"].coords[0] == roads["RD01"].coords[-1]
    assert water["HY32"].coords[0] == water["HY01"].coords[-1]
    assert water["HY33"].coords[-1] == water["HY02"].coords[0]
    assert water["HY39"].coords[-1] == water["HY03"].coords[0]
    # For the two possible shoals, check the reach and relative village,
    # without asserting a bridge, military passage or date.
    for key, village in (("CR41", "ST15"), ("CR47", "ST16")):
        assert kinds[key] == "ford" and water["HY32"].covers(crossings[key])
        nearest = min(("ST15", "ST16"), key=lambda name: crossings[key].distance(db[name]))
        assert nearest == village
    for i, g in group("BL").items():
        for j, h in (water | roads | group("WA")).items():
            assert g.disjoint(h), (i, j)
    land = group("WD") | group("AG")
    for i, g in land.items():
        for j, h in land.items():
            if i < j:
                assert g.intersection(h).area < 0.001, (i, j)
    return used


def compile_map():
    assert A == complex(0.5157636, -8.8820379) and B == complex(
        6369.185673, 6345.1093361
    )
    figures = (
        json.loads((DATA / "pressat-regions.json").read_text())
        | plates()
        | extra_plates()
    )
    area = shape(json.loads((DATA / "study-area.geojson").read_text())["geometry"])
    sources = {s["id"] for s in json.loads((DATA / "sources.json").read_text())}
    idx = read("pressat-index.csv")
    field = read("field-evidence.csv")
    landmarks = read("pressat-landmarks.csv")
    valid = (
        set(idx)
        | set(field)
        | set(read("drainage-picks.csv"))
        | set(read("pressat-picks.csv"))
        | set(landmarks)
    )
    sectors = ("central", "south", "northeast")
    raw = [
        json.loads(l)
        for sector in sectors
        for l in (BASE / f"observations/{sector}.jsonl").read_text().splitlines()
    ]
    obs = {o["id"]: o["runs"] for o in raw}
    rows = []
    for sector in sectors:
        with (BASE / f"{sector}.csv").open() as f:
            rows.extend(csv.DictReader(f))
    assert len(obs) == len(raw) == len(rows)
    features, db = [], {}
    for row in rows:
        key, k = row["id"], row["kind"]
        assert key not in db and k in KINDS[key[:2]].split(), key
        method = row["method"]
        assert method in (
            "trace",
            "composite",
            "interpolation",
            "estimate",
            "interpretation",
        )
        links = row["evidence"].split()
        assert set(links) <= valid
        refs = sorted({SOURCE} | {field[l]["sourceId"] for l in links if l in field})
        assert set(refs) <= sources
        oid = "O-" + key
        runs = obs[oid]
        local, geo = zip(*native(runs, figures))
        constructor = (
            Polygon if k in POLYGONS else Point if len(local) == 1 else LineString
        )
        db[key] = constructor(local)
        geom = constructor(geo)
        for g in (db[key], geom):
            assert g.is_valid and g.is_simple, (key, explain_validity(g))
        assert area.covers(geom)
        if constructor == Polygon:
            geom = orient(geom)
        place = next((idx[l] for l in links if l.startswith("PS")), None)
        names = (
            place
            if k == "village"
            else next(
                (idx[l] for l in links if key.startswith("HY") and l.startswith("PW")),
                None,
            )
        )
        if names:
            assert names["name"] == row["name"]
        if key.startswith("BL"):
            assert place
        identity = (
            "disputed"
            if key in DISPUTED
            else (
                "confirmed"
                if names or k in ("post", "old")
                else (
                    "unknown"
                    if k in ("crossing", "field", "pond", "track")
                    else "probable"
                )
            )
        )
        conf = dict(
            existence="probable" if method != "trace" else "confirmed",
            identity=identity,
            location="estimated",
            dimensions="unknown",
            condition="unknown",
            date="unknown",
        )
        props = dict(
            name=row["name"],
            kind=k,
            nameRu=names["nameRu"] or None if names else None,
            historicalLabels=[names["label"]] if names and names["label"] else [],
            sourceObservations=[oid],
            sourceReferences=refs,
            evidence=links,
            plates=list(dict.fromkeys(a for a, _ in runs)),
            transformation="reference-v0.1",
            reconstructionMethod=method,
            confidence=conf,
            positionalUncertaintyM=None,
            validFrom=None,
            validTo=None,
            observationPeriod=(
                "paper condition" if k == "warning" else "post-battle depiction"
            ),
            notes=row["notes"],
        )
        if key in ("RL30", "RL31"):
            mark = landmarks[links[0]]
            runs = [("M02", [(int(mark["x"]), int(mark["y"]))])]
            point, props["crownLonLat"] = next(native(runs, figures))
            assert Polygon(local).covers(Point(point))
        if key == "RD14":
            props["historicalLabels"] = [
                "Chemin de Mojaisk Praticable à l’Artillerie",
                "Retraite des Russes",
            ]
        if key in ("RD27", "RD28"):
            props["historicalLabels"] = ["Retraite des Russes"]
        if k == "pair":
            props["historicalLabels"] = ["Ponts"]
        features.append(
            dict(type="Feature", id=key, geometry=mapping(geom), properties=props)
        )
    crowns = [
        forward(*f["properties"]["crownLonLat"])
        for f in features
        if "crownLonLat" in f["properties"]
    ]
    assert len(crowns) == 2 and round(abs(crowns[1] - crowns[0]), 1) == 162.4
    # Test the relative layout on the sheet, independent of label placement.
    a = db["FT01"].centroid
    assert Polygon(db["RL21"].coords).covers(a)
    assert db["ST05"].centroid.x < a.x < min(db[i].centroid.x for i in ("FT02", "FT02a"))
    assert db["ST05"].centroid.y < a.y < db["ST04"].centroid.y
    assert [f["id"] for f in features if f["properties"]["kind"] == "marsh"] == ["WA06"]
    marsh, village = db["WA06"].centroid, db["ST06"].centroid
    assert marsh.x < village.x and marsh.y < village.y
    # Preserve the annotated links and the west-to-east order of no. 16.
    assert db["FT16w"].centroid.x < db["FT16"].centroid.x < db["FT16e"].centroid.x
    for curtain, flank in (("FT16a", "FT16w"), ("FT16b", "FT16e")):
        assert db[curtain].intersects(db[flank]) and db[curtain].intersects(db["FT16"])
    villages = [f["properties"]["evidence"][0] for f in features if f["properties"]["kind"] == "village"]
    assert len(set(villages)) == len(villages)
    used = topology(db, {f["id"]: f["properties"]["kind"] for f in features})
    for f in features:
        props = f["properties"]
        assert all(props["confidence"].values()) and props["transformation"]
        assert props["validFrom"] is props["validTo"] is None
        props["warnings"] = [
            i
            for i, g in db.items()
            if i.startswith("UZ")
            and not f["id"].startswith("UZ")
            and g.intersects(db[f["id"]])
        ]
    print(
        f"{len(obs)} native records, {len(db)} geometries, {len(used)} road crossing sites"
    )
    return features, db


def coverage(fs, db):
    data = [f for f in fs if not f["id"].startswith("UZ")]
    counts = Counter(f["properties"]["confidence"]["identity"] for f in data)
    crossing = Counter(f["properties"]["kind"] for f in fs if f["id"].startswith("CR"))
    assert crossing == {"bridge": 6, "pair": 2, "dam": 11, "crossing": 29, "ford": 2}
    summary = [
        "# Battlefield coverage · 2.3A visual review",
        "",
        f"{len(fs)} new native records yield {len(data)} landscape features and {len(fs)-len(data)} paper warnings. "
        "The older 37 D and 15 alignment observations remain separate and can refer to the same sites. "
        "All landscape positions are estimates. Every date and operational condition remains open.",
        "",
        "Identity assessments include "
        + ", ".join(f"{n} {k}" for k, n in sorted(counts.items()))
        + ".",
        "",
        "| Group | Count | Traced extent |",
        "|---|---:|---:|",
    ]
    for prefix, title, unit in [
        ("HY", "Channel and valley axes", "km"),
        ("RD", "Roads and tracks", "km"),
        ("WD", "Wood and scrub", "ha"),
        ("AG", "Open land and gardens", "ha"),
        ("ST", "Settlement envelopes", "ha"),
        ("BL", "Building signs", ""),
        ("CR", "Crossing and dam candidates", ""),
        ("FT", "Fieldwork strokes", ""),
        ("RL", "Hachure bands and envelopes", ""),
        ("WA", "Pools and marsh", "ha"),
        ("BN", "Linear vegetation and boundary candidates", "km"),
        ("HQ", "Historical position signs", ""),
    ]:
        group = [
            g
            for i, g in db.items()
            if i.startswith(prefix) and (prefix != "HY" or g.geom_type == "LineString")
        ]
        measure = sum(
            g.length / 1000 if unit == "km" else g.area / 10000 for g in group
        )
        value = f"{measure:.2f} {unit}" if unit else "—"
        summary.append(f"| {title} | {len(group)} | {value} |")
    summary += [
        "",
        "Three isolated wash polygons and the Gorki hollow are additional candidates. Lengths include uncertain joins, dry valleys and unclassified tracks. Areas cover selected patches only. Open land includes unclassified fields, not a crop acreage. No extrapolation to the reported 127 km².",
        "",
        "Against Russian Table 1 (p. 96), six single bridge candidates and two pair sites could represent ten of 31 bridges. The pairs K01–02 and single sites K04–05 could account for six of nine Kolocha bridges. Eight Kolocha bridges are labelled Pont. Novoye and Maloye are two possible ford sectors against >74 reported fords. No individual mill building is fixed against four mills. Eleven dam candidates include a possible dry bank, compared with 19 reported. Twenty-nine passages lack structural classification. See [southern](south.md) and [northern and eastern](northeast.md) limitations.",
        "",
        "Polygon totals exclude the illustrative valley washes. Areas describe sampled portions of a post-battle map. There is no uniform sampling frame for comparison with the published 5.5% tall woodland, 35.4% scrub and coppice or 41.7% arable and other open ground.",
        "",
    ]
    return "\n".join(summary)


def products():
    fs, db = compile_map()
    encoded = (
        json.dumps(
            dict(type="FeatureCollection", features=fs),
            ensure_ascii=False,
            separators=(",", ":"),
        )
        + "\n"
    )
    return {
        BASE / "central.geojson": encoded,
        Path(__file__).parent / "reconstruction/coverage.md": coverage(fs, db),
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    for path, content in products().items():
        if args.write:
            path.write_text(content)
        elif path.read_text() != content:
            raise SystemExit(f"Stale {path.name}")
