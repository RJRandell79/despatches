"""Compare supplied search centres with existing proxies without changing any fit."""
import csv
from math import atan2, degrees
from pressat import PLACES, forward
from registration import DATA, read


def targets():
    refs = dict(PLACES, GH=read("terrain-review.csv")["GH"])
    rows = []
    with (DATA / "search-targets.csv").open(encoding="utf8") as f:
        for r in csv.DictReader(f):
            ref = refs[r["compare"]]
            a, b = [forward(float(p["longitude"]), float(p["latitude"])) for p in (r, ref)]
            rows.append(dict(**r, ground=[a.real, a.imag], proxy=[b.real, b.imag],
                             distance=round(abs(a-b)), reference=ref.get("name", "Gorki canopy")))
    assert [r["id"] for r in rows] == [f"T{i:02}" for i in range(1, 10)]
    assert all(r["distance"] < 3000 for r in rows)
    return rows


if __name__ == "__main__":
    points = {}
    for r in targets():
        points[r["id"]] = complex(*r["ground"])
        print(r["id"], r["compare"], r["distance"], r["reference"])
    marks = read("pressat-landmarks.csv")
    west, east = [complex(float(marks[k]["x"]), float(marks[k]["y"])) for k in ("UW", "UE")]
    print("UW–UE at area scale", round(abs(west-east)*8.897, 1))
    points["station"] = forward(35.862587, 55.495975)
    points["church"] = forward(35.818016, 55.527303)
    for a, b in [("station", "T05"), ("T05", "T06"), ("T03", "T04"), ("church", "T01")]:
        d = points[b] - points[a]
        print(a, b, round(abs(d)), round(degrees(atan2(d.real, d.imag)) % 360))
