"""Refresh the public data snapshot or build an offline copy outside the checkout."""
import argparse
import base64
import hashlib
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(ROOT / "research/geography"))
from reconstruct import products, extra_plates
from targets import targets
from settlements import records
from drainage import plates
from knyazkovo import estate_review
from pressat import PLACES, forward, metric
from registration import DATA, read

SHA = "d0951381417502232331d95d1cf04495809d99f0b9304ce349cc2a0338ae4915"
LABELS = {"baseline":"Original fit", "area":"Survey network", "terrainArea":"Terrain landmarks",
          "raysPins":"Network · free scale", "terrain":"Terrain · free scale",
          "firstArea":"Original · fixed scale", "addGH_area":"Terrain + hollow",
          "omitUtitsa_area":"Northern ties only"}


def snapshot():
    network = json.loads((DATA/"pressat-network.json").read_text())
    geo = json.loads((DATA/"geodetic.json").read_text())
    pixels = network["webpXY"]
    points = {}

    def add(key, name, ref, xy, description, confidence):
        row = read("terrain-review.csv")["GH"] if ref=="GH" else PLACES[ref]
        lon,lat = float(row["longitude"]),float(row["latitude"])
        q = forward(lon, lat)
        points[key] = dict(name=name, ref=ref, xy=xy, ground=[q.real,q.imag], lon=lon, lat=lat,
                           note=description, confidence=confidence, source=row["sourceId"])

    for k,r in read("pressat-picks.csv").items():
        if r["role"] != "excluded":
            ref = r["reference"]
            add(k,PLACES[ref]["name"],ref,[int(r["x"]),int(r["y"])],r["description"],r["location"])
    assert pixels["BO"] == points["FR01"]["xy"]
    landmarks = read("pressat-landmarks.csv")
    add("SS","Staroye Selo","G45",pixels["SS"],landmarks["SS"]["description"],"possible")
    add("GH","Gorki hollow","GH",pixels["GH"],"Canopy centre compared with the round depression in fig. 147. The ground rim is unknown.","estimated")
    add("PA46-5","Borodino ray","G02",pixels["PA46-5"],"Ray junction near the fold, fig. 46. Its identification with the church is uncertain.","possible")
    for k,kind in [("pins","pinpricks in fig. 47"),("crests","drawn summits in fig. 54")]:
        add(k,"Utitsa hill","G31",pixels[k],f"Midpoint of the two {kind}. G31 identifies the hill as a whole.","possible")

    models = {}
    checks = [f"FR{i:02}" for i in range(5,11)]
    for k,label in LABELS.items():
        m = (network["groundModels"] | geo["trials"])[k]
        controls = ["FR01" if c=="BO" else c for c in m["controls"]]
        assert not set(controls)&set(checks)
        models[k] = dict(name=label,controls=controls,rms=m["check"][1],a=m["a"],b=m["b"])
        for keys,role in [(checks,"check"),(controls,"fit")]:
            errors = []
            for key in keys:
                pt = points[key]
                z = complex(*pt["xy"]).conjugate()
                d = complex(*m["a"])*z+complex(*m["b"])-complex(*pt["ground"])
                expected = (m.get("vectors") or m.get("residuals"))
                assert abs(abs(d)-expected["BO" if key=="FR01" and "BO" in expected else key][2])<.006
                errors.append(d)
            assert abs(metric(errors)[1]-m[role][1])<=.011
    outlines = []
    for f in json.loads((DATA/"msk50.geojson").read_text())["features"]:
        ring, = f["geometry"]["coordinates"]
        outlines.append([])
        for p in ring:
            z = forward(*p)
            outlines[-1].append([z.real,z.imag])
    places = records()
    for row in places:
        ref = PLACES.get(row["reference"])
        row["proxy"] = None
        if ref and ref["longitude"] and ref["latitude"]:
            q = forward(float(ref["longitude"]), float(ref["latitude"]))
            row["proxy"] = [q.real, q.imag]
            row.update(lon=float(ref["longitude"]),lat=float(ref["latitude"]))
            row["proxyNote"] = ref["classification"]
            row["proxyName"] = ref["name"]
    return dict(places=places, drainage=estate_review(), targets=targets(), points=points, checks=checks, models=models, outlines=outlines, sha=SHA)


def landscape():
    # Serialize the validated interchange product in the atlas metric frame.
    for path, content in products().items():
        if path.read_text() != content:
            raise SystemExit("Stale reconstruction. Run reconstruct.py --write")
    result = []
    for f in json.loads((DATA/"geography/central.geojson").read_text())["features"]:
        geom = f["geometry"]
        coords = geom["coordinates"]
        if geom["type"] == "Polygon":
            coords = coords[0][:-1]
        elif geom["type"] == "Point":
            coords = [coords]
        xy = [forward(*p) for p in coords]
        if "crownLonLat" in f["properties"]:
            crown = forward(*f["properties"]["crownLonLat"])
            f["properties"]["crown"] = [round(crown.real,3), round(crown.imag,3)]
        result.append(dict(id=f["id"],shape=geom["type"],**f["properties"],
                           xy=[[round(q.real,3),round(q.imag,3)] for q in xy]))
    shade = (DATA/"geography/modern-shade.png").read_bytes()
    return "survey.shade='data:image/png;base64,"+base64.b64encode(shade).decode()+"';\n"+"survey.land=" + json.dumps(result,ensure_ascii=False,separators=(",",":")) + ";\n"


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    parser.add_argument("--private", type=Path, metavar="WEBP")
    parser.add_argument("--plates", type=Path, metavar="RUSSIAN_PDF")
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    bundle = "const survey = "+json.dumps(snapshot(),ensure_ascii=False,indent=2)+";\n"
    bundle += landscape()
    dest = HERE/"survey.js"
    if args.write:
        dest.write_text(bundle,encoding="utf8")
    elif dest.read_text(encoding="utf8") != bundle:
        raise SystemExit("Stale survey.js, regenerate with --write")
    if args.private or args.output or args.plates:
        if not args.output or (args.plates and not args.private) or args.output.resolve().is_relative_to(ROOT):
            parser.error("Supply a new --output outside Git and include --private WEBP if using plates")
        raw = args.private.read_bytes() if args.private else None
        if raw is not None and hashlib.sha256(raw).hexdigest() != SHA:
            parser.error("Expected unmodified IMG_5901.webp")
        if args.plates:
            import pymupdf
            if hashlib.sha256(args.plates.read_bytes()).hexdigest() != "0ff3c7602541462ea1e003d28ad16e19a9d4b283a073a9f370c20685c1a5411e":
                parser.error("Unexpected Russian edition")
            regions = json.loads((DATA/"pressat-regions.json").read_text())
            regions.update(plates())
            regions.update(extra_plates())
            with pymupdf.open(args.plates) as doc:
                for item in regions.values():
                    crop = doc.extract_image(item["xref"])
                    assert (crop["width"], crop["height"]) == (item["width"], item["height"])
                    item["url"] = "data:image/jpeg;base64," + base64.b64encode(crop["image"]).decode()
            bundle += "survey.plates=" + json.dumps(regions) + ";"
        html = (HERE/"index.html").read_text(encoding="utf8")
        html = html.replace('<link rel="stylesheet" href="atlas.css">',"<style>"+(HERE/"atlas.css").read_text()+"</style>")
        if raw:
            bundle += "survey.image='data:image/webp;base64,"+base64.b64encode(raw).decode()+"';"
        html = html.replace('<script src="survey.js"></script>',"<script>"+bundle+"</script>")
        html = html.replace('<link rel="stylesheet" href="landscape.css">',"<style>"+(HERE/"landscape.css").read_text()+"</style>")
        html = html.replace('<script src="landscape.js"></script>',"<script>"+(HERE/"landscape.js").read_text()+"</script>")
        html = html.replace('<script src="atlas.js"></script>',"<script>"+(HERE/"atlas.js").read_text()+"</script>")
        assert 'src="' not in html and ("data:image/webp" in html) == bool(raw)
        with args.output.open("x",encoding="utf8") as f:
            f.write(html)
    print("Verified 8 models, 15 observations and 6 common checks")


if __name__ == "__main__":
    main()
