"use strict";
const $ = (id) => document.getElementById(id);
const { points, models, checks } = survey;
const research =
  "https://github.com/RJRandell79/despatches/blob/feature/battlefield-reconstruction/research/geography/";
const names = Object.keys(points);
let selected = "FR06",
  active,
  image,
  queued = false;
const linked = () => $("linked").getAttribute("aria-pressed") === "true";
const signed = (n) => (n < 0 ? "−" : "+") + Math.abs(n).toFixed(1);
const distance = ([x, y]) => Math.hypot(x, y);
const minus = (p, q) => [p[0] - q[0], p[1] - q[1]];
const coord = (p) => p.lon.toFixed(5) + "° E · " + p.lat.toFixed(5) + "° N";

// q = a (x - iy) + b. Map coordinates are east, north in metres.
function predict({ a: [r, i], b: [e, n] }, [x, y]) {
  return [e + r * x + i * y, n + i * x - r * y];
}
function role(m, k) {
  if (m.controls.includes(k)) return "Control";
  if (checks.includes(k)) return "Check";
  return k === "GH" ? "Canopy check" : "Context";
}
function residual(m, k) {
  return minus(predict(m, points[k].xy), points[k].ground);
}
function screen(v, position) {
  const [x, y] = minus(position, v.center);
  return [v.w / 2 + x * v.scale, v.h / 2 - y * v.scale];
}
function world(v, [x, y]) {
  return [v.center[0] + (x - v.w / 2) / v.scale, v.center[1] - (y - v.h / 2) / v.scale];
}
function sync(v) {
  if (v.onSync) return v.onSync(v);
  active = v;
  if (linked())
    for (const other of views) {
      other.center = v.center.slice();
      other.scale = v.scale;
    }
  requestDraw();
}
function zoom(v, ratio, from = [v.w / 2, v.h / 2], to = from) {
  const anchor = world(v, from);
  v.scale = Math.min(5, Math.max(0.012, v.scale * ratio));
  v.center = minus(v.center, minus(world(v, to), anchor));
  sync(v);
}
function overview(full = false) {
  for (const v of views) {
    v.center = full ? [280, 150] : [360, -280];
    v.scale = full ? Math.min(v.w / 10000, v.h / 13100) : Math.min(v.w / 8900, v.h / 7500);
  }
  requestDraw();
}
function inspect(k, focus = false) {
  if (focus) clearPlace();
  if (drainagePick()) {
    $("drainList").value = "";
    updateReview();
  }
  selected = k;
  $("points").value = k;
  const p = points[k];
  $("tag").textContent = k + "  /  " + p.confidence;
  $("coord").textContent = coord(p);
  for (const v of views) {
    const d = residual(v.model, k);
    const stats = $("stats" + v.letter);
    stats.innerHTML =
      "<strong>" +
      v.letter +
      "</strong>" +
      role(v.model, k) +
      "<div>" +
      distance(d).toFixed(1) +
      " m</div><small>E " +
      signed(d[0]) +
      " m · N " +
      signed(d[1]) +
      " m</small>";
    if (focus) {
      v.center = p.ground.slice();
      const span =
        Math.max(...views.map((t) => distance(residual(t.model, k)))) * Number($("factor").value);
      v.scale = Math.min(v.w, v.h) / Math.max(900, 3.4 * span);
    }
  }
  requestDraw();
}
function requestDraw() {
  if (queued) return;
  queued = true;
  requestAnimationFrame(() => {
    queued = false;
    for (const v of views) { draw(v); markSearch(v,v.canvas.getContext("2d")); }
    const [x, y] = active.center;
    $("position").textContent = "Centre  ·  E " + signed(x) + "   N " + signed(y) + " m";
  });
}
const drainagePick = () => survey.drainage.find(p => p.id === $("drainList").value);
for (const p of survey.drainage) {
  $("drainList").add(new Option(p.id+" · "+p.site+" · "+p.figure,p.id));
}
const pickSource = d => d.figure === "M02" ? "M02 WebP" : "Fig. "+d.figure;
const plateNames = {65:"Eastern woodland signs",71:"Maslovo regrowth",72:"Eastern roads",86:"Moskva estates",96:"Right flank",66:"Utitsa Wood",67:"Mzhut · French panel",70:"Old road",80:"Yelnya",97:"Shevardino",99:"Western approaches",74:"Roads",92:"Central works",94:"Borodino",95:"Gorki works",69:"Knyazkovo",61:"Maloye",81:"Psarevo",83:"Rykachevo",87:"Stonets estates",51:"Cirque",59:"Stonets",63:"River mouths",100:"Sheet damage",146:"Registration mesh",52:"Gorki",53:"Doronino",54:"Utitsa",55:"Semyonovsky stream",58:"Kolocha",68:"Field boundaries"};
const plates = survey.plates || {};
for (const [id, plate] of Object.entries(plates)) {
  $("plateList").add(new Option(id + " · " + plateNames[id], id));
  // The left half of fig. 67 is an independent cadastral comparison.
  plate.left = id === "67" ? 504 : 0;
  plate.image = new Image();
  plate.image.onload = requestDraw;
  plate.image.src = plate.url;
  $("plateRow").hidden = $("plateNote").hidden = false;
}
for (const t of survey.targets) $("targetList").add(new Option(t.name, t.id));
const target = () => survey.targets.find(t => t.id === $("targetList").value);
const detail = () => plates[$("plateList").value];

function updateReview() {
  if (placePin && (target() || detail() || drainagePick())) clearPlace();
  const t = target(), id = $("plateList").value;
  $("targetNote").textContent = t
    ? t.latitude+"° N, "+t.longitude+"° E. "+t.note
    : "Blue crosses mark proposed search centres only. Choose one to centre both views.";
  const line = [];
  const d = drainagePick();
  $("drainNote").hidden = !d;
  if (d) {
    const spread = distance(minus(...views.map(v => predict(v.model,d.xy))));
    $("drainNote").textContent = d.description+". "+pickSource(d)+" ("+d.x+", "+d.y+"). Violet rings follow the fits. Distances between fits measure model disagreement only.";
    const cross = d.estateXY || d.fig145;
    if (cross) {
      const gaps = views.map(v => Math.round(distance(minus(predict(v.model,d.xy),cross))));
      if (!d.estateXY) $("drainNote").textContent += " Blue cross marks the related Fig. 145 estimate.";
      line.push((d.proxyLabel || "Fig. 145")+" (+) · A "+gaps[0]+" m · B "+gaps[1]+" m");
    }
    line.push(d.id+" · "+d.site+" · "+spread.toFixed(1)+" m between fits · no ground fix");
  }
  if (t) line.push("Search only · "+t.name+" (+) · "+t.distance+" m from "+t.reference+" ("+t.compare+", ring)");
  if (id) line.push("Fig. "+id+" · "+plateNames[id]+" · image match");
  if (d) {
    $("points").value = d.id;
    $("tag").textContent = d.id+" / possible";
    $("coord").textContent = pickSource(d)+" · "+d.x+", "+d.y+" px";
    for (const pane of views) {
      const [east,north] = predict(pane.model,d.xy);
      $("stats"+pane.letter).innerHTML = "<strong>"+pane.letter+"</strong>Projection"+
        "<small>E "+signed(east)+" m</small><small>N "+signed(north)+" m</small>";
    }
  } else inspect(selected);
  $("review").textContent = line.join(" / ");
  $("review").hidden = !line.length;
  requestDraw();
}
$("drainList").onchange = () => {
  const d = drainagePick();
  if (d) {
    $("targetList").value = "";
    $("plateList").value = plates[d.figure] ? d.figure : "";
  }
  updateReview();
};
$("targetList").onchange = () => {
  if (target()) $("drainList").value = "";
  updateReview();
};
$("plateList").onchange = updateReview;
$("locate").onclick = () => {
  if ($("layersDialog").open) $("layersDialog").close();
  const t = target(), p = detail();
  const d = drainagePick();
  if (!t && !p && !d) return;
  const v = views[0];
  let centre, extent;
  if (d) {
    const [a,b] = views.map(pane => predict(pane.model,d.xy));
    centre = a.map((n,i) => (n+b[i])/2);
    extent = Math.max(850, distance(minus(a,b))*2);
    const cross = d.estateXY || d.fig145;
    if (cross) extent = Math.max(extent, distance(minus(centre,cross))*2.6);
  } else if (t) {
    centre = t.ground.map((n,i) => (n+t.proxy[i])/2);
    extent = Math.max(600, t.distance*1.7);
  } else {
    const [[a,b,x],[c,d,y]] = p.similarity.matrix;
    centre = predict(v.model,[x+(a*(p.width+p.left)+b*p.height)/2,y+(c*(p.width+p.left)+d*p.height)/2]);
    extent = Math.hypot(a,c)*Math.max(p.width-p.left,p.height)*distance(v.model.a)*1.35;
  }
  // Keep the inspector on a historical observation, never on a search coordinate.
  const reference = t?.compare ?? ({52:"G03",53:points.FR03.ref,54:"G31",55:points.FR07.ref,68:"G31"})[$("plateList").value];
  const related = names.find(k => points[k].ref === reference);
  if (related && !d) inspect(related);
  for (const pane of views) {
    pane.center = centre.slice();
    pane.scale = Math.min(pane.w,pane.h)/extent;
  }
  requestDraw();
};

function markSearch(v,c) {
  if (placePin) {
    const [x,y] = screen(v,placePin.proxy);
    c.save(); c.beginPath(); c.arc(x,y,20,0,Math.PI*2);
    c.strokeStyle = "#fffdf0"; c.lineWidth = 6; c.stroke();
    c.strokeStyle = "#134977"; c.lineWidth = 3; c.stroke(); c.restore();
  }
  const d = drainagePick();
  if (d) {
    const [x,y] = screen(v,predict(v.model,d.xy));
    c.save();
    c.beginPath();
    c.arc(x,y,12,0,Math.PI*2);
    c.lineWidth = 5; c.strokeStyle = "#fffdf4"; c.stroke();
    c.lineWidth = 2.5; c.strokeStyle = "#652465"; c.stroke();
    const cross = d.estateXY || d.fig145;
    if (cross) {
      const [u,w] = screen(v,cross);
      c.beginPath();
      c.moveTo(x,y); c.lineTo(u,w);
      c.setLineDash([4,4]); c.strokeStyle = "#134977"; c.stroke();
      c.setLineDash([]);
      c.beginPath(); c.moveTo(u-10,w); c.lineTo(u+10,w);
      c.moveTo(u,w-10); c.lineTo(u,w+10);
      c.strokeStyle = "#fffdf4"; c.lineWidth = 5; c.stroke();
      c.strokeStyle = "#134977"; c.lineWidth = 2.5; c.stroke();
    }
    c.fillStyle = "#652465"; c.fillRect(x-1.5,y-1.5,3,3);
    c.restore();
  }
  const t = target();
  if (!t) return;
  const [x,y] = screen(v,t.ground);
  const [u,w] = screen(v,t.proxy);
  c.save();
  c.beginPath();
  c.arc(u,w,17,0,Math.PI*2);
  c.moveTo(x-13,y); c.lineTo(x+13,y);
  c.moveTo(x,y-13); c.lineTo(x,y+13);
  c.strokeStyle = "#fffcf0"; c.lineWidth = 5; c.stroke();
  c.strokeStyle = "#134977"; c.lineWidth = 2.5; c.stroke();
  c.restore();
}

const masks = [
  [697, 637, 173, 137],
  [510, 550, 185, 225],
  [320, 1155, 188, 375],
  [34, 34, 1295, 110],
  [36, 144, 113, 352],
  [741, 1394, 128, 98],
];
function base(v, c) {
  const m = v.model;
  const [x, y] = screen(v, m.b);
  const [a, b] = m.a.map((t) => t * v.scale);
  c.save();
  // Invert north for the canvas; both axes of the raster start at the upper left.
  c.transform(a, -b, b, a, x, y);
  c.globalAlpha = v.alpha;
  if (image) c.drawImage(image, 0, 0);
  const plate = detail();
  if (plate?.image.naturalWidth) {
    const [[r,s,u],[t,w,z]] = plate.similarity.matrix;
    c.save();
    c.transform(r,t,s,w,u,z);
    c.beginPath();
    c.rect(plate.left,0,plate.width-plate.left,plate.height);
    c.clip();
    c.clearRect(plate.left,0,plate.width-plate.left,plate.height);
    c.drawImage(plate.image,0,0);
    c.strokeStyle = "#134977";
    c.lineWidth = 1.5 / (Math.hypot(a,b)*Math.hypot(r,t));
    c.strokeRect(plate.left,0,plate.width-plate.left,plate.height);
    c.restore();
  }
  c.strokeStyle = "#77603c";
  c.lineWidth = 1 / Math.hypot(a, b);
  c.strokeRect(0, 0, 1373, 1536);
  if ($("damage").checked)
    for (const box of masks) {
      c.fillStyle = "#dd922843";
      c.fillRect(...box);
      c.strokeRect(...box);
    }
  c.restore();
  const step = unit(130 / v.scale);
  if ($("grid").checked) {
    const [left, top] = world(v, [0, 0]);
    c.beginPath();
    for (let e = Math.ceil(left / step) * step; e < left + v.w / v.scale; e += step) {
      const u = screen(v, [e, 0])[0];
      c.moveTo(u, 0);
      c.lineTo(u, v.h);
    }
    for (let n = Math.floor(top / step) * step; n > top - v.h / v.scale; n -= step) {
      const u = screen(v, [0, n])[1];
      c.moveTo(0, u);
      c.lineTo(v.w, u);
    }
    c.strokeStyle = image ? "#453b2840" : "#705e4238";
    c.stroke();
  }
  if ($("modern").checked)
    for (const ring of survey.outlines) {
      c.beginPath();
      for (const z of ring) c.lineTo(...screen(v, z));
      c.strokeStyle = "#235c46";
      c.lineWidth = 2;
      c.stroke();
      c.fillStyle = "#23674655";
      c.fill();
    }
}
function unit(m) {
  const n = 10 ** Math.floor(Math.log10(m));
  return (m / n >= 5 ? 5 : m / n >= 2 ? 2 : 1) * n;
}
function arrow(c, x, y, dx, dy, chosen) {
  const len = Math.hypot(dx, dy);
  c.save();
  c.translate(x, y);
  c.rotate(Math.atan2(dy, dx));
  c.beginPath();
  c.moveTo(0, 0);
  c.lineTo(len, 0);
  c.strokeStyle = "#fff9e4";
  c.lineWidth = chosen ? 5 : 3.5;
  c.stroke();
  c.strokeStyle = chosen ? "#a32914" : "#a14829";
  c.lineWidth = chosen ? 3 : 2;
  c.stroke();
  c.fillStyle = c.strokeStyle;
  if (len > 11) {
    c.beginPath();
    c.moveTo(len, 0);
    c.lineTo(len - 8, -4.5);
    c.lineTo(len - 8, 4.5);
    c.fill();
  } else {
    c.beginPath();
    c.arc(len, 0, 2.5, 0, Math.PI * 2);
    c.fill();
  }
  c.restore();
}
function symbol(c, x, y, type, chosen) {
  c.save();
  c.translate(x, y);
  if (chosen) {
    c.beginPath();
    c.arc(0, 0, 9, 0, Math.PI * 2);
    c.strokeStyle = "#fff8d7";
    c.lineWidth = 5;
    c.stroke();
    c.strokeStyle = "#a3311b";
    c.lineWidth = 2;
    c.stroke();
  }
  c.beginPath();
  if (type === "Context") c.rotate(Math.PI / 4);
  if (type.includes("check") || type === "Check") c.arc(0, 0, 5, 0, Math.PI * 2);
  else c.rect(-4.5, -4.5, 9, 9);
  c.strokeStyle = chosen ? "#a3311b" : type === "Context" ? "#74613f" : "#103c36";
  c.fillStyle = chosen ? "#b7391e" : "#fffae9";
  c.fill();
  c.lineWidth = 2.5;
  c.stroke();
  c.restore();
}
function draw(v) {
  const { canvas, model: m, w, h } = v;
  const c = canvas.getContext("2d");
  c.setTransform(v.dpr, 0, 0, v.dpr, 0, 0);
  c.clearRect(0, 0, w, h);
  base(v, c);
  const bar = unit((w < 500 ? 70 : 105) / v.scale);
  v.ruler.style.width = bar * v.scale + "px";
  v.ruler.textContent = bar >= 1000 ? bar / 1000 + " km" : bar + " m";
  // Several observations can share one reference. Prefer selection, then active controls.
  const seen = new Set();
  const keys = [selected, ...m.controls, ...checks, "GH", ...($("context").checked ? names : [])];
  v.hits = [];
  const factor = Number($("factor").value);
  for (const k of keys) {
    const p = points[k];
    if (seen.has(p.ref)) continue;
    seen.add(p.ref);
    const [x, y] = screen(v, p.ground);
    const [e, n] = residual(m, k);
    const dx = e * v.scale * factor,
      dy = -n * v.scale * factor;
    const vector = $("vectors").checked && (image || v.alpha > 0);
    v.hits.push({ k, x, y, dx: vector ? dx : 0, dy: vector ? dy : 0 });
  }
  c.save();
  c.globalAlpha = image ? 1 : v.alpha;
  if ($("vectors").checked)
    for (const { k, x, y, dx, dy } of [...v.hits].reverse()) arrow(c, x, y, dx, dy, k === selected);
  c.restore();
  for (const { k, x, y } of [...v.hits].reverse()) symbol(c, x, y, role(m, k), k === selected);
  if (!$("labels").checked) return;
  const boxes = v.hits.map(({ x, y }) => [x - 8, y - 8, 16, 16]);
  const mobile = h < 340;
  const bounds = v.canvas.getBoundingClientRect();
  for (const el of [
    v.ruler,
    v.canvas.parentElement.querySelector(".opacity"),
    $("tools"),
    v.canvas.nextElementSibling,
  ]) {
    const r = el.getBoundingClientRect();
    boxes.push([r.left - bounds.left, r.top - bounds.top, r.width, r.height]);
  }
  for (const { k, x, y, dx, dy } of v.hits) {
    if (x < 0 || y < 0 || x > w || y > h) continue;
    const chosen = k === selected;
    const title = points[k].name;
    c.font = chosen
      ? "bold " + (mobile ? 14 : 17) + "px Georgia"
      : "italic " + (mobile ? 12 : 15) + "px Georgia";
    const width = c.measureText(title).width + 14;
    const height = chosen ? 26 : 20;
    const above = dy > 0 ? -height - 10 : 10;
    const candidates = [
      [x - width / 2, y + above],
      [x - width / 2, y - above - height],
      [x + 15, y - height / 2],
      [x - width - 15, y - height / 2],
    ];
    const pos = candidates.find(
      ([u, t]) =>
        u > 2 &&
        u + width < w - 2 &&
        t > 0 &&
        t + height < h - 2 &&
        !boxes.some(([a, b, l, r]) => u < a + l && u + width > a && t < b + r && t + height > b),
    );
    if (!pos && !chosen) continue;
    const [u, t] = pos || candidates[0];
    boxes.push([u, t, width, height]);
    c.textBaseline = "middle";
    if (chosen) {
      c.fillStyle = "#173d36";
      c.fillRect(u, t, width, height);
      c.fillStyle = "#fff8df";
    } else {
      c.lineJoin = "round";
      c.lineWidth = 4;
      c.strokeStyle = "#fff8e5eb";
      c.strokeText(title, u + 7, t + height / 2);
      c.fillStyle = "#183532";
    }
    c.fillText(title, u + 7, t + height / 2);
    v.hits.find((hit) => hit.k === k).label = [u, t, width, height];
  }
}
function hit(v, [x, y]) {
  let best,
    limit = 18;
  for (const h of v.hits) {
    if (h.label) {
      const [u, t, w, r] = h.label;
      if (x >= u && x <= u + w && y >= t && y <= t + r) return h.k;
    }
    const a = x - h.x,
      b = y - h.y;
    const f = Math.min(1, Math.max(0, (a * h.dx + b * h.dy) / (h.dx * h.dx + h.dy * h.dy || 1)));
    const dist = Math.hypot(a - f * h.dx, b - f * h.dy);
    if (dist < limit) {
      limit = dist;
      best = h.k;
    }
  }
  return best;
}
function navigation(v) {
  const c = v.canvas,
    pointers = new Map();
  const location = (e) => {
    const r = c.getBoundingClientRect();
    return [e.clientX - r.left, e.clientY - r.top];
  };
  let start, tap;
  function gesture() {
    const [p, q] = pointers.values();
    return q
      ? { center: [(p[0] + q[0]) / 2, (p[1] + q[1]) / 2], span: distance(minus(p, q)) }
      : { center: p, span: 0 };
  }
  c.onpointerdown = (e) => {
    if (!v.onSync) active = v;
    c.setPointerCapture(e.pointerId);
    start = location(e);
    pointers.set(e.pointerId, start);
    tap = pointers.size === 1;
  };
  c.onpointermove = (e) => {
    const p = location(e);
    if (!pointers.has(e.pointerId)) {
      if (v.onHover) return v.onHover(p);
      if (!v.hits) return;
      c.style.cursor = hit(v, p) ? "pointer" : "grab";
      return;
    }
    if (tap && distance(minus(start, p)) < 5) return;
    tap = false;
    const old = gesture();
    pointers.set(e.pointerId, p);
    const next = gesture();
    zoom(v, old.span && next.span ? next.span / old.span : 1, old.center, next.center);
  };
  c.onpointerup = (e) => {
    if (tap && pointers.has(e.pointerId)) {
      if (v.onTap) v.onTap(location(e));
      else {
        const k = hit(v, location(e));
        if (k) inspect(k);
      }
    }
    pointers.delete(e.pointerId);
    tap = false;
  };
  c.onlostpointercapture = c.onpointercancel = (e) => pointers.delete(e.pointerId);
  c.addEventListener(
    "wheel",
    (e) => {
      e.preventDefault();
      zoom(v, Math.exp(-Math.sign(e.deltaY) * 0.17), location(e));
    },
    { passive: false },
  );
  c.onfocus = () => {
    if (!v.onSync) active = v;
  };
  c.onkeydown = (e) => {
    const dir = { ArrowLeft: [-1, 0], ArrowRight: [1, 0], ArrowUp: [0, 1], ArrowDown: [0, -1] }[
      e.key
    ];
    if (dir) {
      e.preventDefault();
      v.center = v.center.map((n, i) => n + (dir[i] * 55) / v.scale);
      sync(v);
    }
    if (["+", "=", "-"].includes(e.key)) zoom(v, e.key === "-" ? 0.7 : 1.4);
  };
}
function pane(letter, initial) {
  const el = $("pane").content.firstElementChild.cloneNode(true);
  $("maps").append(el);
  const find = (s) => el.querySelector(s);
  const select = find("select"),
    slider = find("input");
  find("strong").textContent = letter;
  select.setAttribute("aria-label", "Alignment " + letter);
  slider.setAttribute("aria-label", "Opacity " + letter);
  for (const [k, m] of Object.entries(models)) select.add(new Option(m.name, k));
  select.value = initial;
  const v = {
    letter,
    canvas: find("canvas"),
    ruler: find(".ruler"),
    alpha: 0.85,
    model: models[initial],
  };
  v.canvas.setAttribute("aria-label", "Map " + letter + ". Arrow keys pan, plus and minus zoom.");
  function title() {
    v.model = models[select.value];
    find(".rms").textContent = v.model.rms.toFixed(1) + " m RMS";
  }
  title();
  select.onchange = () => {
    title();
    updateReview();
    active = v;
  };
  slider.oninput = () => {
    v.alpha = slider.value / 100;
    find("output").textContent = slider.value + "%";
    requestDraw();
  };
  navigation(v);
  return v;
}
const views = [pane("A", "baseline"), pane("B", "area")];
active = views[0];
function size() {
  for (const v of views) {
    v.dpr = Math.min(2, window.devicePixelRatio || 1);
    v.w = v.canvas.clientWidth;
    v.h = v.canvas.clientHeight;
    v.canvas.width = Math.round(v.w * v.dpr);
    v.canvas.height = Math.round(v.h * v.dpr);
  }
  if (!active.center) {
    overview();
    if (window.innerWidth <= 760) {
      $("factor").value = "2";
      $("scaleNote").textContent = "2× arrows";
    }
  }
  else requestDraw();
}
for (const v of views) new ResizeObserver(size).observe(v.canvas);
for (const k of names) $("points").add(new Option(points[k].name + " · " + k, k));
for (const d of survey.drainage) $("points").add(new Option(d.site+" · "+d.id, d.id));
$("points").onchange = (e) => {
  if (points[e.target.value]) return inspect(e.target.value,true);
  $("drainList").value = e.target.value;
  $("drainList").onchange();
  $("locate").click();
};
$("focus").onclick = () => drainagePick() ? $("locate").click() : inspect(selected, true);
$("reset").onclick = () => overview(true);
$("linked").onclick = () => {
  $("linked").setAttribute("aria-pressed", String(!linked()));
  sync(active);
};
$("plus").onclick = () => zoom(active, 1.5);
$("minus").onclick = () => zoom(active, 1 / 1.5);
$("layersButton").onclick = () => $("layersDialog").showModal();
$("layersDialog").onchange = () => {
  $("scaleNote").textContent = !$("vectors").checked
    ? "Arrows off"
    : $("factor").value === "1"
      ? "True scale"
      : $("factor").value + "× arrows";
  requestDraw();
};
$("info").onclick = () => $("guide").showModal();
$("research").href = research + "geodetic.md";
$("details").onclick = () => {
  const d = drainagePick();
  if (d) {
    $("evidence").innerHTML = "<h2>"+d.site+"</h2><p>"+d.description+
      ".</p><p>"+d.id+" · "+pickSource(d)+" ("+d.x+", "+d.y+") · WebP ("+d.xy.join(", ")+
      ")</p><p>Violet rings show where each fit places this drawing detail. Local east and north are predicted metres from the atlas origin. No independent ground fix or residual is available.</p>"+
      '<a target="_blank" rel="noopener" href="'+research+(d.figure === "69" ? "knyazkovo" : d.fig145 || Number(d.id.slice(1)) >= 17 ? 'stonets' : 'drainage')+'.md">Source audit</a>';
    if (d.proxyLonLat) {
      const [lon,lat] = d.proxyLonLat;
      const a = document.createElement("a");
      a.href = "https://www.google.com/maps/@"+lat+","+lon+",18z/data=!3m1!1e3";
      a.target = "_blank";
      a.rel = "noopener noreferrer";
      a.textContent = "Compare "+d.proxyLabel+" on Google Maps · "+lat+"° N, "+lon+"° E";
      $("evidence").append(document.createElement("br"),a);
    }
    $("detailDialog").showModal();
    return;
  }
  const p = points[selected];
  $("evidence").innerHTML =
    "<h2>" +
    p.name +
    "</h2><p>" +
    p.note +
    "</p><p>" +
    selected +
    " · Native WebP (" +
    p.xy.map((n) => +n.toFixed(2)).join(", ") +
    ")<br>" +
    p.ref +
    " · " +
    p.source +
    "<br>" +
    $("coord").textContent +
    "</p>" +
    views
      .map(
        (v) =>
          "<p><b>" +
          v.letter +
          " · " +
          v.model.name +
          "</b><br>" +
          role(v.model, selected) +
          " · " +
          distance(residual(v.model, selected)).toFixed(2) +
          " m residual<br>" +
          v.model.controls.length +
          " controls · " +
          distance(v.model.a).toFixed(3) +
          " m/px<br>Six village checks · " +
          v.model.rms.toFixed(2) +
          " m RMS</p>",
      )
      .join("") +
    "<p>Residuals measure disagreement with provisional references. They include uncertainty in both the symbol and the modern location.</p>" +
    '<a target="_blank" rel="noopener" href="' +
    research +
    (selected === "GH" ? "geodetic" : "pressat-network") +
    '.md">Read the study ↗</a>';
  $("detailDialog").showModal();
};
function message(value) {
  $("notice").textContent = value;
  $("notice").hidden = !value;
}
async function loadPlan(url) {
  const next = new Image();
  next.src = url;
  await next.decode();
  if (next.width !== 1373 || next.height !== 1536) throw Error("Incorrect dimensions");
  image = next;
  window.dispatchEvent(new Event("planready"));
  message("");
  requestDraw();
  $("plan").querySelector("span").textContent = "Plan loaded";
  $("plan").title = "Pressat · private plan loaded locally";
}
$("plan").onclick = () => $("fileInput").click();
$("fileInput").onchange = async (e) => {
  const file = e.target.files[0];
  if (!file) return;
  e.target.value = "";
  try {
    if (!crypto.subtle) throw Error("Use HTTPS or localhost to verify the plan.");
    const hash = await crypto.subtle.digest("SHA-256", await file.arrayBuffer());
    const hex = Array.from(new Uint8Array(hash), (x) => x.toString(16).padStart(2, "0")).join("");
    if (hex !== survey.sha) throw Error("Wrong reproduction. Choose the unmodified IMG_5901.webp.");
    const url = URL.createObjectURL(file);
    try {
      await loadPlan(url);
    } finally {
      URL.revokeObjectURL(url);
    }
  } catch (err) {
    message(err.message);
  }
};
size();
inspect(selected);
if (survey.image)
  loadPlan(survey.image).catch(() => message("Plan unavailable. Select IMG_5901.webp."));
else
  message(
    "Observation view · Load the original IMG_5901.webp locally to compare the French survey.",
  );

// A gazetteer proxy never enters either registration.
let placePin;
function showPlace(r) {
  const panel = $("placeRecord");
  panel.replaceChildren();
  const add = (tag, text) => {
    const node = document.createElement(tag);
    node.textContent = text;
    panel.append(node);
    return node;
  };
  for (const button of $("results").children)
    button.setAttribute("aria-pressed", String(button.dataset.id === r.id));
  add("h3", r.name+" · "+r.nameRu);
  const cites = [r.inventoryPage,r.indexPage].filter(Boolean).join(", ");
  add("small", r.id+" · "+r.settlementType+" · "+(r.inventoryPage && r.indexPage ? "pp. " : "p. ")+cites);
  const label = r.label || (r.label1815 ? r.label1815+" (1815 copy only)" : "No label");
  add("p", [label, r.labelStatus.replaceAll("_"," "), r.mark && r.mark+" m."].filter(Boolean).join(" · "));
  add("p", [r.damageClass,r.symbol].map(s => s.replaceAll("_"," ")).join(" · "));
  add("p", r.notes);
  if (r.id === "PS20") add("p","Index only. Condition and location unverified.");
  if (r.id === "PS22") add("p","Descriptive inventory only. Distorted manuscript sector.");
  if (r.id === "PS03") add("p","Also recorded as Ащепкова and Ащенково.");
  if (r.id === "PS13") add("p","Fig. 69 separates the garden, possible house and dry dam. KO3 is an angular feature near the pond proxy. Its bearing from G10 conflicts with both suggested basin marks. D17 and D18 retain the earlier coarse readings.");
  const picks = {PS01:["D28"], PS13:["D32","D33","D34","D35","D36","D37","D18","D17"], PS15:["D25"], PS17:["D21"],
    PS21:["D22","D23"], PS22:["D26"], PS24:["D24"], PS28:["D20","D19"], PS29:["D27"]};
  for (const id of picks[r.id] || []) {
    const pick = survey.drainage.find(d => d.id === id);
    add("button", "Inspect "+id+" · "+pick.site).onclick = () => {
      $("gazetteer").close();
      $("drainList").value = id;
      $("drainList").onchange();
      $("locate").click();
    };
  }
  if (!r.proxy) {
    add("p","No modern reference available.");
    return;
  }
  add("p", r.reference+" · "+r.proxyName+" · "+r.proxyNote);
  add("button","Show reference on both maps").onclick = () => {
    $("gazetteer").close();
    $("targetList").value = $("drainList").value = $("plateList").value = "";
    updateReview();
    const related = names.find(k => points[k].ref === r.reference);
    if (related) inspect(related,true);
    placePin = r;
    $("placeBanner").hidden = false;
    $("placeBanner").querySelector("span").textContent =
      r.name+" · "+r.reference+" · "+r.proxyNote+" · reference only";
    for (const v of views) {
      v.center = r.proxy.slice();
      if (!related) v.scale = Math.min(v.w,v.h)/1700;
    }
    requestDraw();
  };
}
function clearPlace() {
  placePin = undefined;
  $("placeBanner").hidden = true;
  requestDraw();
}
$("placeBanner").querySelector("button").onclick = clearPlace;
function searchPlaces() {
  const norm = s => s.toLowerCase().replaceAll("ё","е").trim();
  const query = norm($("query").value);
  const aliases = {PS03:"Atchenkovo Ащепкова Ащенково",PS18:"Novo Solnia"};
  const matches = survey.places.filter(r =>
    [r.name,r.nameRu,r.id,r.reference,r.label,r.label1815,r.proxyName,aliases[r.id]]
      .some(s => s && norm(s).includes(query)));
  $("matches").textContent = matches.length+" of 33 · English name / French label";
  $("results").replaceChildren();
  $("placeRecord").replaceChildren();
  for (const r of matches) {
    const button = document.createElement("button");
    button.textContent = r.name;
    button.dataset.id = r.id;
    const small = document.createElement("small");
    small.textContent = r.label || (r.label1815 ? "Lost" : "Unlabelled");
    button.append(small);
    button.onclick = () => showPlace(r);
    $("results").append(button);
  }
  $("results").scrollTop = 0;
  if (matches.length) showPlace(matches[0]);
  else $("matches").textContent = "No matches. Try a shorter name.";
}
$("query").oninput = searchPlaces;
$("findPlace").onclick = () => {
  $("query").value = "";
  searchPlaces();
  $("gazetteer").showModal();
  $("query").focus();
};
