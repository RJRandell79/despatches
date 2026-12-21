"""Rights-safe plate of derived observations, no basemap."""
from xml.etree.ElementTree import fromstring


def draw(a,b,markers,points,results):
    ink,green,red,gold = "#233d43","#186958","#ac4229","#90622c"
    parts = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1180 900" width="1180" height="900">',
             '<title>French survey • Three provisional ties and six checks at Borodino</title>',
             '<rect width="1180" height="900" fill="#faf7ed"/>',
             '<g font-family="Georgia,serif" fill="#233d43">']
    add = parts.append

    def label(x,y,t,size=16,c=ink,anchor="start"):
        add(f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" fill="{c}" text-anchor="{anchor}">{t}</text>')

    def line(x,y,u,v,c=ink,w=1):
        add(f'<path d="M{x:.1f} {y:.1f}L{u:.1f} {v:.1f}" stroke="{c}" stroke-width="{w}"/>')

    def dot(x,y,c,r=4):
        add(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" stroke="{c}" stroke-width="2" fill="#fffdf8"/>')

    def cross(x,y,c):
        line(x-5,y-5,x+5,y+5,c,2)
        line(x+5,y-5,x-5,y+5,c,2)

    def screen(q):
        return 365+.045*q.real, 415-.045*q.imag

    def image(z):
        return screen(a*z+b)

    label(36,45,"Borodino    /    Survey marks at 8.897 m/px",32)
    label(1140,43,"DESPATCHES     •     2.1     /     DIAGNOSTIC",16,ink,"end")
    for k in range(-6000,6100,2000):
        x,y = screen(complex(k,k))
        line(x,102,x,734,"#dfd7c6")
        line(31,y,705,y,"#dfd7c6")
    for x,y,w,h in [(0,0,1373,1536),(697,637,173,137),(510,550,185,225),
                    (320,1155,188,375),(34,34,1295,110),(36,144,113,352),(741,1394,128,98)]:
        ps = " ".join("%.1f,%.1f" % image(complex(i,-j)) for i,j in
                      [(x,y),(x+w,y),(x+w,y+h),(x,y+h)])
        fill = "#d7a356" if x else "none"
        add(f'<polygon points="{ps}" stroke="#ad956e" fill="{fill}" fill-opacity=".22"/>')
    label(82,172,"N",19)
    add('<path d="M89 180l-7 26 7-5 7 5Z"/>')
    line(89,195,89,231)
    line(93,654,183,654,ink,3)
    label(93,644,"0")
    label(183,644,"2 km",16,ink,"end")
    label(755,106,"Ground comparisons",24)
    label(1039,141,"First fit",16,ink,"end")
    label(1140,141,"127 km²",16,ink,"end")
    names = ["Borodino ray","Staroye Selo","Utitsa pair","Fomkino","Shevardino",
             "Semyonovskoye","Bezzubovo","Novoye","Psarevo"]
    for i,((z,q),k) in enumerate(markers):
        c = green if i<3 else red
        x,y = screen(q)
        u,v = image(z)
        line(x,y,u,v,c,2)
        dot(x,y,c)
        cross(u,v,c)
        label(x+12,y+18,str(i+1),17,c)
        t = 171+29*i+(12 if i>=3 else 0)
        label(755,t,f"{i+1}    {names[i]}",17,c)
        if i>=3:
            d = results["baseline"]["vectors"][k][2]
            label(1039,t,f"{d:.0f} m",16,ink,"end")
        label(1140,t,f"{abs(a*z+b-q):.0f} m",16,c,"end")
    line(755,438,1140,438)
    label(755,466,"Six checks • RMS",18)
    for x,key in [(1039,"baseline"),(1140,"area")]:
        label(x,466,"%.2f m" % results[key]["check"][1],18,ink,"end")
    label(755,504,"1–3 provisional ties   /   4–9 held out")
    label(755,531,"Circle to cross · reference to fitted position")
    label(755,578,"On the drawing",24)
    for x,name,centre,keys in [
        (845,"Gorki","PA46-4",["PA47-4","PA47-5","PA46-4","GH"]),
        (1051,"Utitsa","pins",["PA47-6","PA47-7","UW","UE"])]:
        label(x,611,name,18,ink,"middle")
        for key in keys:
            d = a*(points[key]-points[centre])/4
            u,v = x+d.real,695-d.imag
            if key.startswith("PA47"):
                dot(u,v,red,6)
            else:
                cross(u,v,green)
        line(x-25,729,x+25,729)
        label(x,750,"200 m",14,ink,"middle")
    label(755,782,"Ring = puncture    /    Cross = ray or terrain")
    label(36,774,"Grid 2 km   ·   Local north   ·   Amber boxes flag repairs or distortion",17,gold)
    line(36,807,1140,807)
    label(36,838,"The insets show agreement on paper. Their scales are nominal. No station has a surveyed ground fix.",19)
    label(36,871,"Pressat, Chevrier and Regnault   ·   RGVIA 846/16/3803 f. 1   ·   PA figs. 46, 47, 54, 146–147   ·   Modern proxies from SRC-NOTE-002",15)
    svg = "\n".join(parts+["</g></svg>",""])
    fromstring(svg)
    return svg
