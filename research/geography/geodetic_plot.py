"""Two local plans and one residual detail, all in local AEQD metres."""
from xml.etree.ElementTree import fromstring

from pressat import forward, PLACES


def plot(frozen,trials,samples,geo,q):
    ink,teal,rust,ochre = "#213b43","#156451","#a44328","#86632d"
    parts = ['<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="820" viewBox="0 0 1200 820">',
             '<title>Borodino • modern control comparisons at Gorki and Utitsa</title>',
             '<rect width="1200" height="820" fill="#faf6ea"/>',
             '<g font-family="Georgia,serif" fill="#213b43">']
    add = parts.append

    def label(x,y,t,size=17,c=ink,anchor="start"):
        add(f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" font-size="{size}" fill="{c}">{t}</text>')

    def line(x,y,u,v,c=ink,w=1):
        add(f'<path d="M{x:.1f} {y:.1f}L{u:.1f} {v:.1f}" stroke="{c}" stroke-width="{w}"/>')

    def dot(x,y,r,c):
        add(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" stroke="{c}" stroke-width="2" fill="#faf6ea"/>')

    def scale(x,y,w,m):
        line(x,y,x+w,y,ink,3)
        label(x+w+9,y+5,f"{m} m",15)

    def polygon(site,screen):
        item, = [f for f in geo["features"] if f["id"]==site]
        path = " ".join("%.2f,%.2f" % screen(forward(*p)) for p in item["geometry"]["coordinates"][0])
        add(f'<polygon points="{path}" stroke="{teal}" stroke-width="2" fill="{teal}" fill-opacity=".35"/>')

    label(40,55,"Borodino    /    Modern geodetic control",34)
    label(1160,52,"DESPATCHES    •    2.1B     /     NORTH UP",16,ink,"end")
    line(40,78,1160,78)
    label(40,117,"Gorki    /    Two protected areas",23)
    label(650,117,"Hollow    /    Predicted positions",23)
    line(610,100,610,446,"#b9af91")
    line(40,465,1160,465,"#b9af91")
    line(610,486,610,740,"#b9af91")

    def left(p):
        d = p-q
        return 502+d.real*.60,162-d.imag*.60

    polygon("MG1",left)
    polygon("MG2",left)
    dot(502,162,5,rust)
    label(490,167,"Canopy estimate",16,rust,"end")
    label(383,339,"MG1",16,teal)
    label(150,429,"MG2",16,teal)
    scale(60,164,120,200)
    label(60,244,"2023 boundaries",17,teal)
    label(60,267,"Excluded from fitting",16)

    x,y = 794,274
    line(x-128,y,x+154,y,"#c8bfa7")
    line(x,y-106,x,y+103,"#c8bfa7")
    dot(x,y,60,"#c8bfa7")
    for k,(dx,dy,t) in zip(("baseline","area","terrainArea","raysPins"),
                           [(-8,25,"Original"),(-9,22,"Network"),(-8,-14,"Terrain"),(-17,-12,"Free")]):
        e,n,d = frozen[k]["residual"]
        u,v = x+2*e,y-2*n
        line(x,y,u,v,rust,1.8)
        dot(u,v,4,rust)
        label(u+dx,v+dy,t,15,rust,"end" if dx<0 else "start")
    dot(x,y,4,ink)
    scale(661,403,100,50)
    label(975,205,"Ring radius 30 m",16,ochre)
    label(975,230,"Based on PA fig. 147",15,ochre)
    label(975,279,"Origin at canopy",16)
    label(975,303,"Network and terrain",15)
    label(975,324,"use 8.897 m/px.",15)
    label(650,440,"The ring illustrates size. The rim remains unsurveyed.",16)

    label(40,506,"Utitsa    /    Five relief samples",23)
    p = PLACES["G31"]
    centre = forward(float(p["longitude"]),float(p["latitude"]))

    def utitsa(z):
        return 276+(z-centre).real*1.12,692-(z-centre).imag*1.12

    polygon("MU1",utitsa)
    label(365,562,"MU1 · memorial",16,teal)
    for i,r in enumerate(samples):
        u,v = utitsa(forward(float(r["longitude"]),float(r["latitude"])))
        dot(u,v,4,ochre)
        label(u,v-13,r["display_m"],16,ochre,"middle")
    dot(276,692,4,ink)
    label(286,713,"G31",15)
    scale(57,568,112,100)
    label(40,745,"TessaDEM heights in metres · G31 denotes the hill as a whole.",15)

    label(650,506,"Six village checks    /    RMS in metres",23)
    label(1045,550,"Free scale",16,ink,"end")
    label(1150,550,"8.897 m/px",16,ink,"end")
    for i,(key,t) in enumerate([("repeat","Terrain trial"),("addGH","Add hollow"),("omitUtitsa","Add hollow, omit Utitsa")]):
        y = 588+41*i
        label(650,y,t,18)
        for j,kind in enumerate(["free","area"]):
            label(1045+j*105,y,'%.2f' % trials[key+"_"+kind]["check"][1],18,ink,"end")
    label(650,723,"Removing the southern tie makes the free scale unstable.",16,rust)
    line(40,766,1160,766)
    label(40,795,"Moscow Region 35РВ-462 and 463   ·   Pressat via PA   ·   Google Maps, CNES / Airbus and Maxar   ·   TessaDEM (ODbL 1.0)",15)
    body = "\n".join(parts+["</g></svg>",""])
    fromstring(body)
    return body
