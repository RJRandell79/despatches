"""Transfer Russian diagram marks to M02 and test alternative landmark hypotheses."""
import argparse
import csv
import json

from pressat import PLACES, HERE, forward, metric
from registration import DATA, affine, fit, read


def xy(z):
    return [round(z.real, 7), round(z.imag, 7)]


def pixel(r):
    return complex(int(r["x"]), -int(r["y"]))


def ground(key):
    p = PLACES[key]
    return forward(float(p["longitude"]), float(p["latitude"]))


def register():
    with (DATA/"pressat-patches.csv").open(encoding="utf8") as stream:
        rows = list(csv.DictReader(stream))
    assert len(rows) == len({(r["figure"],pixel(r)) for r in rows}) == 45
    sample = read("pressat-network-sample.csv")
    models, transfer = {}, {}
    for f in ("44","46","47","146"):
        points = {k:r for k,r in sample.items() if r["figure"] == f}
        size = next(iter(points.values()))
        pairs = {"fit":[], "check":[]}
        for row in rows:
            if row["figure"] != f:
                continue
            z = pixel(row)
            q = complex(int(row["webpX"]),-int(row["webpY"]))
            assert 0 <= z.real < int(size["width"]) and 0 <= -z.imag < int(size["height"])
            assert 0 <= q.real < 1373 and 0 <= -q.imag < 1536 and 0 < float(row["correlation"]) <= 1
            pairs[row["role"]].append((z,q))
        assert len(pairs["check"]) == 4
        a,b = fit(pairs["fit"])
        models[f] = {}
        for label, fn in [("similarity",lambda z:a*z+b),("affine",affine(pairs["fit"]))]:
            stats = {"origin": xy(fn(0)), "dx": xy(fn(1)-fn(0)), "dy": xy(fn(-1j)-fn(0))}
            for role, group in pairs.items():
                errors = [fn(z)-q for z,q in group]
                stats[role] = metric(errors)
                stats[role+"Vectors"] = [xy(d) for d in errors]
            models[f][label] = stats
            print(f,label,stats["fit"],stats["check"])
            for key,row in points.items():
                transfer.setdefault(key,{})[label] = fn(pixel(row))
    assert set(transfer) == set(sample)
    return models, transfer


def trials(points):
    fr = read("pressat-picks.csv")
    checks = [f"FR{i:02}" for i in range(5,11)]
    assert checks == [k for k,r in fr.items() if r["role"]=="check"]
    refs = {k:(pixel(r),ground(r["reference"])) for k,r in fr.items() if r["role"]!="excluded"}
    scenarios = {"baseline": list(refs)[:4], "raysPins": ["PA46-5","SS","pins"],
                 "terrain": ["BO","SS","crests"], "west": ["BO","SS","UW"],
                 "east": ["BO","SS","UE"], "red": ["RED","SS","crests"],
                 "traverse": ["PA44-5","SS","crests"], "churches": ["BO","SS"]}
    for k in ("SS","BO","RED","UW","UE","crests","pins","PA46-5","PA44-5"):
        ref = "G45" if k=="SS" else "G31" if k in ("UW","UE","crests","pins") else "G02"
        refs[k] = points[k],ground(ref)
    scales = {"area":8.897, "ray":4320/abs(points["PA47-8"]-points["PA47-3"])}
    for key in scales:
        scenarios[key] = scenarios["raysPins"]
    for key, control in [("firstArea","baseline"),("terrainArea","terrain")]:
        scales[key] = scales["area"]
        scenarios[key] = scenarios[control]
    edge = read("pressat-edge.csv")["KR"]
    assert edge["role"] == "excluded" and edge["sourceId"] in {
        r["id"] for r in json.loads((DATA/"sources.json").read_text())}
    kr = forward(float(edge["longitude"]),float(edge["latitude"]))
    results = {}
    for name, keys in scenarios.items():
        assert not set(keys) & set(checks)
        a,b = fit([refs[k] for k in keys])
        if name in scales:
            a *= scales[name]/abs(a)
            b = sum(refs[k][1]-a*refs[k][0] for k in keys)/len(keys)
        errors = {k:a*z+b-q for k,(z,q) in refs.items() if k in keys+checks}
        out = {"controls":keys,"a":xy(a),"b":xy(b),"mPerPixel":round(abs(a),5),
               "fit":metric([errors[k] for k in keys]),"check":metric([errors[k] for k in checks]),
               "vectors":{k:xy(d)+[round(abs(d),2)] for k,d in errors.items()}}
        offset = a*pixel(edge)+b-kr
        out["excludedKR"] = xy(offset)+[round(abs(offset),2)]
        results[name] = out
        print(name,out["mPerPixel"],out["fit"],out["check"])
        if name == "area":
            primary = a,b,[(refs[k],k) for k in keys+checks]
    return results, primary


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--write",action="store_true")
    args = parser.parse_args()
    models, transfer = register()
    points = {k:v["similarity"] for k,v in transfer.items()}
    for k,r in read("pressat-landmarks.csv").items():
        z = pixel(r)
        assert 0 <= z.real < 1373 and 0 <= -z.imag < 1536 and r["description"]
        assert r["reference"] == {"SS":"G45","BO":"G02","RED":"G02","UW":"G31","UE":"G31","GH":""}[k]
        points[k] = z
    points["pins"] = (points["PA47-6"]+points["PA47-7"])/2
    points["crests"] = (points["UW"]+points["UE"])/2
    results, primary = trials(points)
    a,b,markers = primary
    comparisons = {}
    for i,j in [("PA44-4","PA46-4"),("PA46-4","PA47-4"),("PA46-4","PA47-5"),
                ("PA46-4","PA146-3"),("PA146-5","GH"),("PA44-5","BO"),("PA46-5","BO"),
                ("PA46-5","RED"),("PA47-6","UW"),("PA47-7","UE"),("pins","crests")]:
        d = points[i]-points[j]
        comparisons[i+"/"+j] = [round(abs(d),2),round(abs(a*d),1)]
    print(comparisons)
    report = {"imageModels":models,"webpXY":{k:xy(z.conjugate()) for k,z in points.items()},
              "separationPxAndNominalM":comparisons,"groundModels":results}
    outputs = [(DATA/"pressat-network.json",json.dumps(report,indent=2)+"\n")]
    from network_plot import draw
    outputs.append((HERE/"pressat-network.svg",draw(a,b,markers,points,results)))
    for path,body in outputs:
        if args.write:
            path.write_text(body,encoding="utf8")
        elif path.read_text(encoding="utf8") != body:
            raise SystemExit(f"Stale output: {path}")


if __name__ == "__main__":
    main()
