"use strict";
// All feature coordinates are metres east and north. Ornament lives only here.
(() => {
  const atlas = $("landscape"),
    land = survey.land,
    byId = new Map(land.map((f) => [f.id, f]));
  const layers = {
    HY: "Rivers and streams",
    basin: "Ponds and marshes",
    CR: "Crossings",
    RD: "Roads",
    ST: "Settlements",
    BL: "Buildings",
    WD: "Woodland",
    AG: "Agricultural land",
    BN: "Boundary and tree lines",
    HQ: "Headquarters and bivouacs",
    FT: "Fortifications",
    RL: "Relief",
    old: "Historical labels",
    names: "Reconciled labels",
    UZ: "Research uncertainty",
    pins: "Control points",
    grid: "500 m grid",
  };
  const visible = new Set(Object.keys(layers).filter((k) => !["old", "UZ", "grid", "pins"].includes(k)));
  const order = ["WD", "AG", "RL", "basin", "HY", "BN", "ST", "RD", "FT", "BL", "HQ", "CR", "UZ"];
  const colour = {
    river: "#547e89",
    stream: "#628d98",
    ink: "#453929",
    work: "#80492f",
  };
  let selectedFeature,
    queuedDraw = false,
    split = false,
    opacity = 0,
    plate = "",
    measuring = false,
    ends = [];
  const views2 = ["paper", "other"].map((key, i) => {
    const v = {
      canvas: $(key),
      center: [400, -100],
      scale: 0.15,
      hits: [],
      mode: () => $(i ? "reference" : "mode").value,
    };
    v.onSync = () => {
      for (const p of views2) {
        p.center = v.center.slice();
        p.scale = v.scale;
      }
      schedule();
    };
    v.onTap = (p) => tap(v, p);
    v.onHover = (p) => position(world(v, p));
    navigation(v);
    return v;
  });
  const first = views2[0];
  const median = (f) => f.xy[Math.floor(f.xy.length / 2)];
  const random = (seed) => {
    let n = 1;
    for (const a of seed) n = (Math.imul(n, 31) + a.charCodeAt(0)) >>> 0;
    return () => (n = (Math.imul(n, 1664525) + 1013904223) >>> 0) / 4294967296;
  };
  const noise = document.createElement("canvas");
  noise.width = noise.height = 320;
  const nc = noise.getContext("2d"),
    pixels = nc.createImageData(320, 320),
    rand = random("paper");
  for (let i = 0; i < pixels.data.length; i += 4) {
    pixels.data.set(rand() < 0.5 ? [88, 58, 24, rand() * 19] : [255, 253, 219, rand() * 57], i);
  }
  nc.putImageData(pixels, 0, 0);
  const line = (pts, close = false) => {
    const path = new Path2D();
    for (const pt of pts) path.lineTo(...pt);
    if (close) path.closePath();
    return path;
  };
  const localPath = (pts) =>
    line(
      pts.map(([x, y]) => [x, -y]),
      true,
    );
  // Stable groups of canopy symbols. No individual tree records.
  const canopy = {
    sparse: [56, "#ddd9b6"],
    scrub: [39, "#cdd1aa"],
    coppice: [32, "#bbc59e"],
    wood: [26, "#a4b38e"],
    thicket: [20, "#8b9f7d"],
    timber: [32, "#778e6f"],
  };
  function engrave(f) {
    const [x0, y0, x1, y1] = f.bounds,
      rnd = random(f.id);
    const timber = f.kind === "timber",
      step = canopy[f.kind][0];
    const dots = new Path2D(),
      crowns = new Path2D(),
      hatch = new Path2D();
    for (let y = -y1; y < -y0 + step; y += step)
      for (let x = x0; x < x1 + step; x += step) {
        const a = x + (rnd() - 0.5) * step,
          b = y + (rnd() - 0.5) * step,
          r = (timber ? 15 : step <= 26 ? 13 : 10) * (0.55 + rnd() * 0.85);
        if (rnd() < 0.14 + 0.13 * Math.sin(a / 52) * Math.cos(b / 71)) continue;
        // Jitter the sampling boundary, allowing whole crowns to cross
        // density changes instead of clipping a straight edge through them.
        if (!timber && !nc.isPointInPath(f.path, a + (rnd() - 0.5) * 64, b + (rnd() - 0.5) * 64)) continue;
        dots.moveTo(a + r, b);
        dots.arc(a, b, r, 0, Math.PI * 2);
        if (timber) {
          crowns.moveTo(a, b - 1.52 * r);
          for (const [i, j] of [
            [0.53, -0.44],
            [0.29, -0.54],
            [0.72, 0.12],
            [0.42, 0.04],
            [0.84, 0.68],
            [0, 0.53],
            [-0.82, 0.68],
            [-0.4, 0.04],
            [-0.7, 0.12],
            [-0.26, -0.54],
            [-0.5, -0.44],
          ])
            crowns.lineTo(a + r * i, b + r * j);
          crowns.closePath();
          hatch.moveTo(a, b - 1.1 * r);
          hatch.lineTo(a, b + r);
          hatch.lineTo(a + 0.57 * r, b + r);
          continue;
        }
        crowns.moveTo(a - r, b + r * 0.3);
        crowns.bezierCurveTo(
          a - 1.5 * r,
          b - r * 0.3,
          a - r * 0.65,
          b - r * 0.75,
          a - r * 0.45,
          b - r * 0.65,
        );
        crowns.bezierCurveTo(a, b - r * 1.55, a + r * 0.66, b - r, a + r * 0.75, b - r * 0.3);
        crowns.quadraticCurveTo(a + r * 1.5, b + r * 0.65, a + r * 0.22, b + r * 0.65);
        crowns.lineTo(a - r * 0.6, b + r * 0.7);
        crowns.closePath();
        hatch.moveTo(a, b + r * 0.5);
        hatch.lineTo(a, b + r * 1.18);
        hatch.lineTo(a + r * 0.78, b + r * 1.18);
        for (let j = 0; j < 3; j++) {
          hatch.moveTo(a + r * (j * 0.33 - 0.3), b + r * 0.5);
          hatch.lineTo(a + r * (j * 0.33 + 0.03), b - r * (0.12 + rnd() * 0.33));
        }
      }
    f.ornament = { dots, crowns, hatch };
  }

  // Mix five regrowth washes on one world-anchored plate. The blur crosses
  // internal joins and crop seams. Timber and openings are inked over it.
  function regrowthPlate(woods) {
    const cell = 8,
      margin = 12 * cell;
    const left = Math.min(...woods.map((f) => f.bounds[0])) - margin,
      top = Math.max(...woods.map((f) => f.bounds[3])) + margin;
    let sheet = document.createElement("canvas");
    sheet.width = Math.ceil((Math.max(...woods.map((f) => f.bounds[2])) - left + margin) / cell);
    sheet.height = Math.ceil((top - Math.min(...woods.map((f) => f.bounds[1])) + margin) / cell);
    const paint = sheet.getContext("2d");
    paint.scale(1 / cell, 1 / cell);
    paint.translate(-left, top);
    for (const f of woods) fill(paint, f.path, canopy[f.kind][1]);

    // Separable triangular kernel, including transparent edges. Avoid a
    // per-frame canvas filter and keep the same falloff on mobile Safari.
    for (const [dx, dy] of [
      [1, 0],
      [0, 1],
    ]) {
      const pass = sheet.cloneNode();
      const ink = pass.getContext("2d");
      ink.globalCompositeOperation = "lighter";
      for (let i = -8; i <= 8; i++) {
        ink.globalAlpha = (9 - Math.abs(i)) / 81;
        ink.drawImage(sheet, i * dx, i * dy);
      }
      sheet = pass;
    }
    return (ctx, v) =>
      ctx.drawImage(
        sheet,
        ...screen(v, [left, top]),
        sheet.width * cell * v.scale,
        sheet.height * cell * v.scale,
      );
  }
  for (const f of land) {
    f.group = ["pond", "hollow", "marsh"].includes(f.kind) ? "basin" : f.id.slice(0, 2);
    const xs = f.xy.map((p) => p[0]),
      ys = f.xy.map((p) => p[1]);
    f.bounds = [Math.min(...xs), Math.min(...ys), Math.max(...xs), Math.max(...ys)];
    f.focus = f.crown || [(f.bounds[0] + f.bounds[2]) / 2, (f.bounds[1] + f.bounds[3]) / 2];
    f.poly = f.shape === "Polygon";
    if (f.group === "WD") {
      f.path = localPath(f.xy);
      engrave(f);
    }
  }
  const regrowth = regrowthPlate(land.filter((f) => f.group === "WD" && f.kind !== "timber"));
  land.sort(
    (a, b) =>
      order.indexOf(a.group) - order.indexOf(b.group) ||
      Number(a.kind === "timber") - Number(b.kind === "timber"),
  );
  const shade = new Image();
  shade.onload = schedule;
  shade.src = survey.shade;
  function schedule() {
    if (queuedDraw || atlas.hidden) return;
    queuedDraw = true;
    requestAnimationFrame(() => {
      queuedDraw = false;
      for (const v of split ? views2 : [first]) if (v.w && v.h) paint(v);
      position(first.center);
      const want = [$("mode").value, split && $("reference").value].includes("plan") || opacity > 0;
      $("missing").hidden = !want || !!image;
      $("missing").lastElementChild.textContent = $("notice").textContent.includes("Wrong")
        ? " Wrong reproduction"
        : "";
    });
  }
  function sizeViews() {
    for (const v of views2) {
      v.w = v.canvas.clientWidth;
      v.h = v.canvas.clientHeight;
      v.dpr = Math.min(2, devicePixelRatio || 1);
      v.canvas.width = Math.round(v.w * v.dpr);
      v.canvas.height = Math.round(v.h * v.dpr);
    }
    schedule();
  }
  function locate(p, scale) {
    first.center = p;
    first.scale = scale;
    first.onSync();
  }
  const extents = {
    overview: [480, -470, 13200, 12700],
    north: [2380, 3030, 8800, 5550],
    voinka: [-810, 1900, 4090, 3140],
    fords: [2110, 2470, 3300, 2650],
    maslovo: [4160, 2840, 3180, 2570],
    moskva: [3950, 4120, 5400, 3450],
    east: [4120, 690, 5300, 3560],
    estates: [3430, 300, 3150, 2510],
    central: [510, -110, 5350, 5450],
    west: [-2920, -650, 4200, 3350],
    south: [-1230, -2220, 4620, 3020],
    forest: [920, -3640, 5410, 2920],
    marsh: [-110, -3980, 2370, 1580],
    ridge: [2040, -3200, 1510, 960],
    approach: [-2760, -5450, 3710, 2440],
  };
  function reset() {
    const sector = $("sector").value;
    const [x, y, width, height] = extents[sector];
    const compact = first.w < 500 && !split && sector !== "overview";
    locate(
      [compact && sector === "south" ? -1510 : x, y],
      Math.min((first.w - 25) / (compact ? Math.min(width, height * 0.69) : width), (first.h - 35) / height),
    );
  }
  $("sector").onchange = () => {
    close();
    reset();
  };
  function position([x, y]) {
    $("where").textContent = "E " + signed(x) + "   ·   N " + signed(y) + " m";
  }
  function background(c, v) {
    if (!v.texture || v.texture.width !== v.canvas.width || v.texture.height !== v.canvas.height) {
      v.texture = document.createElement("canvas");
      v.texture.width = v.canvas.width;
      v.texture.height = v.canvas.height;
      const paper = v.texture.getContext("2d");
      paper.scale(v.dpr, v.dpr);
      paperTexture(paper, v);
    }
    c.drawImage(v.texture, 0, 0, v.w, v.h);
  }
  function paperTexture(c, v) {
    const gr = c.createRadialGradient(
      v.w * 0.46,
      v.h * 0.42,
      0,
      v.w * 0.5,
      v.h * 0.5,
      Math.hypot(v.w, v.h) * 0.61,
    );
    gr.addColorStop(0, "#f9f3e3");
    gr.addColorStop(0.72, "#f0e7cf");
    gr.addColorStop(1, "#dfceaa");
    c.fillStyle = gr;
    c.fillRect(0, 0, v.w, v.h);
    c.fillStyle = c.createPattern(noise, "repeat");
    c.fillRect(0, 0, v.w, v.h);
  }
  function manuscript(c, v, alpha) {
    if (!image || !alpha) return;
    c.save();
    const [x, y] = screen(v, models.area.b),
      [a, b] = models.area.a.map((n) => n * v.scale);
    c.transform(a, -b, b, a, x, y);
    c.globalAlpha = alpha;
    c.drawImage(image, 0, 0);
    const region = plates[plate];
    if (region?.image.naturalWidth) {
      const [[r, s, u], [t, w, z]] = region.similarity.matrix;
      c.transform(r, t, s, w, u, z);
      c.beginPath();
      c.rect(region.left, 0, region.width - region.left, region.height);
      c.clip();
      c.drawImage(region.image, 0, 0);
    }
    c.restore();
  }
  function stroke(c, p, col, w, dashes = []) {
    c.strokeStyle = col;
    c.lineWidth = w;
    c.setLineDash(dashes);
    c.stroke(p);
    c.setLineDash([]);
  }
  function fill(c, p, col) {
    c.fillStyle = col;
    c.fill(p);
  }
  function dot(x, y, r) {
    const p = new Path2D();
    p.arc(x, y, r, 0, 2 * Math.PI);
    return p;
  }
  function trees(ctx, v, f) {
    // Cache ornament only. Bound the longest side and reuse across pan and pinch.
    const [left, bottom, right, top] = f.bounds,
      width = right - left + 30,
      height = top - bottom + 30;
    const level = v.scale < 0.1 ? 0.09 : v.scale < 0.24 ? 0.16 : v.scale < 0.52 ? 0.35 : 0.75;
    const density = Math.min(1200 / Math.max(width, height), level * 2);
    const [x, y] = screen(v, [left - 15, top + 15]);
    if (f.cache?.level !== level) {
      const plate = document.createElement("canvas");
      plate.width = Math.ceil(width * density);
      plate.height = Math.ceil(height * density);
      const c = plate.getContext("2d");
      c.scale(density, density);
      c.translate(15 - left, top + 15);
      printTrees(c, f, level);
      f.cache = { level, plate };
    }
    const plate = f.cache.plate;
    ctx.drawImage(plate, x, y, (plate.width * v.scale) / density, (plate.height * v.scale) / density);
  }
  function printTrees(c, f, s) {
    c.save();
    const timber = f.kind === "timber";
    if (timber) c.clip(f.path);
    const { dots, crowns, hatch } = f.ornament;
    fill(c, dots, "#4b644930");
    if (s > 0.087) {
      fill(c, crowns, timber ? "#394f3b" : "#e0e5b16b");
      stroke(c, crowns, timber ? "#304337" : "#435c3db3", Math.max(0.46 / s, 0.85));
    }
    if (s > 0.12) stroke(c, hatch, timber ? "#ead7a29e" : "#485739a8", Math.max(0.55 / s, 0.73));
    c.restore();
  }
  // Relative ink weights. No degrees or elevations are assigned to these traces.
  const relief = {
    swale: [15, 27, 0.32, 0.58],
    rise: [12, 48, 0.48, 0.68],
    slope: [7, 55, 0.61, 0.81],
    kame: [5, 86, 0.77, 1.02],
    scarp: [5, 60, 0.84, 1.24],
    shoulder: [7, 105, 0.63, 0.9],
  };
  // The two pairs of bank traces are independent of the water axes.
  // Use the nearest channel segment to orient each cut into the ravine.
  const bankAxes = { RL26: "HY18", RL27: "HY18", RL28: "HY19", RL29: "HY19" };
  function towardFloor(x, y, axis) {
    let best = Infinity,
      direction;
    for (let i = 1; i < axis.length; i++) {
      const [a, b] = axis[i - 1],
        [u, v] = minus(axis[i], axis[i - 1]);
      const t = Math.max(0, Math.min(1, ((x - a) * u + (y - b) * v) / (u * u + v * v || 1)));
      const dx = a + t * u - x,
        dy = b + t * v - y,
        d = Math.hypot(dx, dy);
      if (d < best) {
        best = d;
        direction = [dx / (d || 1), dy / (d || 1), d];
      }
    }
    return direction;
  }
  function hachures(c, pts, f, s, v) {
    const bank = bankAxes[f.id];
    const axis = bank && byId.get(bank).xy.map((p) => screen(v, p));
    const cuts = new Path2D();
    // Blend normals across the sampled bends on the shoulders. In sheet
    // order both runs go south, so the downhill sides are opposite.
    const normals =
      f.kind === "shoulder" &&
      pts.map((p, i) => {
        const [a, b] = minus(pts[i + 1] || p, pts[i - 1] || p);
        const norm = Math.hypot(a, b) * (f.id === "RL54" ? 1 : -1);
        return [-b / norm, a / norm];
      });
    const [space, reach, alpha, weight] = relief[f.kind];
    const radial = ["kame", "swale", "rise"].includes(f.kind);
    const centre = f.crown
      ? screen(v, f.crown)
      : pts.reduce((a, [x, y]) => [a[0] + x / pts.length, a[1] + y / pts.length], [0, 0]);
    if (radial) {
      if (f.crown && s > 0.28) {
        stroke(c, dot(...centre, 2), "#755a38", 1.1);
      }
      pts = pts.concat([pts[0]]);
    }
    const rnd = random(f.id),
      path = new Path2D();
    for (let i = 1; i < pts.length; i++) {
      const [x, y] = pts[i - 1],
        [a, b] = minus(pts[i], pts[i - 1]),
        len = Math.hypot(a, b);
      if (!len) continue;
      const u = a / len,
        t = b / len,
        count = Math.ceil(len / Math.max(space * 0.35, space * s));
      for (let j = 0; j < count; j++) {
        const n = (j + 0.15 * rnd()) / count,
          l = (0.55 + rnd() * 0.68) * Math.max(3, s * reach);
        if (axis || f.kind === "shoulder") {
          const px = x + n * a,
            py = y + n * b;
          const [nx, ny, d] = axis
            ? towardFloor(px, py, axis)
            : normals[i].map((v, k) => v * n + normals[i - 1][k] * (1 - n));
          // A clear central floor, with fine points facing downslope.
          const tip = axis ? Math.min(l * 0.74, d - 18 * s) : l * 0.72;
          const root = axis ? Math.max(0, l * 0.55 - tip * 0.25) : l * 0.28;
          if (tip + root <= 0) continue;
          // Let the interpreted slopes die away at the ends of the plate marks.
          const fade = axis ? 1 : Math.min(1, (i - 1 + n) * 0.7, (pts.length - i - n) * 0.7);
          const width = Math.max(0.62, s * 1.35) * weight * fade;
          const rx = px - nx * root,
            ry = py - ny * root;
          cuts.moveTo(rx - ny * width, ry + nx * width);
          cuts.lineTo(px + nx * tip, py + ny * tip);
          cuts.lineTo(rx + ny * width, ry - nx * width);
          cuts.closePath();
          continue;
        }
        if (radial) {
          const cx = x + a * n,
            cy = y + b * n;
          const [rx, ry] = minus([cx, cy], centre),
            radius = Math.hypot(rx, ry) || 1;
          const delta = Math.min(f.crown ? 1.35 : 0.95, l / radius);
          path.moveTo(cx - rx * delta * 0.62, cy - ry * delta * 0.62);
          path.lineTo(cx + rx * delta * 0.38, cy + ry * delta * 0.38);
          continue;
        }
        path.moveTo(x + a * n + t * l * 0.38, y + b * n - u * l * 0.38);
        path.lineTo(x + a * n - t * l * 0.62 + u * l * 0.11, y + b * n + u * l * 0.62 + t * l * 0.11);
      }
    }
    fill(c, cuts, `rgba(84,60,39,${alpha})`);
    stroke(c, path, `rgba(98,75,49,${alpha})`, Math.max(weight, s * weight * 1.43));
  }
  // Round the ink join only. Keep junctions, endpoints and raw vertex data.
  const joints = new Set();
  const seen = new Set();
  for (const f of land)
    for (const p of f.xy) {
      const key = p.join();
      if (seen.has(key)) joints.add(key);
      seen.add(key);
    }
  function inkPath(pts, poly, s, source) {
    const path = new Path2D(),
      n = pts.length;
    const mix = (p, q) => {
      const t = Math.min(0.28, (s * 13) / Math.max(0.001, distance(minus(q, p))));
      return [p[0] + (q[0] - p[0]) * t, p[1] + (q[1] - p[1]) * t];
    };
    for (let i = 0; i < n; i++) {
      const p = pts[i];
      if ((!poly && (i === 0 || i === n - 1)) || joints.has(source[i].join())) path.lineTo(...p);
      else {
        path.lineTo(...mix(p, pts[(i + n - 1) % n]));
        path.quadraticCurveTo(...p, ...mix(p, pts[(i + 1) % n]));
      }
    }
    if (poly) path.closePath();
    return path;
  }
  function feature(c, v, f, pts) {
    const s = v.scale,
      k = f.kind,
      g = f.group,
      [x, y] = pts[0];
    const p = g === "HY" || (g === "AG" && k !== "field") ? inkPath(pts, f.poly, s, f.xy) : line(pts, f.poly);
    const pen = (col, w, dashes) => stroke(c, p, col, w, dashes);
    const wash = (col) => fill(c, p, col);
    let hit = p,
      w = 12;
    if (g === "WD") {
      if (k === "timber") wash(canopy[k][1]);
      trees(c, v, f);
      if (k === "timber") pen("#394d36", 1.05);
    } else if (g === "AG") {
      wash(
        {
          garden: "#abba86",
          field: "#efe2c4",
          arable: "#f5ebd2",
          meadow: "#b7cfc0",
        }[k],
      );
      pen(k === "meadow" ? "#617e6f80" : "#86785170", 0.7);
      c.save();
      c.clip(p);
      const [l, b, r, t] = f.bounds,
        span = r - l + t - b;
      const path = new Path2D(),
        step = Math.max(4 / s, k === "garden" ? 21 : 12);
      for (let i = 0; i < span; i += step) {
        if (k === "garden") {
          if (i > r - l) break;
          for (let j = 0; j < t - b; j += step)
            path.addPath(dot(...screen(v, [l + i, b + j]), Math.max(0.8, 5 * s)));
        } else {
          path.moveTo(...screen(v, [l + i, t]));
          path.lineTo(...screen(v, [l + i - t + b, b]));
        }
      }
      if (k === "garden") fill(c, path, "#536136");
      else if (k !== "arable") stroke(c, path, k === "meadow" ? "#557a7539" : "#846f4937", 0.65);
      c.restore();
    } else if (g === "RL") {
      hachures(c, pts, f, s, v);
    } else if (g === "HY") {
      const river = k === "river",
        dry = k === "ravine" || k === "gully";
      const width = river ? Math.max(3.8, 20 * s) : Math.max(1.9, s * 8);
      if (visible.has("AG") && k !== "gully")
        pen("#9ac9b584", Math.max(4, s * (river ? 63 : f.id === "HY06" ? 25 : 36)));
      if (dry) {
        if (["HY18", "HY19"].includes(f.id)) pen("#698f92", Math.max(1.6, s * 5));
        pen("#856e4c", 1, [3, 3]);
      } else {
        pen("#8ba69c35", width + Math.max(4, 23 * s));
        pen(colour.river, width + 1.2);
        pen(river ? "#97bac0" : "#9ebfc0", width);
        if (width > 6) pen("#dce6d7", 0.6, [19, 3, 6, 2]);
        w += width;
      }
    } else if (g === "basin") {
      if (k === "marsh") {
        wash("#85b7ae");
        c.save();
        c.clip(p);
        const [l, b, r, t] = f.bounds,
          rnd = random(f.id);
        const ripples = new Path2D(),
          reeds = new Path2D();
        // A fixed distribution of reed fans, with fewer marks at small scales.
        const unit = Math.max(0.16, s);
        for (let i = 0; i < (s < 0.1 ? 20 : s < 0.23 ? 45 : 100); i++) {
          const [a, d] = screen(v, [l + (r - l) * rnd(), b + (t - b) * rnd()]);
          const size = (9 + 8 * rnd()) * unit;
          ripples.moveTo(a - size * 1.45, d);
          ripples.lineTo(a + size * 1.45, d);
          ripples.moveTo(a - size * 0.68, d + size * 0.33);
          ripples.lineTo(a + size * 0.4, d + size * 0.33);
          for (const dx of [-0.65, 0, 0.65]) {
            reeds.moveTo(a, d);
            reeds.quadraticCurveTo(
              a + size * dx * 0.25,
              d - size * 0.55,
              a + size * dx,
              d - size * (1.22 - Math.abs(dx)),
            );
          }
        }
        stroke(c, ripples, "#d9e8cd", Math.max(0.8, s * 2));
        stroke(c, reeds, "#355e50", Math.max(0.9, s * 2.4));
        c.restore();
      } else wash(k === "hollow" ? "#b2aa89" : "#99b4ab");
      pen("#5e7978", 1.2, [3, 2]);
    } else if (g === "BN") {
      const crest = k === "crest",
        bank = k === "bank";
      if (bank) pen("#977955b5", Math.max(2, s * 8));
      if (!crest) pen("#526044", 1, [2, 3]);
      const rnd = random(f.id);
      for (let i = 1; i < pts.length; i++) {
        const [dx, dy] = minus(pts[i], pts[i - 1]);
        const n = Math.ceil(Math.hypot(dx, dy) / Math.max(3, s * (crest ? 14 : 19)));
        for (let j = 0; j < n; j++) {
          const r = Math.max(1.2, (crest ? 8 : 5) * s) * (0.6 + rnd() * 0.8);
          const sym = dot(pts[i - 1][0] + (dx * j) / n, pts[i - 1][1] + (dy * j) / n, r);
          fill(c, sym, crest ? "#425438" : "#819166");
          stroke(c, sym, "#485538", 0.7);
        }
      }
    } else if (g === "HQ") {
      const r = 6;
      hit = new Path2D();
      for (let i = 0; i < 10; i++) {
        const a = (Math.PI * i) / 5,
          l = i % 2 ? 2.6 : r;
        hit.lineTo(x + l * Math.sin(a), y - l * Math.cos(a));
      }
      hit.closePath();
      stroke(c, hit, "#fff3d7", 2.8);
      fill(c, hit, "#8b4026");
    } else if (g === "ST") {
      wash("#c8a07240");
      pen("#8e634878", 0.9, [2, 3]);
    } else if (g === "RD") {
      if (k === "post" || k === "road" || k === "old") {
        const r =
          k === "post" ? Math.max(4.4, s * 17) : k === "old" ? Math.max(3.3, s * 13) : Math.max(1.7, s * 8);
        pen(k === "post" ? "#885434" : "#806546", r + 1.55);
        pen(k === "post" ? "#e9b878" : k === "old" ? "#edd19a" : "#faf0d7", r);
        if (k === "post" && r > 6) pen("#a57647", 0.7, [6, 5]);
        w += r;
      } else pen("#7b5038", 1.4, k === "temporary" ? [5, 4] : [1, 3]);
    } else if (g === "BL") {
      if (f.poly) {
        wash(k === "church" ? "#983b32" : "#71503e");
        pen("#503927", 1.1);
      } else {
        const a = Math.max(2.9, 13 * s);
        hit = new Path2D();
        hit.rect(x - a * 0.56, y - a * 0.37, a * 1.12, a * 0.74);
        if (k !== "outline") fill(c, hit, k === "burned" ? "#b75a40" : "#574434");
        if (k === "burned" && a > 6) {
          c.save();
          c.clip(hit);
          for (let i = -a; i < a; i += 3)
            stroke(
              c,
              line([
                [x + i, y + a * 0.4],
                [x + i + a * 0.5, y - a * 0.4],
              ]),
              "#f5c593",
              0.85,
            );
          c.restore();
        }
        stroke(c, hit, "#6a4130", k === "outline" ? 1.25 : 0.87);
      }
      if (k === "church") {
        const cross = line([
          [x, y + 3],
          [x, y - 10],
        ]);
        cross.moveTo(x - 4, y - 6);
        cross.lineTo(x + 4, y - 6);
        stroke(c, cross, "#f9f3dc", 3.8);
        stroke(c, cross, colour.ink, 1.7);
      }
    } else if (k === "abatis") {
      // Broken boughs are a plan convention. The line itself is selectable.
      const boughs = new Path2D(),
        rnd = random(f.id);
      for (let i = 1; i < pts.length; i++) {
        const [x, y] = pts[i - 1],
          [dx, dy] = minus(pts[i], pts[i - 1]);
        const length = Math.hypot(dx, dy);
        if (!length) continue;
        const count = Math.ceil(length / Math.max(4, 12 * s));
        for (let j = 0; j < count; j++) {
          const t = (j + 0.5) / count,
            xx = x + t * dx,
            yy = y + t * dy;
          const scale = (Math.max(2.4, s * 11) * (0.8 + 0.4 * rnd())) / length;
          const a = dx * scale,
            b = dy * scale;
          boughs.moveTo(xx + b, yy - a);
          boughs.lineTo(xx - a * 0.45, yy - b * 0.45);
          boughs.lineTo(xx - b, yy + a);
        }
      }
      pen("#f1e2bc", Math.max(3, 9 * s));
      pen("#5d482e", Math.max(1.3, 4 * s));
      stroke(c, boughs, "#443c29", Math.max(1, s * 2));
    } else if (g === "FT") {
      pen("#faf2d8", Math.max(5.4, 11 * s));
      pen("#633820", Math.max(3.6, 9 * s));
      pen("#b17148", Math.max(1.7, 5 * s));
      pen("#f2d6a1", 1, [1.5, 3]);
    } else if (g === "CR") {
      const a = Math.max(3, s * 9);
      hit = dot(x, y, a + 2);
      if (k === "dam") {
        const angle = {
          CR05: 0.8,
          CR28: 0,
          CR29: 0,
          CR30: 0,
          CR31: 1.8,
          CR32: 2.1,
          CR33: -1.4,
          CR34: 2.1,
          CR48: -0.62,
          CR49: -0.27,
          CR50: 0.1,
        }[f.id];
        const dx = Math.cos(angle) * a * 2.1,
          dy = Math.sin(angle) * a * 2.1;
        const wall = line([
          [x - dx, y - dy],
          [x + dx, y + dy],
        ]);
        stroke(c, wall, "#604831", 3.6);
        stroke(c, wall, "#d8be93", 1.3, [2, 1]);
      } else if (k === "ford") {
        const r = Math.max(5, s * 19);
        hit = dot(x, y, r + 2);
        stroke(c, hit, "#f7ebca", 2);
        stroke(c, hit, "#325461", 1.3, [2, 2]);
        for (const i of [-1, 0, 1])
          fill(c, dot(x + i * r * 0.65, y - i * r * 0.26, Math.max(1, r * 0.18)), "#f8f3de");
      } else if (k === "crossing") {
        fill(c, hit, "#f5e8c8");
        stroke(c, hit, "#8f6842", 1, [2, 2]);
      } else {
        c.save();
        c.translate(x, y);
        c.rotate(
          {
            CR01: -0.12,
            CR02: 0.15,
            CR03: 0.77,
            CR04: -0.78,
            CR05: 0.8,
            CR06: 1.8,
            CR13: 0.7,
            CR14: -0.35,
            CR15: -0.48,
          }[f.id] ?? 0,
        );
        if (k === "pair") {
          c.scale(1, 0.68);
          c.translate(0, -1.55 * a);
        }
        for (let span = 0; span < (k === "pair" ? 2 : 1); span++) {
          if (span) c.translate(0, 3.1 * a);
          c.fillStyle = "#fbebc4";
          c.fillRect(-a * 1.45, -a, a * 2.9, a * 2);
          for (const sign of [-1, 1])
            stroke(
              c,
              line([
                [-a * 1.65, sign * a * 1.32],
                [-a, sign * a],
                [a, sign * a],
                [a * 1.65, sign * a * 1.32],
              ]),
              "#544532",
              1.55,
            );
        }
        c.restore();
      }
    } else if (g === "UZ") {
      wash("#c3713230");
      pen("#af5b30", 1.5, [6, 5]);
    }
    if (selectedFeature === f) {
      stroke(c, hit, "#ac431d", 3, [5, 3]);
      if (f.shape === "Point") stroke(c, dot(x, y, 12), "#ac431d", 2);
    }
    v.hits.push({ f, p: hit, w });
  }
  // Label anchor indices and typographic offsets, never additional geography.
  const captions = [
    ["FT01", "Shevardino Redoubt", 0, 1, 0],
    ["ST04", null, 0, -1, 0],
    ["WA06", "Mzhut marsh", 0, 1, 0],
    ["ST01", null, 0, -1, 0],
    ["ST02", null, 0, -1, 0],
    ["ST03", null, 0, -1, 0],
    ["ST05", null, -1, 1, 0],
    ["ST06", null, 0, -1, 0],
    ["ST07", null, 0, -1, 0],
    ["ST08", null, -1, 1, 0],
    ["ST09", null, 0, -1, 0],
    ["ST10", null, 0, 1, 0],
    ["ST11", null, 0, -1, 0, 0.13],
    ["ST12", null, 1, 1, 0, 0.12],
    ["ST13", null, 0, -1, 0],
    ["ST15", null, -1, -1, 0],
    ["ST17", null, 0, -1, 0],
    ["ST16", null, -1, -1, 0, 0.077],
    ["ST14", null, -1, 0, 0, 0.072],
    ["ST23", null, -1, 1, 0],
    ["ST22", null, 0, 1, 0, 0.074],
    ["ST24", null, -1, 0, 0, 0.064],
    ["ST18", null, 0, -1, 0, 0.07],
    ["ST19", null, 0, -1, 0, 0.07],
    ["ST20", null, -1, 0, 0, 0.064],
    ["ST21", null, 0, -1, 0, 0.064],
    ["ST25", "Kriushino", 0, -1, 0, 0.068],
    ["FT16", "Maslovo works", 0, -1, 0, 0.079],
    ["HY31", "Moskva", 0, -1, 0.11, 0.053, 27],
    ["HY31", "Moskva", 0, -1, 0.55, 0.125, 52],
    ["HY32", "Kolocha", 1, 0, 1.28, 0.085, 39],
    ["HY33", "Voinka", 1, 0, 1.48, 0.09, 16],
    ["HY39", "Stonets", 0, 1, -0.04, 0.15, 25],
    ["CR41", "Novoye ford ?", 0, 1, 0, 0.18],
    ["CR47", "Maloye ford ?", 1, -1, 0, 0.18],
    ["FT15", "Abatis · 15", 0, -1, 0, 0.17],
    ["FT17", "Abatis · 17", 1, 1, 0, 0.23, 7],
    ["WD55", "M A S L O V O   W O O D", 0, 1, 0.15, 0.155],
    ["RD27", "New Smolensk Road", 0, -1, 0.44, 0.105, 16],
    ["RD28", "Kriushino road", 0, -1, -0.19, 0.18, 10],
    ["CR48", "Mill dam ?", 1, 1, 0, 0.22],
    ["CR50", "Dry dam ?", -1, -1, 0, 0.36],
    ["FTD", "Voinka works", 1, 1, 0, 0.17],
    ["FT06", "Raevsky Battery", 1, 1, 0],
    ["FT05", "Bagration flèches", -1, 1, 0],
    ["HY01", "Kolocha", -1, -1, -0.5, 0, 28],
    ["HY03", "Stonets", 0, 1, -0.24, 0, 60],
    ["HY02", "Voinka", -1, 0, -0.04, 0, 16],
    ["HY05", "Kamenka", 0, -1, -1.48, 0, 29],
    ["HY04", "Semyonovsky", 0, 1, 0.78, 0, 55],
    ["HY06", "Ognik Ravine", 1, -1, 0.58, 0.1, 14],
    ["RD01", "New Smolensk Road", 0, -1, -0.39, 0, 2],
    ["FT13", "Gorki Heights", 1, 1, -0.32, 0.1],
    ["FT07", null, 1, -1, 0, 0.33],
    ["FT10", null, -1, 1, 0, 0.38],
    ["FT05", "Northern lunette", 1, -1, 0, 0.38],
    ["FT04", null, 1, 0, 0, 0.32],
    ["FT03", null, 1, 0, 0, 0.32],
    ["FT08", null, -1, 1, 0, 0.32],
    ["FT09", null, 1, -1, 0, 0.32],
    ["BL01", "Smolensk Church", 1, 0, 0, 0.34],
    ["AG01", "Formal garden", -1, 0, 0, 0.9],
    ["CR03", "Post bridge", 1, 1, 0, 0.68],
    ["RD14", "Old Smolensk Road", 0, -1, -0.55, 0, 17],
    ["RD14", "Old Smolensk Road", 0, -1, -0.14, 0.1, 45],
    ["RD14", "Old Smolensk Road", 0, -1, -0.45, 0.2, 9],
    ["HY17", "Kolocha", 0, -1, -0.44, 0.1, 26],
    ["HY20", "Setka", 0, -1, 0.41, 0.11, 13],
    ["HY22", "Yelenka", -1, -1, 0.77, 0.19, 6],
    ["RL32", "Utitsa Kurgan", 0, 1, 0],
    ["RL30", "West summit", -1, 1, 0, 0.52],
    ["RL31", "East summit", 1, 1, 0, 0.52],
    ["RL22", "Doronino Kurgan", 0, 1, 0, 0.16],
    ["FT02", "B · Sorbier", 1, 0, 0, 0.16],
    ["FT02a", "B · Fouché", 0, -1, 0, 0.16],
    ["WD26", "U T I T S A   W O O D", 0, -1, -0.21, 0.082],
    ["WD36", "Utitsa Wood", 0, 1, 0, 0.16],
    ["CR13", "Ponts", 1, -1, 0, 0.18],
    ["CR14", "Ponts", -1, -1, 0, 0.18],
    ["HQC", "C", 1, 0, 0, 0.2],
    ["HQK", "K", -1, 0, 0, 0.2],
    ["HQJ", "J", 1, 0, 0, 0.12],
    ["BLY08", "Tuilerie", 1, -1, 0, 0.27],
    ["BLY07", "Church of the Sign", 0, 1, 0, 0.34],
    ["CR15", "Utitsa bridge", 1, -1, 0, 0.44],
    ["HY07", "Mill channel ?", 1, 1, 0, 0.77],
  ];
  function fits(v, box) {
    return (
      box[0] > 5 &&
      box[1] > 6 &&
      box[2] < v.w - 6 &&
      box[3] < v.h - 5 &&
      !v.boxes.some(([a, b, d, e]) => box[0] < d && box[2] > a && box[1] < e && box[3] > b)
    );
  }
  // Anchor each leader to an actual rim vertex. A fixed offset from the
  // bounding centre placed the redoubt text over the eastern timber at fit.
  function callout(c, v, f, text) {
    const fort = f.id === "FT01",
      compact = v.scale < 0.14;
    const size = v.scale < 0.055 ? 11.5 : v.w < 490 ? 13 : 15.5;
    const ink = fort ? "#70381e" : "#285c64";
    const rows = fort
      ? v.scale < 0.35
        ? ["Shevardino", "Redoubt · A"]
        : [text + " · A"]
      : [compact ? text : "Mzhut headwater marsh"];
    c.save();
    c.font = (fort ? "bold " : "italic ") + size + "px Georgia, serif";
    c.textAlign = "center";
    c.textBaseline = "middle";
    const w = Math.max(...rows.map((t) => c.measureText(t).width)) / 2 + 3;
    const h = rows.length * size * 0.54 + 2;
    const [cx, cy] = screen(v, f.focus);
    if (cx < 0 || cx > v.w || cy < 0 || cy > v.h) {
      c.restore();
      return;
    }
    const pts = f.xy.map((p) => screen(v, p));
    const below = [0, 1],
      above = [0, -1],
      left = [-1, 0],
      right = [1, 0];
    for (const [dx, dy] of fort || compact ? [below, above, left, right] : [left, above, below, right]) {
      const score = ([x, y]) => dx * x + dy * y;
      const [a, b] = pts.reduce((best, p) => (score(p) > score(best) ? p : best));
      if (a < 2 || a > v.w - 2 || b < 2 || b > v.h - 2) continue;
      const gap = compact ? 12 : Math.min(42, 12 + v.scale * 52);
      const shift = fort && dy && !compact ? w * 0.56 : 0;
      const x = a + dx * (gap + w) + shift,
        y = b + dy * (gap + h);
      const box = [x - w, y - h, x + w, y + h];
      if (!fits(v, box)) continue;
      v.boxes.push(box);
      v.labels.push({ box, f });
      const leader = line([
        [a, b],
        [a + dx * gap + shift * 0.5, b + dy * gap],
      ]);
      stroke(c, leader, "#fbf3dd", 3);
      stroke(c, leader, ink, 1);
      fill(c, dot(a, b, 1.8), ink);
      c.lineWidth = 4;
      c.strokeStyle = "#faf1dd";
      c.fillStyle = ink;
      rows.forEach((row, i) => {
        const baseline = y + (i - (rows.length - 1) / 2) * size * 1.08;
        c.strokeText(row, x, baseline);
        c.fillText(row, x, baseline);
      });
      break;
    }
    c.restore();
  }
  function label(c, v, f, p, text, dx, dy, angle = 0) {
    if (f.id === "FT01" || f.id === "WA06") return callout(c, v, f, text);
    if (f.id === "ST05" && v.w < 490) dx = 0;
    if (f.id === "FT05" && v.scale < 0.06) dx = 1;
    const town = f.group === "ST",
      wet = f.group === "HY" || f.kind === "ford",
      fort = f.group === "FT";
    const sz = (town ? 20 : fort ? 15 : 14) * (v.w < 490 ? 0.86 : 1) * Math.min(1.16, 1 + v.scale * 0.1);
    c.save();
    c.font = (town ? "bold " : fort ? "" : "italic ") + sz + "px Georgia, serif";
    const width = c.measureText(text).width,
      dist =
        f.id === "RL22"
          ? 120 * v.scale + 15
          : f.id === "RL32"
            ? Math.min(170, 165 * v.scale) + 15
            : town
              ? Math.min(125, 160 * v.scale) + 17
              : 16;
    let [x, y] = p;
    if (f.id === "ST24") x = screen(v, [f.bounds[0], f.focus[1]])[0];
    if (f.id === "FT02a" || f.id === "FT16") y = screen(v, [f.focus[0], f.bounds[3]])[1];
    if (f.id === "FT02") {
      const [left, , right] = f.bounds;
      dx = screen(v, [right, 0])[0] + width + 20 >= v.w ? -1 : 1;
      x = screen(v, [dx < 0 ? left : right, 0])[0];
    }
    x += dx * (width / 2 + 10) * Math.cos(angle) - dy * dist * Math.sin(angle);
    y += dy * dist * Math.cos(angle) + dx * (width / 2 + 10) * Math.sin(angle);
    const l = Math.abs(Math.cos(angle)) * width + Math.abs(Math.sin(angle)) * sz;
    const h = Math.abs(Math.sin(angle)) * width + Math.abs(Math.cos(angle)) * sz;
    const box = [x - l / 2 - 3, y - h / 2 - 2, x + l / 2 + 3, y + h / 2 + 2];
    if (fits(v, box)) {
      v.boxes.push(box);
      v.labels.push({ box, f });
      c.translate(x, y);
      c.rotate(angle);
      c.textAlign = "center";
      c.textBaseline = "middle";
      c.lineWidth = 4;
      c.strokeStyle = "#f6efdbef";
      c.strokeText(text, 0, 0);
      c.fillStyle = wet ? "#335e69" : fort ? "#733e2b" : "#392f22";
      c.fillText(text, 0, 0);
    }
    c.restore();
  }
  function pins(c, v, modern) {
    if (modern) {
      for (const ring of survey.outlines) {
        const p = line(
          ring.map((pt) => screen(v, pt)),
          true,
        );
        fill(c, p, "#738c694d");
        stroke(c, p, "#4a674c", 1.5);
      }
      for (const r of survey.places.filter((p) => p.proxy)) {
        const q = screen(v, r.proxy),
          f = { name: r.name, group: "proxy", focus: r.proxy, place: r };
        const p = dot(...q, 4);
        fill(c, p, "#4b716f");
        stroke(c, p, "#fff", 1);
        v.hits.push({ p, f, w: 12 });
        label(c, v, f, q, r.name, 0, -1);
      }
    }
    if (visible.has("pins")) {
      for (const id of models.area.controls) {
        const r = points[id],
          f = { group: "proxy", name: id, focus: r.ground, point: r };
        const q = screen(v, r.ground),
          p = dot(...q, 6);
        stroke(c, p, "#755398", 2);
        v.hits.push({ p, f, w: 10 });
        label(c, v, f, q, id, 1, 0);
      }
    }
  }
  function furniture(c, v) {
    c.save();
    c.fillStyle = colour.ink;
    c.textAlign = "center";
    const d = unit(Math.min(155, v.w * 0.36) / v.scale),
      w = d * v.scale;
    c.translate(25, v.h - 27);
    c.font = "13px Georgia";
    c.textAlign = "left";
    c.fillStyle = "#f9f0d9ce";
    c.fillRect(-6, -21, Math.max(w + 13, 62), 32);
    c.fillStyle = colour.ink;
    c.fillText(d >= 1000 ? d / 1000 + " km" : d + " m", 0, -6);
    for (let i = 0; i < 4; i += 2) c.fillRect((w * i) / 4, 0, w / 4, 5);
    const bar = new Path2D();
    bar.rect(0, 0, w, 5);
    stroke(c, bar, colour.ink, 1);
    c.restore();
    c.save();
    c.translate(v.w - 46, 62);
    c.fillStyle = colour.ink;
    c.textAlign = "center";
    c.font = "bold 14px Georgia";
    c.fillText("N", 0, -30);
    stroke(c, dot(0, 0, 15), colour.ink, 0.8);
    for (let j = 0; j < 8; j++) {
      const h = j === 0 ? 27 : j % 2 ? 12 : 20;
      const p = line(
        [
          [-3, 0],
          [0, -h],
          [3, 0],
        ],
        true,
      );
      fill(c, p, "#efe6ca");
      stroke(c, p, colour.ink, 0.85);
      fill(
        c,
        line(
          [
            [0, 0],
            [0, -h],
            [3, 0],
          ],
          true,
        ),
        colour.ink,
      );
      c.rotate(Math.PI / 4);
    }
    c.restore();
  }
  function paint(v) {
    const c = v.canvas.getContext("2d"),
      mode = v.mode(),
      risk = mode === "risk";
    c.setTransform(v.dpr, 0, 0, v.dpr, 0, 0);
    c.lineCap = "round";
    c.lineJoin = "round";
    background(c, v);
    v.hits = [];
    v.labels = [];
    v.boxes = [
      [v.w - 74, 10, v.w, 90],
      [12, v.h - 49, 175, v.h],
    ];
    if ((v === first && !split) || (v !== first && innerWidth > 760))
      v.boxes.push([v.w - 67, v.h - 202, v.w, v.h]);
    if (v !== first) v.boxes.push([0, 0, 190, 58]);
    if (mode === "plan") manuscript(c, v, 1);
    if (mode === "modern" && shade.naturalWidth) {
      c.save();
      c.globalCompositeOperation = "multiply";
      c.globalAlpha = 0.68;
      c.drawImage(shade, ...screen(v, [-4800, 5100]), 10500 * v.scale, 10500 * v.scale);
      c.restore();
    }
    const [west, north] = world(v, [-20, -20]),
      [east, south] = world(v, [v.w + 20, v.h + 20]);
    if (visible.has("grid") || mode === "modern") {
      for (let x = Math.ceil(west / 500) * 500; x < east; x += 500)
        stroke(
          c,
          line(
            [
              [x, south],
              [x, north],
            ].map((p) => screen(v, p)),
          ),
          "#645b4740",
          1,
          [3, 4],
        );
      for (let y = Math.ceil(south / 500) * 500; y < north; y += 500)
        stroke(
          c,
          line(
            [
              [west, y],
              [east, y],
            ].map((p) => screen(v, p)),
          ),
          "#645b4740",
          1,
          [3, 4],
        );
    }
    if (mode === "map" || risk) {
      const riskPanel = $("mode").value === "risk" || (split && $("reference").value === "risk");
      const showWarnings = visible.has("UZ") && (risk || !riskPanel);
      if (visible.has("WD")) regrowth(c, v);
      for (const f of land) {
        if (!visible.has(f.group) || (f.group === "UZ" && !showWarnings)) continue;
        const [x, y, r, t] = f.bounds;
        if (x > east || y > north || r < west || t < south) continue;
        feature(
          c,
          v,
          f,
          f.xy.map((p) => screen(v, p)),
        );
      }
      if (visible.has("names") || visible.has("old")) {
        if (visible.has("old") && visible.has("RD")) {
          const old = byId.get("RD14");
          label(c, v, old, screen(v, old.xy.at(-1)), old.historicalLabels[1], -1, -1, -0.2);
        }
        for (const [id, txt, dx, dy, angle, min = 0, i] of captions) {
          const f = byId.get(id);
          if (!visible.has(f.group) || min > v.scale) continue;
          const title = [
            ...new Set([
              visible.has("names") && (txt || f.name),
              visible.has("old") &&
                (id === "RD14" ? (i === 45 ? f.historicalLabels[0] : "") : f.historicalLabels[0]),
            ]),
          ]
            .filter(Boolean)
            .join(" · ");
          if (title) label(c, v, f, screen(v, i == null ? f.focus : f.xy[i]), title, dx, dy, angle);
        }
      }
      if (showWarnings) {
        for (const f of land.filter((f) => f.group === "UZ"))
          label(c, v, f, screen(v, f.focus), f.name, 0, 0);
        for (const f of land.filter((f) => visible.has(f.group) && f.confidence.identity === "disputed")) {
          const p = dot(...screen(v, median(f)), 9);
          stroke(c, p, "#923d26", 2, [3, 3]);
        }
      }
      manuscript(c, v, opacity);
    }
    pins(c, v, mode === "modern");
    if (ends.length) {
      const pts = ends.map((p) => screen(v, p));
      stroke(c, line(pts), "#832d19", 2, [6, 3]);
      for (const p of pts) fill(c, dot(...p, 5), "#832d19");
    }
    furniture(c, v);
  }
  function tap(v, p) {
    if (measuring) {
      if (ends.length === 2) ends = [];
      ends.push(world(v, p));
      measureText();
      schedule();
      return;
    }
    const target = v.labels.find(({ box: [a, b, d, e] }) => p[0] > a && p[0] < d && p[1] > b && p[1] < e);
    if (target) return inspectFeature(target.f);
    const c = v.canvas.getContext("2d");
    c.save();
    c.resetTransform();
    c.setLineDash([]);
    const hits = v.hits
      .slice()
      .reverse()
      .filter(({ f, p: path, w }) => {
        c.lineWidth = w;
        if (f.group === "UZ") return c.isPointInStroke(path, ...p);
        return (
          ((f.poly || f.shape === "Point") && c.isPointInPath(path, ...p)) || c.isPointInStroke(path, ...p)
        );
      });
    c.restore();
    hits.sort((a, b) => Number(a.f.poly) - Number(b.f.poly));
    if (hits.length) {
      inspectFeature(hits[0].f);
      if (hits.length > 1) {
        add("small", "Also here");
        for (const { f } of hits.slice(1))
          add("button", f.name + " · " + f.id).onclick = () => inspectFeature(f);
      }
    } else {
      const zone = v.hits.find((h) => h.f.group === "UZ" && c.isPointInPath(h.p, p[0] * v.dpr, p[1] * v.dpr));
      if (zone) inspectFeature(zone.f);
      else close();
    }
  }
  const panel = $("content");
  function show(head, kicker) {
    $("drawer").hidden = false;
    panel.replaceChildren();
    $("drawer").scrollTop = 0;
    add("small", kicker);
    add("h2", head);
  }
  function add(tag, text, where = panel) {
    const el = document.createElement(tag);
    el.textContent = text;
    where.append(el);
    return el;
  }
  function pair(name, value) {
    const row = add("div", name);
    row.className = "pair";
    add("b", value, row);
  }
  function close() {
    $("drawer").hidden = true;
    selectedFeature = null;
    schedule();
  }
  $("shut").onclick = close;
  function inspectFeature(f) {
    selectedFeature = f;
    schedule();
    show(f.name, f.group === "proxy" ? "Modern comparison" : f.id + " · " + f.kind);
    const [e, n] = f.focus;
    if (f.group === "proxy") {
      add("p", f.place?.proxyNote || f.point.note);
      add("p", f.place?.reference || f.point.ref);
    } else {
      if (f.historicalLabels.length) add("p", "French reading · " + f.historicalLabels.join(", "));
      add("p", f.notes);
      add("small", "Evidence");
      add("p", "Pressat, Chevrier & Regnault · " + f.observationPeriod);
      add(
        "p",
        f.plates.map((k) => (k === "M02" ? k : "Russian fig. " + k)).join(" · ") +
          " · " +
          f.sourceObservations.join(", "),
      );
      add("p", f.sourceReferences.concat(f.evidence).join(" · "));
      if (f.warnings.length)
        add("p", "Paper warnings · " + f.warnings.map((k) => byId.get(k).name).join(", "));
      pair("Method", f.reconstructionMethod);
      for (const [k, val] of Object.entries(f.confidence)) pair(k[0].toUpperCase() + k.slice(1), val);
      add("p", "Reference v0.1 · 238.85 m RMS at six checks. Local error unknown.");
      const a = add("a", "Open research notes ↗");
      a.href =
        research +
        ({
          FT: "fortifications/",
          CR: "crossings/",
          HY: "drainage.md",
          UZ: "drainage.md",
        }[f.group] || "reconstruction/");
      a.target = "_blank";
      a.rel = "noopener";
      for (const id of f.plates.filter((k) => plates[k])) {
        const b = add("button", "Compare detail · fig. " + id);
        b.style.marginTop = "12px";
        b.onclick = () => {
          plate = id;
          $("reference").value = "plan";
          compare(true);
          const crop = plates[id];
          const [[a, b, x], [d, e, y]] = crop.similarity.matrix;
          const cx = (crop.left + crop.width) / 2,
            cy = crop.height / 2;
          const focus =
            f.plates.length === 1
              ? f.focus
              : predict(models.area, [a * cx + b * cy + x, d * cx + e * cy + y]);
          locate(focus, Math.max(0.38, first.scale));
        };
      }
    }
    add("p", (f.crown ? "Crown pick · E " : "Feature centre · E ") + signed(e) + " · N " + signed(n) + " m");
    if (f.group === "proxy") {
      const link = add("a", "Inspect modern map ↗");
      const [lon, lat] = f.place ? [f.place.lon, f.place.lat] : [f.point.lon, f.point.lat];
      link.href = lat
        ? "https://www.openstreetmap.org/#map=16/" + lat + "/" + lon
        : "https://www.openstreetmap.org/#map=13/55.52/35.82";
      link.target = "_blank";
      link.rel = "noopener";
    }
  }
  function toggle(k, on) {
    if (on) visible.add(k);
    else visible.delete(k);
    keyList();
    schedule();
  }
  function layerMenu() {
    show("Layers", "Map key");
    add("p", "A dashed circle marks an unresolved passage. Red buildings show post-battle marks only.");
    const range = add("input", "", add("label", "Manuscript opacity"));
    range.type = "range";
    range.value = opacity * 100;
    range.oninput = () => {
      opacity = range.value / 100;
      schedule();
    };
    if (Object.keys(plates).length) {
      const choose = add("select", "", add("label", "Detail plate"));
      choose.add(new Option("Whole sheet", ""));
      for (const k of Object.keys(plates)) choose.add(new Option(k + " · " + plateNames[k], k));
      choose.value = plate;
      choose.onchange = () => {
        plate = choose.value;
        schedule();
      };
    } else add("button", "Load local French plan").onclick = () => $("fileInput").click();
    for (const [k, name] of Object.entries(layers)) {
      const input = add("input", "", add("label", name));
      input.type = "checkbox";
      input.checked = visible.has(k);
      input.onchange = () => toggle(k, input.checked);
    }
    add(
      "p",
      "Sharp dark firs indicate tall forest. Lighter broken edges show five relative densities of low growth. Blue-green marks meadows. Hachure weight indicates relative steepness.",
    );
    add(
      "p",
      "Double lines mark roads. Single dashes suggest temporary tracks. Red marks indicate burning and hollow marks possible dismantling after the fighting. Stars locate the French command and bivouac signs.",
    );
    add("button", "Show entire study boundary").onclick = () => {
      close();
      locate([1540, 560], Math.min((first.w - 30) / 27100, (first.h - 30) / 19000));
    };
    add(
      "p",
      "Dotted blue rings mark possible fords. Brown branches mark abatis. Blank paper is unclassified. Select a line, symbol or name to inspect its evidence.",
    );
    add(
      "p",
      "Modern relief produced using Copernicus WorldDEM-30 © DLR e.V. 2010-2014 and © Airbus Defence and Space GmbH 2014-2018 provided under COPERNICUS by the European Union and ESA; all rights reserved.",
    );
    add(
      "p",
      "Amber areas mark possible paper damage. Dashed rings in confidence view indicate disputed identities. Modern view includes surface relief, reference points and protected outlines.",
    );
  }
  $("key").onclick = layerMenu;
  const legend = [
    [
      "HY",
      "Watercourse",
      '<path stroke="#567984" stroke-width="5" d="M2 15Q9 4 18 11T38 6"/><path stroke="#a4c5c7" stroke-width="3" d="M2 15Q9 4 18 11T38 6"/>',
    ],
    [
      "basin",
      "Ponds & marsh",
      '<path fill="#85b7ae" stroke="#52776a" d="M3 16Q8 4 18 10T37 12L33 19H6Z"/><path stroke="#355e50" d="M10 8L15 15V5M15 15L19 8M22 9L26 15V4M26 15L31 9"/>',
    ],
    [
      "RD",
      "Roads",
      '<path stroke="#865336" stroke-width="6" d="M1 16L39 6"/><path stroke="#eabb81" stroke-width="4" d="M1 16L39 6"/>',
    ],
    ["CR", "Crossing", '<path d="M3 8H37M3 14H37M11 5L14 8V14L11 17M29 5L26 8V14L29 17"/>'],
    [
      "BL",
      "Building marks",
      '<path fill="#ae634b" d="M6 6H13V13H6ZM17 10H25V16H17Z"/><path d="M29 5H35V12H29Z"/>',
    ],
    [
      "WD",
      "Wood & scrub",
      '<path fill="#a0af82" stroke="#596943" d="M3 13Q0 7 7 6Q12 0 15 7Q24 -2 26 8Q33 2 37 9L36 15H4Z"/><path d="M11 11V18M21 9V16M31 11V18"/>',
    ],
    [
      "AG",
      "Field & garden",
      '<path stroke="#af9f6c" fill="#e2d2a4" d="M4 6H36V16H4ZM7 15L13 6M13 15L19 6M19 15L25 6M25 15L31 6"/>',
    ],
    [
      "RL",
      "Slope marks",
      '<path stroke="#907351" d="M3 8L6 14M7 6L10 16M11 5L14 14M15 5L18 18M19 5L22 16M23 6L26 19M27 7L30 16M31 8L34 15"/>',
    ],
    ["FT", "Fieldwork", '<path stroke="#844e30" stroke-width="4" d="M5 12L12 15L21 5L36 12"/>'],
  ];
  function keyList() {
    const list = $("keylist");
    list.replaceChildren();
    for (const [k, title, svg] of legend) {
      const b = add("button", "", list);
      b.innerHTML = '<svg viewBox="0 0 40 22">' + svg + "</svg>" + title;
      b.setAttribute("aria-pressed", visible.has(k));
      b.onclick = () => {
        toggle(k, !visible.has(k));
        if (!$("drawer").hidden && panel.querySelector("input[type=checkbox]")) layerMenu();
      };
    }
  }
  function change() {
    const mode = $("mode").value;
    if (mode === "risk" || (split && $("reference").value === "risk")) visible.add("UZ");
    else if ($("reference").value !== "risk" || !split) visible.delete("UZ");
    $("intro").textContent = {
      map: "Follow the Kolocha to the Moskva or the post road east past the Stonets estates. Blank paper is unclassified.",
      risk: "Amber marks vulnerable paper. Rings indicate disputed readings. All positions are provisional.",
      modern:
        "Copernicus surface relief, modern reference points and protected outlines. Includes tree canopy.",
      plan: "Post-battle French survey. Choose a registered detail in Layers when using the private edition.",
    }[mode];
    $("keylist").hidden = !["risk", "map"].includes(mode);
    close();
    schedule();
  }
  $("mode").onchange = () => {
    if ($("mode").value === $("reference").value)
      $("reference").value = $("mode").value === "map" ? "plan" : "map";
    change();
  };
  $("reference").onchange = () => {
    change();
  };
  function compare(on) {
    split = on;
    atlas.classList.toggle("split", on);
    $("compare").setAttribute("aria-pressed", String(on));
    $("other").parentElement.hidden = !on;
    change();
    sizeViews();
  }
  $("compare").onclick = () => compare(!split);
  $("findLand").onclick = () => {
    show("Find a feature", "Village, river or survey ID");
    const input = add("input", "");
    input.id = "searchLand";
    input.placeholder = "Borodino, Barodina, FT06…";
    const results = add("div", "");
    results.id = "landResults";
    const searchable = land.slice().sort((a, b) => Number(b.group === "ST") - Number(a.group === "ST"));
    input.oninput = () => {
      results.replaceChildren();
      const term = input.value.toLowerCase().trim();
      for (const f of searchable) {
        if (
          ![f.id, f.name, f.nameRu, ...f.historicalLabels, ...f.evidence]
            .filter(Boolean)
            .join(" ")
            .toLowerCase()
            .includes(term)
        )
          continue;
        const b = add("button", f.name + " · " + f.id, results);
        b.onclick = () => {
          $("mode").value = "map";
          change();
          toggle(f.group, true);
          const [x, y, r, t] = f.bounds;
          locate(f.focus, Math.min(0.77, first.w / (r - x + 480), first.h / (t - y + 480)));
          inspectFeature(f);
        };
      }
      const a = add("a", "All 33 settlement identities ↗", results);
      a.href = "#alignment";
      a.onclick = () =>
        setTimeout(() => {
          $("findPlace").click();
          $("query").value = input.value;
          $("query").dispatchEvent(new Event("input"));
        }, 60);
    };
    input.oninput();
    input.focus();
  };
  function measureText() {
    $("readout").hidden = !measuring;
    $("readout").textContent =
      ends.length === 2
        ? Math.round(distance(minus(...ends))) + " m · select to start again"
        : ends.length
          ? "Select end point"
          : "Select start point";
  }
  $("measure").onclick = () => {
    measuring = !measuring;
    ends = [];
    close();
    $("measure").setAttribute("aria-pressed", String(measuring));
    measureText();
  };
  $("loadLocal").onclick = () => $("fileInput").click();
  $("enlarge").onclick = () => zoom(first, 1.55);
  $("shrink").onclick = () => zoom(first, 1 / 1.55);
  $("home").onclick = () => {
    close();
    reset();
  };
  window.addEventListener("keydown", (e) => {
    if (!atlas.hidden && e.key === "Escape") close();
  });
  window.addEventListener("planready", schedule);
  new MutationObserver(schedule).observe($("notice"), { childList: true });
  for (const p of Object.values(plates)) p.image.addEventListener("load", schedule);
  new ResizeObserver(sizeViews).observe($("sheets"));
  function switchPage() {
    const field = location.hash !== "#alignment";
    atlas.hidden = !field;
    document.body.classList.toggle("field", field);
    if (field) {
      sizeViews();
      if (!first.started) {
        reset();
        first.started = true;
      }
    }
  }
  window.addEventListener("hashchange", switchPage);
  keyList();
  change();
  switchPage();
})();
