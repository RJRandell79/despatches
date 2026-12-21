"""Validate the PS crosswalk and export the supplied eleven-column settlement view."""
import argparse
import csv
import json
import re
from collections import Counter

from registration import DATA, read


def records():
    with (DATA / "pressat-index.csv").open(encoding="utf8") as source:
        rows = [r for r in csv.DictReader(source) if r["type"] == "place"]
    assert [r["id"] for r in rows] == [f"PS{i:02}" for i in range(1,34)]
    assert len({r["nameRu"] for r in rows}) == 33
    assert [r["id"] for r in rows if not r["inventoryPage"]] == ["PS20"]
    assert [r["id"] for r in rows if not r["indexPage"]] == ["PS22"]
    refs = read("gazetteer.csv")
    for r in rows:
        assert None not in r and None not in r.values()
        assert not r["reference"] or r["reference"] in refs
        assert r["indexPage"] in ("","231")
        assert not r["inventoryPage"] or 115 <= int(r["inventoryPage"]) <= 123
        assert r["settlementType"] in ("selo","seltso","derevnya")
        assert all(r[k] for k in ("name","nameRu","notes","damageClass","symbol"))
        assert bool(r["label1815"]) == (r["id"] == "PS14")
        assert bool(r["label"]) == bool(r["mark"])
        assert bool(r["label"]) == (r["labelStatus"] not in ("unlabeled","torn_away"))
        assert re.fullmatch(r"X|[1-9][0-9]*[?]?|", r["mark"])
        assert r["reading"] == dict(generic="generic", swapped="other", incorrect="other",
                                     correct="matched", unlabeled="absent", torn_away="lost")[r["labelStatus"]]
    return rows


def supplied(r):
    mark = r["mark"]
    label = r["label"] or (r["label1815"]+" (on 1815 copy)" if r["label1815"] else None)
    name = {"PS03":"Ashchepkovo (Atchenkovo)", "PS29":"Uspenskoye (Kriushino)"}.get(r["id"], r["name"])
    return dict(id=int(r["id"][2:]), true_name_en=name, true_name_ru=r["nameRu"],
                settlement_type=r["settlementType"], french_label=label, label_status=r["labelStatus"],
                house_count_label=mark+" m." if mark else None,
                house_count_num=int(mark.rstrip("?")) if mark and mark!="X" else None,
                damage_class=r["damageClass"], map_symbol_color=r["symbol"], notes=r["notes"])


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--json")
    parser.add_argument("--csv")
    args = parser.parse_args()
    data = [supplied(r) for r in records()]
    if args.json:
        with open(args.json,"x",encoding="utf8") as f:
            json.dump(data,f,ensure_ascii=False,indent=2)
            f.write("\n")
    if args.csv:
        with open(args.csv,"x",encoding="utf8",newline="") as f:
            writer = csv.DictWriter(f,fieldnames=list(data[0]))
            writer.writeheader()
            writer.writerows(data)
    print(len(data),Counter(r["label_status"] for r in data))
    print("Numeric labels",sum(r["house_count_num"] is not None for r in data))
