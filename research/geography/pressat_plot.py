"""Draw original measurements only. Coordinates in boxes are native WebP edge estimates."""
from math import atan2, degrees
from xml.etree.ElementTree import fromstring


def draw(model, pairs, picks):
    scale = .055
    def screen(q):
        return 455+scale*q.real, 465-scale*q.imag

    def pixel(x,y):
        return screen(model(complex(x,-y)))

    ink, fit, check, risk = "#273c41", "#225f76", "#a33823", "#94641f"
    parts = ['<svg xmlns="http://www.w3.org/2000/svg" width="1220" height="930" viewBox="0 0 1220 930">',
             '<title>Pressat • Borodino, provisional alignment residuals</title>',
             '<rect width="1220" height="930" fill="#faf6eb"/>',
             '<g font-family="Georgia,serif" fill="#273c41">']
    add = parts.append

    def label(x,y,t,size=16,color=ink,anchor="start"):
        add(f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" fill="{color}" text-anchor="{anchor}">{t}</text>')

    def box(x,y,w,h,color,fill,opacity=1):
        ps = " ".join("%.1f,%.1f" % pixel(u,v) for u,v in
                      [(x,y),(x+w,y),(x+w,y+h),(x,y+h)])
        add(f'<polygon points="{ps}" stroke="{color}" fill="{fill}" fill-opacity="{opacity}"/>')

    label(36,43,"Borodino   /   The French survey",32)
    label(1180,41,"DESPATCHES     •     GEOGRAPHY     /     2.1",15,ink,"end")
    box(0,0,1373,1536,ink,"#f5efdf")
    for k in range(-6000,7000,2000):
        x,y = screen(complex(k,k))
        add(f'<path d="M{x:.1f} 145V775 M123 {y:.1f}H790" stroke="#ded8c8" fill="none"/>')
    # Native page axes, upper left. Broad warnings only, no traced edges.
    box(35,117,1296,1376,"#b8af94","none")
    box(35,500,285,975,"#b8af94","#e9e1cb")
    label(308,213,"Title and manuscript key",17,"#857963","middle")
    for name,x,y,w,h in [("A",697,637,173,137),("B",510,550,185,225),
                         ("C",320,1155,188,375),("D",34,34,1295,110),
                         ("E",36,144,113,352),("F",741,1394,128,98)]:
        box(x,y,w,h,risk,"#e2b96d",.32)
        label(*pixel(x+32,y+h-26),name,17,risk)
    # Private overlay insertion point, matrix maps original image edges directly.
    origin = pixel(0,0)
    matrix = [v-o for pt in (pixel(1,0),pixel(0,1)) for v,o in zip(pt,origin)]
    add('<!-- WEBP matrix('+' '.join(f'{n:.9f}' for n in matrix+list(origin))+') -->')
    add('<path d="M110 223V163 L103 187 L110 182 L117 187 L110 163" fill="#273c41" stroke="#273c41"/>')
    label(110,155,"N",18,ink,"middle")
    add('<path d="M128 733v7h110v-7 M183 740v-7" stroke="#273c41" stroke-width="2" fill="none"/>')
    label(128,725,"0")
    label(238,725,"2 km",16,ink,"end")
    label(904,123,"Distance from reference",23)
    label(904,152,"Circle = modern proxy",16)
    label(904,175,"Arrow tip = fitted symbol",16)
    offsets = [(-10,-12), (14,-8),(-12,24),(13,18),(-15,-10),(-12,-9),(14,7),(-16,28),(12,-10),(12,4)]
    for i,((z,q),row,(dx,dy)) in enumerate(zip(pairs,picks,offsets)):
        color = fit if row["role"]=="fit" else check
        x,y = screen(q)
        u,v = screen(model(z))
        angle = degrees(atan2(v-y,u-x))
        add(f'<path d="M{x:.1f} {y:.1f}L{u:.1f} {v:.1f}" stroke="{color}" stroke-width="2"/>')
        add(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="4" stroke="{color}" stroke-width="2" fill="#fff"/>')
        add(f'<path transform="translate({u:.1f} {v:.1f}) rotate({angle:.2f})" d="M0 0L-7 -4V4Z" fill="{color}"/>')
        key = row["id"][-2:]
        label(x+dx,y+dy,key,18,color,"end" if dx<0 else "start")
        if i in (0,4):
            label(904,211+i*36,("FIT   /   4" if i==0 else "HELD OUT   /   6"),15,color)
        line = 239+i*27+(40 if i>=4 else 0)
        names = ["Borodino church","Gorki","Doronino","Utitsa","Fomkino","Shevardino",
                 "Semyonovskoye","Bezzubovo","Novoye","Psarevo"]
        label(904,line,key+"    "+names[i],17,color)
        label(1180,line,f"{abs(model(z)-q):.0f} m",17,color,"end")
    label(904,576,"Approximate risk areas",22,risk)
    for i,t in enumerate(["A    Semyonovskoye rotation","B    Borodino to Raevsky tear",
                          "C    Gryaz overlap","D    Eastern addition",
                          "E    Moskva course","F    Western margin"]):
        label(904,610+27*i,t,17,risk)
    label(904,785,"Grid spacing  2 km   ·   Local north")
    label(904,812,"Vectors shown at map scale")
    label(904,839,"Short arrows overlap their circles.")
    rms = (sum(abs(model(z)-q)**2 for z,q in pairs[4:])/6)**.5
    label(38,873,f"Diagnostic only    /    Six checks, {rms:.1f} m RMS    •    Outline follows the image, not the extent of surveyed ground.",19)
    label(38,904,"Pressat, Chevrier and Regnault   ·   RGVIA 846/16/3803 f. 1 via supplied WebP   ·   PA figs. 1, 52–53   ·   Modern proxies from SRC-NOTE-002",15)
    body = "\n".join(parts+["</g></svg>",""])
    fromstring(body)
    return body
