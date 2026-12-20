"""M02 diagnostic only. Run normally to verify, --write to regenerate."""
import argparse
import base64
import hashlib
import re
import cmath
import csv
import json
import math
from pathlib import Path

from pyproj import Geod, Proj
from toll import DATA, affine, fit, read

HERE = Path(__file__).resolve().parent
LOCAL = Proj("+proj=aeqd +lon_0=35.82 +lat_0=55.52 +datum=WGS84 +units=m")
UTM = Proj("EPSG:32636")
GEOD = Geod(ellps="WGS84")
PLACES = read("gazetteer.csv")


def forward(lon, lat, projection=LOCAL):
    return complex(*projection(lon, lat, errcheck=True))


def inverse(q, projection=LOCAL):
    return projection(q.real, q.imag, inverse=True, errcheck=True)


def simulation(q):
    return q.real, -q.imag


def from_simulation(x, y):
    return complex(x, -y)


def validate():
    area = json.loads((DATA / "study-area.geojson").read_text())
    ring, = area["geometry"]["coordinates"]
    (w, s), (e, _), (_, n), _, _ = ring
    assert -180 <= w < e <= 180 and -90 <= s < n <= 90
    assert ring == [[w,s],[e,s],[e,n],[w,n],[w,s]]
    sources = {r["id"] for r in json.loads((DATA / "sources.json").read_text())}
    assert set(area["properties"]["sources"]) | {"SRC-MAP-RU-004"} <= sources
    tests = ring[:-1] + [[35.82,55.52]]
    for p in PLACES.values():
        if p["longitude"]:
            lon, lat = float(p["longitude"]), float(p["latitude"])
            assert w < lon < e and s < lat < n and p["sourceId"] in sources
            tests.append([lon, lat])
    assert abs(forward(35.82,55.52)) < .001
    for proj in (LOCAL, UTM):
        errors, scales = [], []
        for lon, lat in tests:
            q = forward(lon, lat, proj)
            assert from_simulation(*simulation(q)) == q
            errors.append(GEOD.inv(lon, lat, *inverse(q, proj))[2])
            f = proj.get_factors(lon, lat)
            scales.extend([f.tissot_semimajor, f.tissot_semiminor])
        assert max(errors) < .001
        print(proj.name, len(tests), "round trips <1 mm, sampled scale ppm",
              round((min(scales)-1)*1e6,2), round((max(scales)-1)*1e6,2),
              "origin convergence", round(proj.get_factors(35.82,55.52).meridian_convergence,5))


def metric(deltas):
    return [len(deltas), round(math.sqrt(sum(abs(d)**2 for d in deltas)/len(deltas)),2),
            round(max(map(abs,deltas)),2)]


def analyse(rows, prefix, width, height):
    pixels, targets = [], []
    for row in rows:
        x, y = (int(row[prefix+k]) for k in "xy")
        assert 0 <= x < width and 0 <= y < height
        pixels.append(complex(x,-y))
        ref = PLACES[row["reference"]]
        targets.append(forward(float(ref["longitude"]), float(ref["latitude"])))
    pairs = list(zip(pixels, targets))
    assert [r["role"] for r in rows] == ["fit"]*4 + ["check"]*(len(rows)-4)
    a, b = fit(pairs[:4])
    assert abs(a) > 0
    linear = affine(pairs[:4])
    results = {}
    for label, model in (("similarity", lambda z: a*z+b), ("affine", linear)):
        intercept = model(0)
        dx, dy = model(1)-intercept, model(-1j)-intercept
        delta = [model(z)-q for z,q in pairs]
        stats = [metric(delta[:4]), metric(delta[4:7]), metric(delta[4:])]
        print(prefix or ("Toll" if width == 3840 else "WebP"), label, *stats)
        results[label] = {
            "E_N_rows_x_y_constant": [[round(c,10) for c in axis] for axis in
                                      zip(*[(v.real,v.imag) for v in (dx,dy,intercept)])],
            "fit_commonCheck_allCheck_n_rmsM_maxM": stats,
            "id_E_N_dE_dN_distance_m": [
                [row["id"], *[round(c,2) for c in (model(z).real,model(z).imag,
                                                    d.real,d.imag,abs(d))]]
                for row,z,d in zip(rows,pixels,delta)]}
    results["scaleMpx_angleDeg"] = [round(abs(a),6), round(math.degrees(cmath.phase(a)),6)]
    return results, lambda z: a*z+b, pairs


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", action="store_true")
    parser.add_argument("--overlay", type=Path, help="Private WebP for a local-only SVG")
    args = parser.parse_args()
    validate()
    with (DATA / "pressat-picks.csv").open(encoding="utf8") as stream:
        picks = list(csv.DictReader(stream))
    assert [r["id"] for r in picks] == [f"FR{i:02}" for i in range(1,13)]
    assert len({r["reference"] for r in picks}) == len(picks)
    for r in picks:
        for prefix, width, height in [("",1373,1536),("fig53",4000,2658)]:
            assert 0 <= int(r[prefix+"x"]) < width and 0 <= int(r[prefix+"y"]) < height
        assert r["identity"] == "probable" and r["description"] and r["reference"] in PLACES
        assert r["location"] in {"estimated","disputed","unknown"}
        assert (r["role"] == "excluded") == (PLACES[r["reference"]]["classification"] == "moved")
    toll = list(read("toll-picks.csv").values())[:7]
    assert [r["reference"] for r in picks] == [r["reference"] for r in toll]+["G16","G14","G11","G09","G12"]
    results = {}
    results["WebP"], model, pairs = analyse(picks[:10], "", 1373, 1536)
    results["Figure53"], _, _ = analyse(picks[:10], "fig53", 4000, 2658)
    results["Toll"], _, _ = analyse(toll, "", 3840, 3754)
    # Compare the repaired pair with a transform built only from the two southern points.
    a,b = fit(pairs[2:4])
    (z,q),(v,t) = pairs[:2]
    ratio = (t-q)/(a*(v-z))
    shift = (q+t)/2 - (a*(z+v)/2+b)
    results["northPairCorrectionFromSouthOnly_E_N_deg_scale"] = [
        round(k,5) for k in (shift.real,shift.imag,math.degrees(cmath.phase(ratio)),abs(ratio))]
    # A and C have no independent internal baselines. Probe sensitivity only.
    z,q = pairs[6]
    centre = model(complex(783.5,-705.5))  # midpoint of A warning box
    results["A_FR07_distanceM_at_minus2_0_plus2_degrees"] = [
        round(abs(centre + (model(z)-centre)*cmath.rect(1,math.radians(angle))-q),2)
        for angle in (-2,0,2)]
    results["C_nominal_overlap_m"] = [round(mm*14.4,1) for mm in (4,5)]
    refs = {f["id"]:forward(*f["geometry"]["coordinates"])
            for f in json.loads((DATA/"locations.geojson").read_text())["features"]}
    a,b = fit(pairs[:3]+[(pairs[3][0],refs["REF-UT"])])
    results["alternateUtitsa_commonCheck_n_rmsM_maxM"] = metric([a*z+b-q for z,q in pairs[4:7]])
    results["alternateFomkino_distanceM"] = round(abs(model(pairs[4][0])-refs["REF-FO"]),2)
    from pressat_plot import draw
    for path, body in [(DATA/"pressat-results.json", json.dumps(results, indent=2)+"\n"),
                       (HERE/"pressat.svg", draw(model, pairs, picks))]:
        if args.write:
            path.write_text(body, encoding="utf8")
        elif path.read_text(encoding="utf8") != body:
            raise SystemExit(f"Stale output: {path}")
    if args.overlay:
        raw = args.overlay.read_bytes()
        if hashlib.sha256(raw).hexdigest() != "d0951381417502232331d95d1cf04495809d99f0b9304ce349cc2a0338ae4915":
            raise SystemExit("Expected the original IMG_5901.webp")
        target = args.overlay.resolve().with_name("pressat-private.svg")
        if target.is_relative_to(HERE.parents[1]):
            raise SystemExit("Place the source outside this repository")
        payload = base64.b64encode(raw).decode("ascii")
        def embed(match):
            return (f'<image width="1373" height="1536" transform="{match[1]}" '
                    f'opacity="0.48" href="data:image/webp;base64,{payload}"/>')
        private, count = re.subn(r"<!-- WEBP (matrix[^>]+?) -->", embed, draw(model, pairs, picks))
        assert count == 1
        with target.open("x", encoding="utf8") as out:
            out.write(private)
    print("Checked M02 and M03 diagnostics")


if __name__ == "__main__":
    main()
