"""Paper-space diagnostics. No survey coordinates inferred or used for fitting."""
import csv
import json
from collections import Counter
from math import atan, degrees, radians, sin
from registration import DATA, read

SCALE = 8.897


def plates():
    return {k: p for source in ("drainage","stonets","knyazkovo")
            for k,p in json.loads((DATA/f"pressat-{source}.json").read_text()).items()
            if "similarity" in p and k != "49"}


def apply(p, x, y):
    (a,b,u),(c,d,v) = p["similarity"]["matrix"]
    return complex(a*x+b*y+u, c*x+d*y+v)


def observations():
    models = json.loads((DATA/"pressat-regions.json").read_text()) | plates()
    with (DATA/"drainage-picks.csv").open(encoding="utf8") as f:
        rows = list(csv.DictReader(f))
    assert [r["id"] for r in rows] == [f"D{i:02}" for i in range(1,38)]
    for r in rows:
        if r["figure"] == "M02":
            r["xy"] = [int(r["x"]),int(r["y"])]
            assert 0 <= r["xy"][0] < 1373 and 0 <= r["xy"][1] < 1536
            continue
        p = models[r["figure"]]
        x,y = int(r["x"]), int(r["y"])
        assert 0 <= x < p["width"] and 0 <= y < p["height"]
        z = apply(p,x,y)
        assert 0 < z.real < 1373 and 0 < z.imag < 1536
        r["xy"] = [round(z.real,3),round(z.imag,3)]
    return rows


def line(samples, x):
    # Ordinary least squares of native y on x along one ray segment.
    u,v = [sum(col)/len(col) for col in zip(*samples)]
    slope = sum((a-u)*(b-v) for a,b in samples)/sum((a-u)**2 for a,b in samples)
    return v+slope*(x-u), degrees(atan(slope))


def audit():
    with (DATA/"pressat-index.csv").open(encoding="utf8") as f:
        rows = list(csv.DictReader(f))
    assert len(rows) == len({r["id"] for r in rows}) == 40
    assert Counter(r["type"] for r in rows) == {"place":33,"water":7}
    assert all(not r["reference"] or r["reference"] in read("gazetteer.csv") for r in rows)
    assert all(None not in r and None not in r.values() for r in rows)
    print("Place readings", Counter(r["reading"] for r in rows if r["type"]=="place"))
    points = {r["id"]:complex(*r["xy"]) for r in observations()}
    for a,b in [(3,4),(6,7),(9,10),(14,15),(1,2)]:
        d = abs(points[f"D{a:02}"] - points[f"D{b:02}"])
        print(a,b,round(d,2),"WebP px",round(d*SCALE,1),"m equivalent")
    # Invert the established patch transfer, with north-positive output y.
    m = json.loads((DATA/"pressat-network.json").read_text())["imageModels"]["146"]["similarity"]
    for k in ("D01","D02"):
        at = (points[k].conjugate()-complex(*m["origin"]))/complex(*m["dx"])
        print(k,"in fig 146",round(at.real),round(-at.imag),"of 882 x 523")
    native = json.loads((DATA/"pressat-regions.json").read_text())["55"]
    metres = abs(apply(native,1,0)-apply(native,0,0))*SCALE
    # Peaks of mean R-G over five columns near visible tracks in PDF object 250.
    for seam, left, right in [
        (547, [(490,281),(500,282),(510,282),(520,283)],
         [(570,277),(580,278),(590,278),(600,279),(610,280),(620,280),(630,281)]),
        (533, [(350,426),(360,423),(370,420),(390,414),(400,411),(410,409),(420,406),(430,403)],
         [(610,341),(620,338),(630,336),(640,333),(650,330),(660,327),(670,325),(680,321),(690,319),(700,316)])]:
        a, alpha = line(left,seam)
        b, beta = line(right,seam)
        print("ray",seam,"left minus right",round(a-b,2),"px",round((a-b)*metres,1),
              "m equivalent",round(alpha-beta,2),"degrees")
    for k in ("D01","D02","D15","D16"):
        radius = abs(points[k]-complex(783.5,705.5))*SCALE
        print(k,"2 degree shift",round(2*radius*sin(radians(1)),1),"m")
    for width in (4,5):
        print("overlap mm",width,"m",round(width*14.4,1),"WebP px",round(width*14.4/SCALE,2))


if __name__ == "__main__":
    audit()
