/* Drawn objects shared between videos. Each is centred on 0, 0, about 280 tall, and returns its moving parts.
   Add a new object here once a second video needs it; until then keep it in that topic's scenes.js. */
// Objects are two steps lighter than the background furniture, so they read on a small screen.
const B = { body: "#5b4029", edge: "#8a6443" };
function shadow(p, w = 130, y = 156) { return el(p, "ellipse", { cx: 0, cy: y, rx: w, ry: 12, fill: C.deep, opacity: 0.7 }); }

/** A rounded border whose left edge can slide, so it takes in more or fewer machines. */
function border(p, left, { top = 385, bottom = 880, right = 1800, color = C.orange, dash } = {}) {
  const r = rect(p, left, top, right - left, bottom - top, 56, "none", { stroke: color, "stroke-width": 7, ...(dash ? { "stroke-dasharray": dash } : {}) });
  const set = (x) => { r.setAttribute("x", x); r.setAttribute("width", right - x); };
  return { r, slide(t, a, b, d = 0.75) { drive(t, d, a, b, set, "back.inOut(1.2)"); cue("sweep", t, 0.8); } };
}

/** The last scene of every video: the dot comes home and becomes the site's mark, then the next topic is named at `when`. */
function endCard({ g, start }, next, when) {
  const badge = rect(g, 850, 200, 220, 220, 48, "#2e1b10", { stroke: C.crust, "stroke-width": 5 }); pop(badge, start + 0.3);
  dot.to(start - 0.2, 960, 1130, 0.05); dot.show(start, 1, 0.05); dot.to(start + 0.2, 960, 310, 1.0); dot.size(start + 0.9, 3.4, 0.6); tl.to(dot.halo, { opacity: 0, duration: 0.4 }, start + 0.9); cue("note", start + 1.1);
  rise(text(g, 960, 560, "AI Base", { font: SERIF, size: 150, anchor: "middle" }), start + 0.9);
  rise(text(g, 960, 635, "ai.saranmahadev.in", { font: MONO, size: 40, anchor: "middle", color: C.cocoa }), start + 1.05);
  rise(text(g, 960, 800, "Next", { font: MONO, size: 38, anchor: "middle", color: C.glow }), when - 0.2); rise(text(g, 960, 880, next, { font: SERIF, size: 84, anchor: "middle" }), when);
}

function calculator(p) {
  shadow(p, 105);
  rect(p, -100, -145, 200, 295, 24, B.edge); rect(p, -100, -145, 200, 286, 24, B.body);
  rect(p, -78, -122, 156, 66, 10, C.deep);
  const screen = text(p, 64, -76, "", { font: MONO, size: 38, anchor: "end", color: C.glow });
  const keys = [];
  for (let r = 0; r < 4; r++) for (let c = 0; c < 3; c++) keys.push(rect(p, -78 + c * 55, -36 + r * 43, 46, 34, 8, r === 3 && c === 2 ? C.orange : B.edge));
  return { keys, screen, sum(t) {
    const show = ["2", "2+", "2+2", "4"];
    gsap.set(screen, { opacity: 1 });
    [1, 11, 1, 11].forEach((k, i) => { const u = t + i * 0.28; tl.to(keys[k], { y: 4, duration: 0.07, yoyo: true, repeat: 1 }, u); cue("tick", u, 0.7); tl.set(screen, { textContent: show[i] }, u + 0.07); });
  } };
}

function thermostat(p) {
  shadow(p, 125);
  rect(p, -140, -140, 280, 288, 44, B.edge); rect(p, -140, -140, 280, 280, 44, B.body);
  circle(p, 0, 0, 112, C.deep);
  const polar = (a, r) => [Math.cos((a * Math.PI) / 180) * r, Math.sin((a * Math.PI) / 180) * r];
  for (let a = 150; a <= 390; a += 20) { const [x, y] = polar(a, 84), [u, v] = polar(a, 98); path(p, `M${x} ${y}L${u} ${v}`, B.edge, 4); }
  const arcTo = (a) => { const [x, y] = polar(150, 91), [u, v] = polar(a, 91); return `M${x} ${y}A91 91 0 ${a - 150 > 180 ? 1 : 0} 1 ${u} ${v}`; };
  const arc = path(p, arcTo(200), C.orange, 9), num = text(p, 0, 20, "16°", { font: SERIF, size: 66, anchor: "middle" });
  const set = (v) => { arc.setAttribute("d", arcTo(150 + (v - 10) * 15)); num.textContent = `${Math.round(v)}°`; };
  set(16);
  return { arc, num, warm(t, from = 16, to = 21, d = 1.6) { drive(t, d, from, to, set); } };
}

function routePlanner(p, grounded = true) {
  if (grounded) shadow(p, 135);
  rect(p, -145, -140, 290, 288, 26, B.edge); rect(p, -145, -140, 290, 280, 26, C.oat, { stroke: B.edge, "stroke-width": 5 });
  for (const d of ["M-140 -62H140", "M-140 22H140", "M-140 92H140", "M-78 -135V135", "M6 -135V135", "M84 -135V135", "M-140 60L60 -135"]) path(p, d, B.body, 11, { "stroke-linecap": "butt" });
  const way = path(p, "M-78 92 V22 H6 V-62 H84", C.orange, 12);
  circle(p, -78, 92, 15, C.milk); circle(p, -78, 92, 6, C.bg);
  const pin = group(p, 84, -62);
  el(pin, "path", { d: "M0 0 C-10 -18 -25 -28 -25 -46 A25 25 0 1 1 25 -46 C25 -28 10 -18 0 0Z", fill: C.milk }); circle(pin, 0, -46, 9, C.bg);
  return { way, pin, go(t, d = 1.3) { draw(way, t, { d }); pop(pin, t + d * 0.8, { d: 0.4 }); } };
}

function envelope(p, x, y, scale = 1, junk = false) {
  const g = group(p, x, y, scale), edge = junk ? C.orange : C.cocoa;
  rect(g, -62, -42, 124, 84, 8, junk ? C.glow : C.milk);
  path(g, "M-60 -36 L0 12 L60 -36", junk ? "#a8480a" : C.muted, 5);
  if (junk) path(g, "M-14 24H14", "#a8480a", 5); else circle(g, 42, -24, 0, edge);
  return g;
}
function spamFilter(p) {
  shadow(p, 140);
  const mail = [envelope(p, 0, -92, 0.95), envelope(p, 0, -92, 0.95, true), envelope(p, 0, -92, 0.95)];
  rect(p, -145, -28, 290, 176, 26, B.edge); rect(p, -145, -28, 290, 168, 26, B.body);
  rect(p, -85, -14, 170, 16, 8, C.deep);
  rect(p, -118, 36, 108, 78, 12, C.deep); rect(p, 10, 36, 108, 78, 12, C.deep);
  const good = path(group(p, -64, 76, 0.8), "M-24 2 L-7 20 L26 -20", C.milk, 9), bad = path(group(p, 64, 76, 0.8), "M-19 -19 L19 19 M19 -19 L-19 19", C.orange, 9);
  gsap.set(mail, { opacity: 0 }); gsap.set([good, bad], { opacity: 0.25 });
  return { good, bad, sort(t, gap = 0.75) {
    mail.forEach((m, i) => { const u = t + i * gap, side = i === 1 ? bad : good;
      tl.fromTo(m, { y: -70, opacity: 0 }, { y: 0, opacity: 1, duration: 0.32, ease: "power2.out", immediateRender: false }, u);
      tl.to(m, { y: 96, duration: 0.3, ease: "power2.in" }, u + 0.36); tl.set(m, { opacity: 0 }, u + 0.66);
      tl.to(side, { opacity: 1, duration: 0.12 }, u + 0.66); tl.to(side, { opacity: 0.25, duration: 0.5 }, u + 0.9); cue("tick", u + 0.66, 0.7); });
  } };
}

function person(p, color = C.cocoa) {
  circle(p, 0, -52, 44, color); return el(p, "path", { d: "M-82 92 C-82 24 -46 8 0 8 C46 8 82 24 82 92Z", fill: color });
}
function robot(p, color = C.cocoa) {
  path(p, "M0 -96V-70", color, 8); circle(p, 0, -102, 10, C.orange);
  rect(p, -56, -72, 112, 84, 24, color); circle(p, -24, -30, 10, C.bg); circle(p, 24, -30, 10, C.bg);
  return rect(p, -76, 24, 152, 68, 22, color);
}

/** A layered network w by h, centred: network(p, [4, 5, 3], 600, 300). grow() draws it, pulse() sends activity through it. */
function network(p, layers, w, h, { r = 17, line = B.edge, fill = C.cocoa } = {}) {
  const at = (l, i) => [(l / (layers.length - 1) - 0.5) * w, layers[l] === 1 ? 0 : (i / (layers[l] - 1) - 0.5) * h * Math.min(1, layers[l] / Math.max(...layers) + 0.15)];
  const edges = layers.slice(1).map((n, l) => Array.from({ length: layers[l] * n }, (_, k) => { const [x, y] = at(l, k % layers[l]), [u, v] = at(l + 1, Math.floor(k / layers[l])); return path(p, `M${x} ${y}L${u} ${v}`, line, 3, { opacity: 0.55 }); }));
  const nodes = layers.map((n, l) => Array.from({ length: n }, (_, i) => circle(p, ...at(l, i), r, fill)));
  return { nodes, edges, at,
    grow(t, step = 0.16) { layers.forEach((_, l) => { pop(nodes[l], t + l * step, { d: 0.4, stagger: 0.03 }); if (l) { gsap.set(edges[l - 1], { opacity: 0 }); tl.to(edges[l - 1], { opacity: 0.55, duration: 0.35 }, t + l * step); } }); },
    pulse(t, step = 0.22) { layers.forEach((_, l) => { tl.to(nodes[l], { fill: C.orange, duration: 0.14, stagger: 0.02 }, t + l * step); tl.to(nodes[l], { fill, duration: 0.5 }, t + l * step + 0.4); }); cue("tick", t, 0.6); } };
}
