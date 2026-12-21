"""PA Russian pp. 74–79, 96, 98, 188. Diagnostic only, no new fit."""
import csv
import json
from itertools import product
from math import sqrt
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / "data"


def read(name):
    with (DATA / name).open(encoding="utf8", newline="") as f:
        return list(csv.DictReader(f))


def inventory():
    rows = read("pressat-ru96.csv")
    assert len(rows) == len({r["watercourse"] for r in rows}) == 14
    # The row sum deliberately differs from the printed dam total. See p. 96 n. 3.
    for key, total in dict(bridges=31, markedPont=10, dams=20, mills=4).items():
        assert sum(int(row[key] or 0) for row in rows) == total
    assert [r["fords"] for r in rows if r["fords"].startswith(">")] == [">20"]
    assert sum(int(r["fords"].lstrip(">")) for r in rows) == 74
    assert [r["ponds"] for r in rows if r["ponds"].startswith("(")] == ["(3)"]
    assert sum(int(r["ponds"]) for r in rows if r["ponds"].isdigit()) == 15
    print("Table 1: 31 bridges, 10 marked, >74 fords, 15 (18) ponds, 20 dams in rows (19 printed), 4 mills")

    figures = {44: (74,829,913,"model"), 46: (76,1034,1038,"model"),
               47: (78,950,846,"observed-mark"), 146: (188,882,523,"registration")}
    sample = read("pressat-network-sample.csv")
    assert len(sample) == len({r["id"] for r in sample}) == 23
    for r in sample:
        page, w, h, kind = figures[int(r["figure"])]
        if r["id"] == "PA47-8":
            kind = "model"
        if r["id"] == "PA146-5":
            kind = "terrain"
        assert (page,w,h) == tuple(int(r[k]) for k in ("page","width","height"))
        assert kind == r["evidence"] and r["mark"]
        assert 0 <= int(r["x"]) < w and 0 <= int(r["y"]) < h
    assert any(r["id"] == "PA46-4" and r["figure"] == "46" for r in sample)
    print(f"Checked {len(sample)} figure readings, no surveyed coordinates")


def area(vertices):
    return abs(sum(x*v-y*u for (x,y),(u,v) in zip(vertices,vertices[1:]+vertices[:1])))/2


def compare():
    fits = json.loads((DATA/"pressat-results.json").read_text())
    target = sum((7,45,2,53,20))  # PA p. 98, km²
    assert target == 127
    # Inspection crop dimensions before resizing, inspection sizes and ordered frame corners.
    # Follow the inside boundary around the title and legend. No hole filling.
    editions = {
        "WebP": (1373,1536,686,767,[(16,25),(678,24),(671,746),(162,738),(163,249),(17,251)]),
        "Figure53": (2940,2658,980,886,[(38,209),(660,206),(658,24),(945,20),(948,863),(27,851)]),
        "RU48": (1640,1486,820,743,[(31,175),(554,174),(552,20),(793,17),(795,724),(23,714)])
    }
    for name,(w,h,pw,ph,points) in editions.items():
        sx, sy = w/pw, h/ph
        assert all(0 <= x < pw and 0 <= y < ph for x,y in points)
        pixels = area(points)*sx*sy
        print(name, f"{pixels:.0f} px², target scale {sqrt(target*1e6/pixels):.3f} m/px")
        scales = {}
        if name in fits:
            scales["fit"] = fits[name]["scaleMpx_angleDeg"][0]
        if name != "WebP":
            scales["bar"] = 800 / (198 if name == "Figure53" else 110)
        # Exhaustive corner perturbations, one display pixel on each axis.
        values = [area([(x+dx,y+dy) for (x,y),(dx,dy) in zip(points,shifts)])*sx*sy
                  for shifts in product(product((-1,1), repeat=2), repeat=6)]
        for label,scale in scales.items():
            factor = scale**2 / 1e6
            print(f"  {label}: {pixels*factor:.2f} km², corner test "
                  f"{min(values)*factor:.2f}–{max(values)*factor:.2f}")


if __name__ == "__main__":
    inventory()
    compare()
