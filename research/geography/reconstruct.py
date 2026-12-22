"""Compile the central study from native M02 and Russian figure pixels."""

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
    "RD": "road post temporary track",
    "ST": "village",
    "BL": "burned intact outline church",
    "WD": "wood scrub",
    "AG": "garden meadow arable field",
    "FT": "work",
    "RL": "slope",
    "CR": "bridge crossing dam",
    "UZ": "warning",
}
POLYGONS = "hollow pond village wood scrub garden meadow arable field warning church intact".split()
DISPUTED = {"HY05", "HY07", "HY13", "CR05", "FT06"}
# One open end per listed index. All others must meet another route.
LIMITS = {
    "RD01": [0, -1],
    "RD02": [-1],
    "RD04": [-1],
    "RD05": [-1],
    "RD07": [-1],
    "RD08": [-1],
    "RD09": [-1],
    "RD10": [-1],
}


def extra_plates():
    data = json.loads((DATA / "pressat-central.json").read_text())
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


def topology(db):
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
        for j, h in water.items():
            for p in intersections(g, h):
                hits = [k for k, v in crossings.items() if v.equals(p)]
                assert len(hits) == 1, (i, j, hits)
                used.update(hits)
    assert crossings.keys() - used == {"CR02", "CR05"}
    for i, g in group("BL").items():
        for j, h in (water | roads).items():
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
    valid = (
        set(idx)
        | set(field)
        | set(read("drainage-picks.csv"))
        | set(read("pressat-picks.csv"))
        | {"GH"}
    )
    raw = [
        json.loads(l)
        for l in (BASE / "observations/central.jsonl").read_text().splitlines()
    ]
    obs = {o["id"]: o["runs"] for o in raw}
    with (BASE / "central.csv").open() as f:
        rows = list(csv.DictReader(f))
    assert len(obs) == len(raw) == len(rows)
    features, db = [], {}
    for row in rows:
        key, k = row["id"], row["kind"]
        assert key not in db and k in KINDS[key[:2]].split()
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
            else next((idx[l] for l in links if l.startswith("PW")), None)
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
                if names or k == "post"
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
        features.append(
            dict(type="Feature", id=key, geometry=mapping(geom), properties=props)
        )
    used = topology(db)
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
    summary = [
        "# Central sector coverage · 2.3A visual review",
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
        ("RL", "Hachure bands", ""),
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
        "Against Russian Table 1 (p. 96), five provisional bridge signs, one dam candidate and six unresolved passages do not reconcile 31 bridges, >74 fords, 19 dams/weirs and four mills. No ford or mill building is fixed. The table has nine Kolocha bridges, eight labelled Pont. This study tentatively relates two to K04–05. Remaining identities are unassigned. See [limitations](unresolved.md).",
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
