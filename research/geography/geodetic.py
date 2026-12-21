"""Modern control audit. Run with --write to refresh the three derived files."""
import argparse
import csv
import json
from math import isclose, pi
from cmath import rect

from pyproj import Transformer
from pyproj.enums import TransformDirection

from pressat import HERE, PLACES, forward, inverse, metric
from registration import DATA, fit, read

GRID = ("+proj=tmerc +lat_0=0 +lon_0=35.48333333333 +k=1 +x_0=1250000 "
        "+y_0=-5712900.566 +ellps=krass +towgs84=23.57,-140.95,-79.8,0,0.35,0.79,-0.22 "
        "+units=m +type=crs")
TO_WGS = Transformer.from_crs(GRID, 4326, always_xy=True)
SITES = {"MG1": ("Gorki I", 7, "SRC-GEO-030"), "MG2": ("Gorki II", 4, "SRC-GEO-030"),
         "MU1": ("Utitsa memorial signs", 4, "SRC-GEO-031")}
SOURCES = {r["id"] for r in json.loads((DATA/"sources.json").read_text())}


def observations(name):
    with (DATA/name).open(encoding="utf8") as f:
        rows = list(csv.DictReader(f))
    assert len({r["id"] for r in rows}) == len(rows)
    assert all(r["sourceId"] in SOURCES for r in rows)
    return rows


def coordinates(row):
    return forward(float(row["longitude"]), float(row["latitude"]))


def summary(z):
    return [round(v, 2) for v in (z.real, z.imag, abs(z))]


def edges(points):
    return list(zip(points, points[1:]+points[:1]))


def cross(a,b):
    return (a.conjugate()*b).imag


def validate_ring(points):
    assert len(set(points)) == len(points) >= 3
    segments = edges(points)
    for i,(a,b) in enumerate(segments):
        for c,d in segments[i+1:]:
            if {a,b} & {c,d}:
                continue
            # Strict separation on at least one line, including for nonadjacent touches.
            assert (cross(b-a,c-a)*cross(b-a,d-a)>0 or cross(d-c,a-c)*cross(d-c,b-c)>0)
    return sum(cross(a-points[0],b-points[0]) for a,b in segments)/2


def boundaries():
    rows = observations("msk50.csv")
    assert {"SRC-GEO-035","SRC-GEO-036","SRC-GEO-039","SRC-GEO-040"} <= SOURCES
    assert set(r["site"] for r in rows) == set(SITES)
    features, audit, centres = [], {}, {}
    wrong = Transformer.from_crs(GRID.replace("35.483","38.483"),4326,always_xy=True)
    for site,(title,count,src) in SITES.items():
        group = [r for r in rows if r["site"] == site]
        assert len(group) == count
        grid, lonlat, local, closure = [], [], [], []
        for i,r in enumerate(group,1):
            assert r["id"] == f"{site}-{i}" and int(r["vertex"])==i and r["sourceId"]==src
            x,y = float(r["X_north_m"]),float(r["Y_east_m"])
            lon,lat = TO_WGS.transform(y,x,errcheck=True)
            assert 35.63 < lon < 36.06 and 55.44 < lat < 55.61
            assert wrong.transform(y,x,errcheck=True)[0] > 38
            e,n = TO_WGS.transform(lon,lat,direction=TransformDirection.INVERSE,errcheck=True)
            closure.append(abs(complex(e-y,n-x)))
            grid.append(complex(y,x))
            lonlat.append([round(lon,8),round(lat,8)])
            local.append(forward(lon,lat))
        assert max(closure)<.01
        area = validate_ring(grid)
        assert isclose(area,validate_ring(local),rel_tol=.001)
        delta = [round(abs(b-a)-float(r["nextEdge_m"]),3)
                 for (a,b),r in zip(edges(grid),group)]
        assert max(map(abs,delta))<.32  # regression bound on known discrepancies only
        centres[site] = sum(local)/count
        if area < 0:
            lonlat = lonlat[:1]+lonlat[:0:-1]
        assert validate_ring([complex(*p) for p in lonlat])>0
        audit[site] = dict(edgeMinusPrintM=delta,areaGridM2=round(abs(area),2),
                           roundTripMaxM=round(max(closure),6))
        features.append(dict(type="Feature",id=site,properties=dict(
            name=title,sourceId=src,locator="pp. 3–5",type="protected area",epoch="2023 order",
            role="modern context only",identity="probable",location="estimated",
            positionalUncertaintyM=None,method="MSK-50 zone 1 approximate Helmert to WGS84"),
            geometry=dict(type="Polygon",coordinates=[lonlat+lonlat[:1]])))
    return dict(type="FeatureCollection",features=features),audit,centres


def solve(ties, mode):
    a,b = fit(ties)
    if mode == "area":
        a *= 8.897/abs(a)
        b = sum(t-a*z for z,t in ties)/len(ties)
    return a,b


def alignment():
    network = json.loads((DATA/"pressat-network.json").read_text())
    pixels = {k:complex(x,-y) for k,(x,y) in network["webpXY"].items()}
    terrain = observations("terrain-review.csv")
    gh, = [r for r in terrain if r["role"]=="check"]
    assert gh["id"]=="GH" and gh["identity"]=="probable" and gh["location"]=="estimated"
    assert {r["id"] for r in terrain if r!=gh} == {"UW","UE","BP","BS","BY"}
    assert all(r["role"]=="excluded" and not r["longitude"] and not r["latitude"]
               and r["location"]=="unknown" for r in terrain if r!=gh)
    q = coordinates(gh)
    frozen = {}
    for key in ("baseline","area","terrainArea","raysPins"):
        m = network["groundModels"][key]
        assert "GH" not in m["controls"]
        z = complex(*m["a"])*pixels["GH"]+complex(*m["b"])
        frozen[key] = dict(residual=summary(z-q),predictedLonLat=[round(v,7) for v in inverse(z)])
    picks = read("pressat-picks.csv")
    checks = [k for k,r in picks.items() if r["role"]=="check"]
    assert checks == [f"FR{i:02}" for i in range(5,11)]
    pairs = {k:(complex(int(r["x"]),-int(r["y"])),coordinates(PLACES[r["reference"]]))
             for k,r in picks.items() if k in checks}
    fixed = {k:(pixels[k],coordinates(PLACES[g])) for k,g in
             [("BO","G02"),("SS","G45"),("crests","G31")]}
    trials = {}
    for key,ids in [("repeat",["BO","SS","crests"]),("addGH",["BO","SS","crests","GH"]),
                    ("omitUtitsa",["BO","SS","GH"])]:
        base = dict(fixed,GH=(pixels["GH"],q))
        assert not set(ids)&set(checks)
        for mode in ("free","area"):
            ties = [base[k] for k in ids]
            a,b = solve(ties,mode)
            d = {k:a*z+b-t for k,(z,t) in {**{k:base[k] for k in ids},**pairs}.items()}
            out = dict(controls=ids,a=[a.real,a.imag],b=[b.real,b.imag],mPerPixel=round(abs(a),5),
                       fit=metric([d[k] for k in ids]),check=metric([d[k] for k in checks]),
                       residuals={k:summary(v) for k,v in d.items()})
            if "GH" in ids:
                # Test the effect of choosing a different point within the described hollow.
                stress = []
                for n in range(36):
                    displaced = dict(base,GH=(pixels["GH"],q+rect(30,n*pi/18)))
                    u,v = solve([displaced[k] for k in ids],mode)
                    stress.append(metric([u*z+v-t for z,t in pairs.values()])[1])
                out["rim30mCheckRmsRange"] = [min(stress),max(stress)]
            if "crests" not in ids:
                out["excludedG31"] = summary(a*pixels["crests"]+b-coordinates(PLACES["G31"]))
            if key=="repeat":
                original = network["groundModels"]["terrain" if mode=="free" else "terrainArea"]
                assert all(out[k]==original[k] for k in ("fit","check","mPerPixel"))
            trials[key+"_"+mode] = out
    return q,frozen,trials


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--write",action="store_true")
    args = parser.parse_args()
    geo,audit,centres = boundaries()
    q,frozen,trials = alignment()
    samples = observations("utitsa-relief.csv")
    assert len(samples)==5 and all(r["geoid"]=="EGM96" and r["role"]=="context" and
                                   abs(coordinates(r)-coordinates(PLACES["G31"]))<200 for r in samples)
    # Fig. 145 north-up reconstruction, bar from 871 to 982. Context only.
    offset = coordinates(PLACES["G02"])+complex(751-359,335-191)*500/111-q
    context = {"MU1minusDisplayedMarker":summary(centres["MU1"]-forward(35.853750,55.490703)),
               "MG1minusG36":summary(centres["MG1"]-coordinates(PLACES["G36"])),
               "MG1minusMG2":summary(centres["MG1"]-centres["MG2"]),
               "MU1minusG31":summary(centres["MU1"]-coordinates(PLACES["G31"])),
               "GHminusMG1":summary(q-centres["MG1"]),"fig145minusGH":summary(offset)}
    result = dict(grid=GRID,boundaries=audit,context=context,frozenGH=frozen,trials=trials)
    from geodetic_plot import plot
    for path,body in [(DATA/"msk50.geojson",json.dumps(geo,indent=2)+"\n"),
                      (DATA/"geodetic.json",json.dumps(result,indent=2)+"\n"),
                      (HERE/"geodetic.svg",plot(frozen,trials,samples,geo,q))]:
        if args.write:
            path.write_text(body,encoding="utf8")
        elif path.read_text(encoding="utf8") != body:
            raise SystemExit(f"Stale output: {path}")
    print(audit,context,frozen)
    for key,m in trials.items():
        print(key,m["mPerPixel"],m["fit"],m["check"])


if __name__=="__main__":
    main()
