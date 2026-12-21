"""Compare frozen fits with the published reconstruction. Never refit."""
import json
from drainage import DATA, observations
from pressat import PLACES, forward, inverse

models = json.loads((DATA/"pressat-network.json").read_text())["groundModels"]
picks = {r["id"]:complex(*r["xy"]) for r in observations()}
# Figure 145, printed p.187. Pixel origin top left, east right and north up.
detail = {"D07":(329,395),"D08":(396,395),"D12":(645,282),
          "D13":(870,280),"D31":(870,280),"D17":(904,345),"D18":(897,430)}


def reference(key):
    r = PLACES[key]
    return forward(float(r["longitude"]),float(r["latitude"]))


def predict(key, model):
    m = models[model]
    return complex(*m["a"])*picks[key].conjugate()+complex(*m["b"])


def publication(key):
    x,y = detail[key]
    return reference("G02")+complex(x-359,335-y)*500/111


def comparisons():
    rows = observations()
    for row in rows:
        if row["id"] in detail:
            q = publication(row["id"])
            row["fig145"] = [round(q.real,2),round(q.imag,2)]
    return rows


if __name__ == "__main__":
    print("id,area_lon,area_lat,baseline_gap_m,fig145_delta_E_m,fig145_delta_N_m")
    for key in list(detail)+[f"D{i}" for i in range(19,31)]:
        q = predict(key,"area")
        delta = q-publication(key) if key in detail else None
        print(key,*(round(n,5) for n in inverse(q)),round(abs(q-predict(key,"baseline"))),
              round(delta.real) if delta is not None else "",
              round(delta.imag) if delta is not None else "",sep=",")
    for key in ("G10","G10b"):
        print(key,"to D18 (area), m",round(abs(reference(key)-predict("D18","area"))))
    for a,b in [("D12","D13"),("D12","D31"),("D13","D17"),("D17","D18")]:
        print(a,b,"area / fig145 chord, m",round(abs(predict(a,"area")-predict(b,"area"))),
              round(abs(publication(a)-publication(b))))
