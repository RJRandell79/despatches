"""Test the estate signature against frozen predictions and visual proxies."""
import csv
from math import atan2, degrees
from stonets import DATA, comparisons, forward, inverse, predict, reference

with (DATA/"knyazkovo.csv").open() as f:
    rows = list(csv.DictReader(f))
sites = {r["id"]:forward(float(r["longitude"]),float(r["latitude"])) for r in rows}
assert len(rows) == len(sites) == 6
assert all(abs(q)<6000 for q in sites.values())
sites.update({k:reference(k) for k in ("G03","G04","G10","G10b","G12")})
links = {"D32":"KO1","D34":"G10","D35":"KO3","D37":"KO3"}


def estate_review():
    rows = comparisons()
    for row in rows:
        if row["id"] in links:
            label = links[row["id"]]
            q = sites[label]
            row.update(proxyLabel=label, proxyLonLat=[round(v,6) for v in inverse(q)],
                       estateXY=[round(q.real,2),round(q.imag,2)])
    assert sum("estateXY" in row for row in rows) == len(links)
    return rows


def position(k):
    return sites[k] if k in sites else predict(k,"area")


if __name__ == "__main__":
    for i in range(32,38):
        k = f"D{i}"
        q = position(k)
        print(k,*(round(v,6) for v in inverse(q)))
    for a,b in list(links.items()) + [
        ("KO3","G10b"),("KO2","G10b"),("D32","D17"),("D34","D18"),
        ("D32","KS1"),("KO1","KS1"),("D30","KS2"),("D19","KS3"),
        ("D32","D33"),("D32","D19"),("D32","D30"),("D34","D19"),
        ("G10","G03"),("G10","G04"),("D34","G03"),("D34","G04"),
        ("D32","D35"),("KO1","KO3"),("D34","D35"),("D34","D37"),("G10","G10b")]:
        v = position(b)-position(a)
        print(a,b,"E N length bearing",round(v.real),round(v.imag),round(abs(v)),
              round(degrees(atan2(v.real,v.imag))%360,1))
    # A common translation cancels from these directed segment differences.
    for a,b in [("D32","D34"),("D32","D35"),("D32","D37"),("D34","D37")]:
        old = position(b)-position(a)
        new = position(links[b])-position(links[a])
        print(a,b,"old / modern / vector mismatch (m)",
              round(abs(old)),round(abs(new)),round(abs(new-old)))
