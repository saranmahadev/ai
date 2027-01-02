/* AI, ML, DL and Generative AI. The picture: three rooms, one inside the next, that the camera dives through,
   and a band that cuts across all of them because it is named after something else. */
const INK = "#2e1b10";
const ROOM = { ai: [140, 130, 1640, 880], ml: [560, 290, 1170, 680], dl: [960, 440, 730, 490] };
const BAND = [230, 740, 1400, 150];
/** The three rooms, each a group that can be brought in on its own. */
function rooms(p) {
  const one = (k, name, fill, size) => { const [x, y, w, h] = ROOM[k], g = group(p); rect(g, x, y, w, h, 46, fill, { stroke: C.bark, "stroke-width": 4 }); return { g, box: g.firstChild, name: text(g, x + 44, y + 76, name, { font: SERIF, size }) }; };
  return { ai: one("ai", "Artificial intelligence", C.oat, 62), ml: one("ml", "Machine learning", "#382517", 58), dl: one("dl", "Deep learning", "#4a3221", 54) };
}
function band(p, t, d = 1.1) {
  const [x, y, w, h] = BAND, r = rect(p, x, y, 0, h, 40, C.orange, { "fill-opacity": 0.2, stroke: C.orange, "stroke-width": 6 }); gsap.set(r, { opacity: 0 });
  tl.to(r, { opacity: 1, duration: 0.05 }, t); drive(t, d, 90, w, (v) => r.setAttribute("width", v), "power3.inOut"); cue("sweep", t);
  const n = text(p, x + 36, y + 90, "Generative AI", { font: SERIF, size: 43, color: C.glow }); rise(n, t + 0.5, { y: 12 }); return { r, n };
}

scene("labels", ({ g, at, start, end, done }) => {
  const chat = group(g, 960, 540); rect(chat, -290, -322, 580, 660, 44, B.edge); rect(chat, -290, -330, 580, 660, 44, B.body); rect(chat, -258, -226, 516, 524, 26, C.deep);
  const face = group(chat, -210, -272, 0.42); robot(face, C.milk); text(chat, -160, -262, "Chatbot", { size: 38 });
  rise(chat, start + 0.1, { y: 70 });
  [[-226, -190, 300, C.bark], [-60, -84, 286, C.milk], [-226, 22, 380, C.bark], [26, 128, 200, C.milk]].forEach(([x, y, w, f], i) => { const b = rect(chat, x, y, w, 76, 24, f); pop(b, start + 0.5 + i * 0.35, { d: 0.4 }); });
  const S = [["AI", "ai", 330, 330], ["Machine learning", "machine", 1570, 330], ["Deep learning", "deep", 330, 720], ["Generative AI", "generative", 1570, 720]].map(([s, w, x, y]) => {
    const o = group(g, x, y), b = group(o), W = Math.max(250, s.length * 29 + 80); rect(b, -W / 2, -58, W, 124, 30, "#d8c8ae"); rect(b, -W / 2, -62, W, 124, 30, C.milk); text(b, 0, 18, s, { font: SERIF, size: 58, anchor: "middle", color: INK });
    const t = at("names", w) - 0.15; gsap.set(b, { opacity: 0, x: x < 960 ? -160 : 160 }); tl.to(b, { opacity: 1, x: 0, duration: 0.6, ease: "back.out(1.4)" }, t); cue("tick", t + 0.3); return { o, b, x, y };
  });
  const w = at("which"); dot.to(w - 0.1, 330, 235, 0.7); [[1570, 235], [330, 625], [1570, 625]].forEach(([x, y], i) => { dot.to(w + 0.75 + i * 0.75, x, y, 0.6); cue("tick", w + 1.2 + i * 0.75, 0.6); });
  const a = at("all", "all"); dot.show(a - 0.2, 0); S.forEach(({ x, y }, i) => check(g, x, y + 116, a + i * 0.14, 1.3));
  S.forEach(({ b }, i) => { const t = at("all", "not") - 0.1 + i * 0.16; tl.to(b, { rotation: i % 2 ? 4 : -4, duration: 0.14, yoyo: true, repeat: 3, ease: "sine.inOut", transformOrigin: "50% 50%" }, t); tl.to(b, { rotation: 0, duration: 0.1 }, t + 0.58); });
  // Three go one inside the next; the fourth stands apart.
  const t3 = at("all", "three") - 0.2; tl.to([chat], { opacity: 0, scale: 0.9, duration: 0.45, transformOrigin: "50% 50%" }, t3);
  tl.to([...g.querySelectorAll(":scope > g")].filter((n) => n.querySelector("path[pathLength]") && !S.some((s) => s.o.parentNode === n)), { opacity: 0, duration: 0.3 }, t3);
  const nest = [[120, 300, 960, 560, C.oat], [190, 430, 820, 390, "#382517"], [260, 560, 680, 220, "#4a3221"]].map(([x, y, W, H, f], i) => { const r = rect(g, x, y, W, H, 40, f, { stroke: C.bark, "stroke-width": 4 }); g.prepend(r); pop(r, at("all", "one", 0) - 0.3 + i * 0.3, { from: 0.9, d: 0.5 }); return r; });
  nest.forEach((r) => g.prepend(r)); nest.slice().reverse().forEach((r) => g.prepend(r));
  [[0, 330, 366], [1, 485, 496], [2, 480, 660]].forEach(([i, x, y], k) => { const s = S[i]; move(s.b, t3 + 0.25 + k * 0.12, { x: x - s.x, y: y - s.y, scale: 0.86, transformOrigin: "50% 50%" }, 0.9); });
  rise(text(g, 600, 235, "How it works", { font: SERIF, size: 84, anchor: "middle" }), at("all", "describe") - 0.1);
  const f = at("all", "fourth") - 0.2; move(S[3].b, f, { x: 1480 - S[3].x, y: 560 - S[3].y }, 0.8); cue("sweep", f);
  rise(text(g, 1480, 235, "What it makes", { font: SERIF, size: 84, anchor: "middle", color: C.glow }), at("all", "produces") - 0.3); cue("note", at("all", "produces"));
});

scene("dive", ({ g, at, start, end, done }) => {
  const w = group(g), cam = camera(w), R = rooms(w);
  pop(R.ai.g, start + 0.1, { from: 0.92, d: 0.7 }); cue("sweep", start + 0.1);
  // No learning: a search that tries moves, and a rule someone wrote.
  const goal = group(w, 1180, 560); [150, 100, 50].forEach((r, i) => { const c = circle(goal, 0, 0, r, i % 2 ? C.bark : C.crust); pop(c, at("ai", "aim") - 0.4 + i * 0.12); }); circle(goal, 0, 0, 0, C.orange);
  dot.show(start, 0, 0.01); dot.to(start + 0.1, 420, 700, 0.1); dot.show(start + 0.7, 1); [[560, 480], [700, 760], [820, 520]].forEach(([x, y], i) => { const t = at("ai", "artificial") + 0.5 + i * 0.75; if (t < at("ai", "toward") - 1.3) { dot.to(t, x, y, 0.65); cue("tick", t + 0.4, 0.5); } }); dot.to(at("ai", "toward") - 0.5, 1180, 560, 1.0); cue("note", at("ai", "goal"));
  const t1 = at("nolearn") - 0.1; cam(t1, 450, 590, 1.55); fade(R.ai.name, t1, 0, 0.3); fade(goal, t1, 0, 0.35); dot.show(at("nolearn"), 0);
  const tree = group(w, 350, 420), N = [[0, -110], [-110, 0], [0, 0], [110, 0], [-140, 110], [-80, 110], [-28, 110], [28, 110], [80, 110], [140, 110]], E = [[0, 1], [0, 2], [0, 3], [1, 4], [1, 5], [2, 6], [2, 7], [3, 8], [3, 9]];
  const s = at("nolearn", "searching") - 0.2, lines = E.map(([a, b]) => path(tree, `M${N[a]}L${N[b]}`, B.edge, 5)), nodes = N.map(([x, y]) => circle(tree, x, y, 18, C.cocoa)); draw(lines, s, { d: 0.35, stagger: 0.07 }); pop(nodes, s, { d: 0.3, stagger: 0.07 });
  [[0, 3, 8], [0, 1, 5], [0, 2, 7]].forEach((way, k) => way.forEach((n, i) => { const t = s + 0.9 + k * 0.5 + i * 0.13; tl.to(nodes[n], { fill: C.orange, duration: 0.1 }, t); if (k < 2) tl.to(nodes[n], { fill: C.cocoa, duration: 0.2 }, t + 0.35); })); cue("tick", s + 0.9); cue("tick", s + 1.4); cue("note", s + 2.0);
  const rule = group(w, 350, 760); rect(rule, -165, -100, 330, 206, 20, "#d8c8ae"); rect(rule, -165, -106, 330, 206, 20, C.milk); const l1 = text(rule, -130, -24, "", { font: MONO, size: 40, color: INK }), l2 = text(rule, -130, 46, "", { font: MONO, size: 40, color: INK });
  const rt = at("nolearn", "following") - 0.2; pop(rule, rt); type(l1, "if this", rt + 0.5, 0.5); type(l2, "do that", rt + 1.1, 0.5);

  // Machine learning: examples, then a line that training swings into place by least squares.
  const t2 = at("ml", "inside") - 0.3; pop(R.ml.g, t2 + 0.5, { from: 0.9 }); cam(t2, 1060, 610, 1.18); fade([tree, rule], t2 + 0.2, 0.25);
  const plot = group(w), sit = pose(plot, 680, 905, 1.45), X = [20, 60, 95, 130, 170, 205, 240, 275], Y = [70, 82, 130, 118, 190, 196, 262, 250], mx = X.reduce((a, b) => a + b) / 8, my = Y.reduce((a, b) => a + b) / 8, slope = X.reduce((a, x, i) => a + (x - mx) * (Y[i] - my), 0) / X.reduce((a, x) => a + (x - mx) ** 2, 0), cut = my - slope * mx;
  const ax = path(plot, "M0 -330V0H300", C.cocoa, 6), fit = path(plot, "M0 -60H290", C.orange, 9), pts = X.map((x, i) => circle(plot, x, -Y[i], 13, C.milk));
  const put = (v) => { const m = slope * v, b = 60 + (cut - 60) * v; fit.setAttribute("d", `M0 ${-b}L290 ${-(b + m * 290)}`); };
  const ghost = X.map((x, i) => circle(plot, x, -Y[i], 13, "none", { stroke: C.muted, "stroke-width": 4 })); pop(ghost, at("ml", "data") - 0.2, { d: 0.35, stagger: 0.06 }); cue("tick", at("ml", "data"));
  draw(ax, at("ml", "here") - 0.5); gsap.set(fit, { opacity: 0 }); tl.to(fit, { opacity: 1, duration: 0.3 }, at("ml", "model") - 0.2); cue("tick", at("ml", "model")); pop(pts, at("ml", "supply"), { d: 0.35, stagger: 0.07 }); drive(at("ml", "training"), 1.3, 0, 1, put, "elastic.out(1, 0.6)"); cue("note", at("ml", "sets"));
  const nums = group(w, 1320, 600), val = ["slope", "start"].map((n, i) => { text(nums, 0, i * 130, n, { size: 42, color: C.cocoa }); return text(nums, 150, i * 130 + 6, "", { font: MONO, size: 62, color: C.glow }); }); const show = (v) => { val[0].textContent = (slope * v).toFixed(2); val[1].textContent = (60 + (cut - 60) * v).toFixed(0); }; show(0);
  rise(nums, at("ml", "training") - 0.5); drive(at("ml", "training"), 1.3, 0, 1, show, "power2.out");

  // Deep learning: the innermost room is a network, and the camera goes right up to it.
  const t4 = at("dl", "inside") - 0.3; pop(R.dl.g, t4 + 0.4, { from: 0.9 }); cam(t4, 1325, 690, 1.95, 1.6); fade(R.ml.name, t4, 0, 0.4); fade(nums, t4 - 0.1, 0, 0.3); sit(t4, 620, 850, 1, 1); fade(plot, t4 + 0.5, 0.2);
  const net = network(group(w, 1325, 725), [4, 6, 6, 6, 3], 560, 300, { r: 15 }); const gt = at("dl", "neural") - 0.3; net.grow(gt, 0.2); net.pulse(gt + 1.3); net.pulse(gt + 2.3);
});

// One cat, described by functions so the drawing and its pixels are the same animal.
const inEar = (x, y, s) => { const u = s * x; return y > -190 && y < -60 && u > 40 + (y + 60) * -0.25 && u < 150 && (u - 140) * 0.45 + 0 < (y + 190) * 0.3 && y > -190 + (u - 95) ** 2 * 0.012; };
const KIND = (x, y) => { if (Math.hypot((Math.abs(x) - 58) / 24, (y + 12) / 30) < 1) return "eye"; if (Math.hypot(x / 22, (y - 50) / 15) < 1) return "nose"; if (Math.abs(x) > 72 && Math.abs(x) < 198 && [52, 78].some((c) => Math.abs(y - c - (Math.abs(x) - 72) * 0.06 * (c - 65) / 6) < 6)) return "whisker"; if (Math.hypot(x / 150, (y - 15) / 130) < 1) return "head"; if (inEar(x, y, 1) || inEar(x, y, -1)) return "ear"; return null; };
function cat(p) {
  const ear = (s) => el(p, "path", { d: `M${s * 32} -90L${s * 118} -196Q${s * 132} -204 ${s * 136} -186L${s * 146} -30Z`, fill: C.cocoa }), inner = (s) => el(p, "path", { d: `M${s * 72} -104L${s * 112} -156L${s * 122} -74Z`, fill: C.muted });
  ear(1); ear(-1); inner(1); inner(-1); el(p, "ellipse", { cx: 0, cy: 15, rx: 150, ry: 130, fill: C.cocoa });
  for (const s of [1, -1]) { el(p, "ellipse", { cx: s * 58, cy: -12, rx: 24, ry: 30, fill: C.bg }); circle(p, s * 58 + 8, -22, 8, C.milk); path(p, `M${s * 78} 52L${s * 210} 32M${s * 78} 72L${s * 210} 84`, C.milk, 6); }
  el(p, "path", { d: "M-20 40H20L0 62Z", fill: C.bg }); path(p, "M0 62V76M-26 88Q-10 96 0 76Q10 96 26 88", C.bg, 6);
}
scene("cat", ({ g, at, start, end, done }) => {
  const holder = group(g, 960, 630), body = group(holder, 0, 0, 1.6); cat(body); pop(body, start + 0.15, { from: 0.8, note: true });
  const ask = text(g, 960, 160, "Is this a cat?", { font: SERIF, size: 104, anchor: "middle" }); rise(ask, at("cat", "recognise") - 0.2);
  const head = (s, t, until) => { const h = text(g, 960, 160, s, { font: SERIF, size: 92, anchor: "middle" }); rise(h, t, { y: 24, d: 0.5 }); if (until) fade(h, until, 0, 0.25); return h; };
  const r = at("rules") - 0.1, m = at("measure") - 0.1, p = at("pixels") - 0.1, f = at("features", "features") - 0.2; fade(ask, r - 0.3, 0, 0.25);
  // 1. A person writes the list.
  head("A person lists what to look for", r, m - 0.3);
  const notes = [["Pointed ears", "pointed", 330, 400, "M500 385C600 370 680 375 752 385"], ["Whiskers", "whiskers", 1600, 790, "M1475 775C1420 765 1370 762 1312 764"], ["Fur", "fur", 420, 930, "M480 915C610 905 710 875 790 822"]].map(([s, word, x, y, d]) => { const t = at("rules", word) - 0.15, a = text(g, x, y, s, { size: 54, anchor: "middle" }), l = path(g, d, C.orange, 6); rise(a, t, { y: 16 }); draw(l, t + 0.1, { d: 0.4 }); cue("tick", t); return [a, l]; }).flat(); fade(notes, m - 0.3, 0, 0.3);
  // 2. A person measures; training sets how much each measurement counts.
  head("A person picks the measurements", m, p - 0.3); move(holder, m, { x: -380 }, 0.8);
  const e = at("measure", "ear") - 0.1, k = at("measure", "whisker") - 0.1, rulers = [path(holder, "M0 -318V-160M-20 -318H20M-20 -160H20", C.orange, 7), path(holder, "M125 222H336M125 202V242M336 202V242", C.orange, 7)];
  rulers[0].setAttribute("transform", "translate(262 0)"); draw(rulers[0], e, { d: 0.5 }); draw(rulers[1], k, { d: 0.5 }); cue("tick", e); cue("tick", k);
  const sl = [["Ear shape", 430, e, 0.82], ["Whisker length", 660, k, 0.38]].map(([s, y, t, to]) => { const q = group(g, 1130, y); text(q, 0, -44, s, { size: 48 }); path(q, "M0 20H600", C.bark, 12); const on = path(q, "M0 20H300", C.orange, 12), kn = circle(q, 300, 20, 26, C.milk); rise(q, t + 0.15); drive(at("measure", "training") - 0.1, 1.5, 0.5, to, (v) => { on.setAttribute("d", `M0 20H${v * 600}`); kn.setAttribute("cx", v * 600); }, "elastic.out(1, 0.55)"); return q; });
  const cap = text(g, 1130, 850, "How much each one counts", { size: 42, color: C.glow }); rise(cap, at("measure", "training")); cue("note", at("measure", "counts") - 0.3); fade([...sl, cap, ...rulers], p - 0.3, 0, 0.3);
  // 3. Nobody picks: the animal becomes its pixels, and the useful pieces light up by themselves.
  const head3 = head("Nobody tells it what to look for", p, f - 0.25);
  const Q = 30, U = 400 / Q, px = group(holder, 0, 0, 1.6), cells = []; for (let j = 0; j < Q; j++) for (let i = 0; i < Q; i++) { const x = -210 + (i + 0.5) * 14, y = -215 + (j + 0.5) * 14, kind = KIND(x, y); cells.push({ kind, x, y, n: rect(px, x - 6.4, y - 6.4, 12.8, 12.8, 2, { eye: C.deep, nose: C.deep, whisker: C.milk, head: C.cocoa, ear: C.muted }[kind] || C.crust) }); }
  const raw = at("pixels", "raw") - 0.3; gsap.set(cells.map((c) => c.n), { opacity: 0 }); tl.to(cells.map((c) => c.n), { opacity: 1, duration: 0.12, stagger: { amount: 0.7, from: "start" } }, raw); fade(body, raw + 0.5, 0, 0.3); cue("sweep", raw);
  const lit = (kind, t) => { const ns = cells.filter((c) => c.kind === kind).map((c) => c.n); tl.to(ns, { fill: C.orange, duration: 0.25, stagger: { amount: 0.3 } }, t); cue("tick", t); };
  const wo = at("pixels", "works"); lit("ear", wo); lit("eye", wo + 0.7); lit("whisker", wo + 1.4);
  const net = network(group(g, 1420, 620), [6, 7, 7, 2], 560, 440); net.grow(raw + 0.7); [0, 0.7, 1.4].forEach((k) => net.pulse(wo + k)); fade(net.nodes[0][0].parentNode, f - 0.3, 0, 0.25);
  // The pieces it found, cut from the same pixels.
  const fh = text(g, 960, 160, "Features", { font: SERIF, size: 120, anchor: "middle", color: C.glow }); rise(fh, f); cue("note", f);
  [["ear", 96, -125, 1230], ["eye", 58, -12, 1460], ["whisker", 140, 62, 1690]].forEach(([kind, cx, cy, x], i) => { const t = at("features", "useful") + i * 0.3, o = group(g, x, 540), c = group(o); rect(c, -100, -100, 200, 200, 22, C.oat, { stroke: C.orange, "stroke-width": 6 }); cells.filter((q) => Math.abs(q.x - cx) < 46 && Math.abs(q.y - cy) < 46).forEach((q) => rect(c, (q.x - cx) * 1.95 - 12.5, (q.y - cy) * 1.95 - 12.5, 25, 25, 3, q.kind === kind ? C.orange : { head: C.cocoa, eye: C.deep, nose: C.deep, whisker: C.milk, ear: C.muted }[q.kind] || C.crust));
    gsap.set(c, { opacity: 0, x: 580 + cx * 1.6 - x, y: 90 + cy * 1.6, scale: 0.4, transformOrigin: "50% 50%" }); tl.to(c, { opacity: 1, duration: 0.15 }, t); tl.to(c, { x: 0, y: 0, scale: 1, duration: 0.8, ease: "power3.inOut" }, t); cue("tick", t + 0.6); });
  rise(text(g, 1460, 760, "Found, not given", { font: SERIF, size: 76, anchor: "middle" }), at("features", "own") - 0.2);
});

scene("output", ({ g, at, start, end, done }) => {
  const box = group(g, 960, 540); rect(box, -190, -152, 380, 320, 44, B.edge); rect(box, -190, -160, 380, 320, 44, B.body); rect(box, -130, -100, 260, 200, 26, C.deep); const q = text(box, 0, 40, "?", { font: SERIF, size: 130, anchor: "middle", color: C.cocoa }); pop(box, start + 0.15, { from: 0.8 });
  const head = text(g, 960, 150, "Generative AI", { font: SERIF, size: 112, anchor: "middle", color: C.glow }); rise(head, at("fourth", "generative") - 0.2);
  const cards = [["Text", "text", 370, 330], ["Images", "images", 1550, 330], ["Sound", "sound", 370, 780], ["Code", "code", 1550, 780]].map(([s, w, x, y], i) => {
    const t = at("fourth", w) - 0.2, side = x < 960 ? -1 : 1, wire = path(g, `M${960 + side * 190} ${540 + (y < 540 ? -60 : 60)}C${960 + side * 290} ${540 + (y < 540 ? -60 : 60)} ${x - side * 300} ${y} ${x - side * 205} ${y}`, C.orange, 6); draw(wire, t - 0.1, { d: 0.35 });
    const o = group(g, x, y), c = group(o), b = rect(c, -200, -130, 400, 260, 28, C.oat, { stroke: C.bark, "stroke-width": 5 }); pop(c, t + 0.15, { note: true }); text(c, 0, 186, s, { size: 42, anchor: "middle", color: C.cocoa });
    if (i === 0) [300, 250, 320, 170].forEach((W, k) => { const r = rect(c, -160, -82 + k * 46, 0, 18, 9, C.milk); drive(t + 0.4 + k * 0.16, 0.25, 0, W, (v) => r.setAttribute("width", v)); });
    if (i === 1) { const sun = circle(c, 90, -50, 34, C.glow), hill = el(c, "path", { d: "M-196 126V60L-90 -50L10 50L70 0L196 100V126Z", fill: C.cocoa }); pop(sun, t + 0.5); rise(hill, t + 0.35, { y: 40 }); }
    if (i === 2) Array.from({ length: 17 }, (_, k) => { const h = 24 + 130 * Math.abs(Math.sin(k * 0.9) * Math.cos(k * 0.33)), r = rect(c, -166 + k * 20, -h / 2, 11, h, 5.5, C.milk); pop(r, t + 0.35 + k * 0.03, { d: 0.3 }); });
    if (i === 3) ["def hello():", "  print(“hi”)"].forEach((l, k) => type(text(c, -164, -18 + k * 58, "", { font: MONO, size: 34, color: k ? C.glow : C.milk }), l, t + 0.4 + k * 0.5, 0.45));
    return { b, wire };
  });
  const n = at("named") - 0.1; tl.to(box, { opacity: 0.3, duration: 0.5 }, at("named", "not") - 0.2); cards.forEach(({ b }, i) => tl.to(b, { stroke: C.orange, duration: 0.3 }, n + 0.5 + i * 0.12)); tl.to(cards.map((c) => c.wire), { opacity: 0.4, duration: 0.4 }, n + 1);
  rise(text(g, 960, 985, "Named after the output", { font: SERIF, size: 76, anchor: "middle" }), at("named", "out") - 0.3);
});

// A real word counter: the counts on screen are counted here, from the sentence on screen.
const SAMPLE = "the cat sat on the mat and the dog sat on the cat and the cat saw the dog".split(" ");
const FOLLOW = SAMPLE.slice(0, -1).reduce((m, w, i) => { (m[w] ??= {})[SAMPLE[i + 1]] = (m[w][SAMPLE[i + 1]] || 0) + 1; return m; }, {});
scene("chain", ({ g, at, start, end, done }) => {
  const said = text(g, 960, 175, SAMPLE.join(" "), { font: SERIF, italic: true, size: 50, anchor: "middle", color: C.cocoa }); rise(said, start + 0.2); rise(text(g, 960, 105, "Counted from this", { size: 34, anchor: "middle", color: C.muted }), start + 0.35);
  const t0 = at("chain", "string") - 0.5, words = ["the"]; let seed = 5; const rnd = () => (seed = (seed * 16807) % 2147483647) / 2147483647; rnd();
  const step = (done("chain") + 1.2 - t0) / 6;
  for (let i = 0; i < 6; i++) {
    const t = t0 + i * step, opts = Object.entries(FOLLOW[words[i]]).sort((a, b) => b[1] - a[1]), sum = opts.reduce((a, o) => a + o[1], 0); let u = rnd() * sum, pick = opts.find((o) => (u -= o[1]) < 0) || opts[0];
    const panel = group(g); rise(panel, t, { y: 14, d: 0.25 }); fade(panel, t + step - 0.12, 0, 0.1);
    text(panel, 960, 590, `after “${words[i]}”`, { size: 44, anchor: "middle", color: C.cocoa });
    opts.forEach(([w, n], k) => { const y = 680 + k * 84, hit = w === pick[0]; text(panel, 780, y + 16, w, { font: SERIF, size: 58, anchor: "end" }); const b = rect(panel, 820, y - 26, n * 110, 50, 12, C.bark); tl.to(b, { fill: hit ? C.orange : C.bark, duration: 0.12 }, t + step * 0.45); text(panel, 845 + n * 110, y + 16, String(n), { font: MONO, size: 44, color: C.cocoa }); });
    cue("tick", t + step * 0.45, 0.7); words.push(pick[0]);
  }
  const W = 218, x0 = 960 - (W * 6) / 2; words.forEach((w, i) => { const o = group(g, x0 + i * W, 400), b = group(o); rect(b, -98, -54, 196, 112, 24, i ? C.milk : C.cocoa); text(b, 0, 20, w, { font: SERIF, size: 60, anchor: "middle", color: INK }); pop(b, i ? t0 + (i - 1) * step + step * 0.55 : t0 - 0.5, { d: 0.35 }); });
  const V = [["Generative", "generative", true], ["Deep", "deep", false], ["Impressive", "impressive", false]].map(([s, w, ok], i) => { const t = at("notdeep", w) - 0.15, x = 560 + i * 400, n = text(g, x, 800, s, { font: SERIF, size: 78, anchor: "middle", color: ok ? C.glow : C.milk }); rise(n, t); (ok ? check : cross)(g, x, 690, t + 0.1, 1.7); return n; });
});

scene("across", ({ g, at, start, end, done }) => {
  const A = group(g), photo = group(A, 360, 540); rect(photo, -200, -200, 400, 400, 28, C.milk); rect(photo, -176, -176, 352, 300, 14, C.bark); const k = group(photo, 0, -10, 0.72); cat(k); pop(photo, start + 0.2, { from: 0.8 });
  const net = network(group(A, 960, 540), [5, 6, 6, 2], 460, 380), t = at("label", "deep") - 0.2; net.grow(t); net.pulse(at("label", "looks")); net.pulse(at("label", "answers") - 0.6);
  const ans = group(A, 1520, 540); rect(ans, -170, -80, 340, 168, 84, C.milk); text(ans, 0, 30, "cat", { font: SERIF, size: 92, anchor: "middle", color: INK }); pop(ans, at("label", "cat") - 0.1, { note: true });
  rise(text(A, 960, 900, "A label. Nothing new.", { font: SERIF, size: 80, anchor: "middle" }), at("label", "makes") - 0.2); cross(A, 1520, 720, at("label", "not"), 1.6); rise(text(A, 1520, 800, "Not generative", { size: 42, anchor: "middle", color: C.cocoa }), at("label", "not") + 0.1);
  const c = at("cuts") - 0.35; fade(A, c, 0, 0.3);
  const w = group(g), R = rooms(w); pop([R.ai.g, R.ml.g, R.dl.g], c + 0.35, { from: 0.92, stagger: 0.12 });
  const no = group(w, 1325, 715), ring = rect(no, -210, -110, 420, 220, 40, "none", { stroke: C.cocoa, "stroke-width": 6, "stroke-dasharray": "4 20", "stroke-linecap": "round" }), nt = text(no, 0, 18, "Generative AI?", { font: SERIF, size: 54, anchor: "middle" }); pop(no, at("cuts", "one") - 0.2);
  const x = at("cuts", "cuts") - 0.5; fade(no, x, 0, 0.3); cue("low", x); const b = band(w, x + 0.35);
  const most = rect(w, 960, BAND[1], BAND[0] + BAND[2] - 960, BAND[3], 40, C.orange, { opacity: 0 }); gsap.set(most, { opacity: 0 }); tl.to(most, { opacity: 0.55, duration: 0.5 }, at("cuts", "most")); rise(text(w, 1300, 832, "Most of it today", { size: 42, anchor: "middle" }), at("cuts", "most") + 0.1, { y: 14 }); cue("note", at("cuts", "most"));
});

scene("email", ({ g, at, start, end, done }) => {
  const mail = group(g, 400, 480), m = group(mail); rect(m, -270, -212, 540, 440, 30, "#d8c8ae"); rect(m, -270, -220, 540, 440, 30, C.milk); text(m, -226, -142, "Subject", { size: 34, color: "#7a5c45" }); const subj = text(m, -226, -76, "Free prize inside", { font: SERIF, size: 58, color: INK, weight: 500 }); [430, 390, 450, 260].forEach((W, i) => rect(m, -226, -20 + i * 50, W, 18, 9, "#d8c8ae")); rise(m, start + 0.2, { y: 60 });
  const job = text(g, 1300, 480, "One job, four ways", { font: SERIF, size: 100, anchor: "middle" }); rise(job, at("email", "same") - 0.3); fade(job, at("e1") - 0.35, 0, 0.3);
  const ids = ["e1", "e2", "e3", "e4"], T = ids.map((i) => at(i) - 0.15), names = ["A written rule", "Classic machine learning", "Deep learning", "Generative AI"];
  const panes = names.map((s, i) => { const o = group(g, 1300, 480), z = i < 3 ? T[i + 1] - 0.3 : null; const h = text(g, 1300, 175, s, { font: SERIF, size: 84, anchor: "middle", color: i === 3 ? C.glow : C.milk }); rise(h, T[i], { y: 20, d: 0.5 }); rise(o, T[i] + 0.1, { y: 30, d: 0.5 }); const w = path(g, "M690 480H800", C.orange, 7); draw(w, T[i] + 0.1, { d: 0.35 }); if (z) fade([h, o, w], z, 0, 0.22); return o; });
  // 1
  rect(panes[0], -430, -150, 860, 300, 28, C.deep, { stroke: C.bark, "stroke-width": 5 }); type(text(panes[0], -380, -30, "", { font: MONO, size: 46 }), "if subject has “free prize”", at("e1", "if") - 0.1, 1.3); type(text(panes[0], -380, 64, "", { font: MONO, size: 46, color: C.glow }), "then bin it", at("e1", "bin") - 0.2, 0.5);
  // 2
  [["Words", "words", 0.85], ["Sender", "sender", 0.35], ["Links", "links", 0.6]].forEach(([s, w, v], i) => { const r = group(panes[1], -400, -130 + i * 130); text(r, 0, 16, s, { font: SERIF, size: 64 }); rect(r, 250, -24, 540, 48, 24, C.crust); const b = rect(r, 250, -24, 48, 48, 24, C.orange); rise(r, at("e2", w) - 0.15, { y: 16 }); cue("tick", at("e2", w)); drive(at("e2", "training") + i * 0.12, 1.2, 48, 540 * v, (x) => b.setAttribute("width", x), "elastic.out(1, 0.6)"); });
  // 3
  const net = network(panes[2], [5, 7, 7, 7, 2], 760, 360); net.grow(T[2] + 0.3); net.pulse(at("e3", "goes")); net.pulse(at("e3", "training")); net.pulse(at("e3", "clues"));
  // 4
  rect(panes[3], -430, -212, 860, 440, 30, "#d8c8ae"); rect(panes[3], -430, -220, 860, 440, 30, C.milk); text(panes[3], -380, -142, "Reply", { size: 34, color: "#7a5c45" }); ["Thank you for writing, but", "I did not enter a draw.", "Please take me off the list."].forEach((l, i) => type(text(panes[3], -380, -60 + i * 82, "", { font: SERIF, size: 58, color: INK }), l, at("e4", "writes") - 0.2 + i * 0.5, 0.45)); cue("note", at("e4", "writes"));
  // Who decides? Two tokens slide from the person to the training, one at a time.
  const track = group(g, 0, 880); path(track, "M560 0H1360", C.bark, 8); text(track, 500, 16, "You decide", { size: 46, anchor: "end" }); text(track, 1420, 16, "Training decides", { size: 46 }); rise(track, T[0] + 0.3);
  const token = (s, x, W) => { const b = group(track, x, 0); rect(b, -W / 2, -42, W, 84, 42, C.orange); text(b, 0, 15, s, { size: 42, anchor: "middle", color: INK, weight: 500 }); return b; }, clues = token("Clues", 660, 170), weights = token("Weights", 870, 220);
  pop([clues, weights], at("e1", "you") - 0.2, { note: true }); const s2 = at("e2", "decides") - 0.5, s3 = at("e3", "finds") - 0.3; move(weights, s2, { x: 370 }, 0.9); cue("sweep", s2); move(clues, s3, { x: 375 }, 0.9); cue("sweep", s3);
  fade(track, T[3] - 0.2, 0, 0.3); rise(text(g, 960, 900, "It produces something new", { font: SERIF, size: 78, anchor: "middle" }), at("e4", "reply") - 0.2);
});

scene("trade", ({ g, at, start, end, done }) => {
  const A = group(g), X = [380, 780, 1180, 1580], H = [0.95, 0.62, 0.3, 0.16], D = [0.08, 0.3, 0.72, 0.95], base = 810;
  path(A, `M240 ${base}H1700`, C.bark, 7); ["Rule", "Classic ML", "Deep learning", "Generative AI"].forEach((s, i) => rise(text(A, X[i], base + 64, s, { size: 42, anchor: "middle", color: C.cocoa }), start + 0.25 + i * 0.12));
  rise(text(A, 1700, 230, "a sketch, not measurements", { size: 32, color: C.muted, anchor: "end" }), at("trade", "data"));
  const th = at("trade", "design") - 0.2, td = at("trade", "data") - 0.3, bar = (i, v, dx, f, t) => { const r = rect(A, X[i] + dx, base - 4, 110, 0, 14, f); drive(t + i * 0.16, 0.6, 0, v * 500, (h) => { r.setAttribute("y", base - 4 - h); r.setAttribute("height", h); }, "power3.out"); cue("tick", t + i * 0.16, 0.5); };
  X.forEach((_, i) => { bar(i, H[i], -120, C.cocoa, th); bar(i, D[i], 10, C.orange, td); });
  const k1 = text(A, 260, 170, "Designed by hand", { font: SERIF, size: 72, color: C.cocoa }), k2 = text(A, 1700, 170, "Data and computing", { font: SERIF, size: 72, color: C.glow, anchor: "end" }); rise(k1, th); rise(k2, td);
  const b = at("better") - 0.1; fade(A, at("better", "with") - 0.4, 0, 0.3); rise(text(A, 960, 990, "Further is not always better", { font: SERIF, size: 72, anchor: "middle" }), at("better", "further"));
  const L = group(g, 520, 470), R = group(g, 1400, 470), tl1 = at("better", "with") - 0.15; rise(L, tl1, { y: 40 });
  for (let r = 0; r < 5; r++) for (let c = 0; c < 4; c++) { const q = rect(L, -260 + c * 132, -210 + r * 84, 120, 70, 10, r ? C.crust : C.bark); pop(q, tl1 + 0.1 + (r * 4 + c) * 0.025, { d: 0.3 }); if (r) rect(L, -236 + c * 132, -182 + r * 84, 40 + ((r * 7 + c * 5) % 4) * 11, 14, 7, c === 3 ? C.orange : C.cocoa); }
  rise(text(g, 520, 810, "Small, neat data", { size: 46, anchor: "middle", color: C.cocoa }), tl1 + 0.3); rise(text(g, 520, 900, "Classic method", { font: SERIF, size: 82, anchor: "middle" }), at("better", "classic") - 0.2); cue("note", at("better", "classic"));
  const t2 = at("better", "rule") - 0.3; rise(R, t2, { y: 40 }); const sh = path(R, "M-82 -40V-120A82 82 0 0 1 82 -120V-40", C.cocoa, 30, { "stroke-linecap": "butt" }); gsap.set(sh, { y: -46 }); tl.to(sh, { y: 0, duration: 0.3, ease: "power3.in" }, at("better", "never") - 0.1); cue("tick", at("better", "never") + 0.2);
  rect(R, -150, -44, 300, 246, 34, B.edge); rect(R, -150, -52, 300, 246, 34, B.body); circle(R, 0, 54, 30, C.orange); rect(R, -12, 60, 24, 74, 10, C.orange);
  rise(text(g, 1400, 810, "Must never be broken", { size: 46, anchor: "middle", color: C.cocoa }), at("better", "must") - 0.1); rise(text(g, 1400, 900, "Write the rule", { font: SERIF, size: 82, anchor: "middle" }), at("better", "written") - 0.2); cue("note", at("better", "written"));
});

const TOKEN = {
  chess: (p) => { el(p, "path", { d: "M-34 46H34L26 26H-26ZM-20 20C-18 0 -10 -8 -10 -22H10C10 -8 18 0 20 20Z", fill: INK }); circle(p, 0, -34, 17, INK); },
  tree: (p) => { path(p, "M0 -34L-30 6M0 -34L30 6M30 6L12 40M30 6L46 40", INK, 7); [[0, -34], [-30, 6], [30, 6], [12, 40], [46, 40]].forEach(([x, y]) => circle(p, x, y, 11, INK)); },
  face: (p) => { circle(p, 0, 0, 30, INK); circle(p, -11, -6, 4.5, C.milk); circle(p, 11, -6, 4.5, C.milk); path(p, "M-12 10Q0 20 12 10", C.milk, 4); path(p, "M-46 -28V-46H-28M28 -46H46V-28M46 28V46H28M-28 46H-46V28", INK, 6); },
  image: (p) => { rect(p, -44, -36, 88, 72, 10, INK); circle(p, 20, -14, 9, C.glow); el(p, "path", { d: "M-36 28L-12 -8L8 18L18 8L36 28Z", fill: C.milk }); },
  chat: (p) => { rect(p, -42, -36, 84, 58, 20, INK); el(p, "path", { d: "M-20 16L-26 44L6 18Z", fill: INK }); [-20, 0, 20].forEach((x) => circle(p, x, -7, 5.5, C.milk)); },
};
scene("map", ({ g, at, start, end, done }) => {
  const w = group(g), cam = camera(w), R = rooms(w), b = band(w, start + 0.5, 0.8); pop([R.ai.g, R.ml.g, R.dl.g], start + 0.05, { from: 0.94, stagger: 0.08, d: 0.45 });
  dot.show(start, 0, 0.01); dot.to(start + 0.1, 960, 1120, 0.05); dot.show(start + 0.9, 1);
  const put = (kind, s, x, y, t, side) => { dot.to(t - 0.75, x, y - 84, 0.75); const o = group(w, x, y), c = group(o); circle(c, 0, 4, 62, "#d8c8ae"); circle(c, 0, 0, 62, C.milk); TOKEN[kind](group(c, 0, 0, 0.84)); pop(c, t, { note: true }); rise(side ? text(w, x + 78, y + 13, s, { size: 36 }) : text(w, x, y + 116, s, { size: 40, anchor: "middle" }), t + 0.1, { y: 12 }); return c; };
  put("chess", "Chess engine", 350, 470, at("place", "ai") - 0.1); put("tree", "Loan predictor", 760, 530, at("loan", "machine") - 0.1); put("face", "Face recogniser", 1120, 648, at("faces", "deep") - 0.2, true); put("image", "Image maker", 1036, 815, at("images", "deep") - 0.2, true);
  const t = at("bot", "sits") - 0.1; put("chat", "Chatbot", 1404, 815, t, true); dot.show(t + 0.9, 0);
  const four = at("bot", "four"); [R.ai.box, R.ml.box, R.dl.box, b.r].forEach((r, i) => { tl.to(r, { stroke: C.glow, strokeWidth: 9, duration: 0.25 }, four + i * 0.22); cue("note", four + i * 0.22, 0.7); });
  cam(end - 0.75, 1404, 815, 5, 0.75);
});

scene("parts", ({ g, at, start, end, done }) => {
  const core = group(g, 960, 500), net = network(core, [3, 5, 5, 3], 340, 250); circle(core, 0, 0, 0, C.bg); pop(core, start + 0.1, { from: 0.7 }); net.pulse(start + 0.8);
  const tag = text(g, 960, 712, "The network", { size: 44, anchor: "middle", color: C.cocoa }); rise(tag, at("around", "network") - 0.3);
  const rim = rect(g, 660, 260, 600, 500, 60, "none", { stroke: C.bark, "stroke-width": 7 }); draw(rim, at("around", "around") - 0.1, { d: 0.9 });
  const P = [["Ordinary software", 350, "ordinary"], ["Written rules", 1570, "rules"]].map(([name, x, word]) => { const t = at("around", word) - 0.15, side = x < 960 ? 1 : -1, l = path(g, `M${x + side * 230} 510H${960 - side * 300}`, C.bark, 8); draw(l, t, { d: 0.3 }); const o = group(g, x, 510), b = group(o); rect(b, -230, -112, 460, 232, 32, B.edge); rect(b, -230, -120, 460, 232, 32, B.body);
    if (side > 0) { const gear = group(b, 0, -40); for (let i = 0; i < 8; i++) rect(el(gear, "g", { transform: `rotate(${i * 45})` }), -9, -50, 18, 24, 4, C.cocoa); circle(gear, 0, 0, 36, C.cocoa); circle(gear, 0, 0, 14, B.body); tl.to(gear, { rotation: 360, duration: end - t, ease: "none", svgOrigin: "0 0" }, t); } else { type(text(b, -125, -38, "", { font: MONO, size: 38, color: C.glow }), "if … then …", t + 0.3, 0.8); }
    text(b, 0, 66, name, { size: 46, anchor: "middle" }); pop(b, t + 0.1, { from: 0.8 }); cue("tick", t + 0.2); return b; });
  net.pulse(at("ask")); const a = at("ask", "don't") - 0.1, x = text(g, 960, 935, "What is it?", { font: SERIF, size: 104, anchor: "middle", color: C.cocoa }), st = path(g, "M700 905H1220", C.orange, 9); rise(x, a); draw(st, at("ask", "product"), { d: 0.35 });
  const q = at("ask", "ask", 1) - 0.1; fade([x, st], q - 0.3, 0, 0.25); rise(text(g, 960, 935, "What does each part do?", { font: SERIF, size: 124, anchor: "middle" }), q); cue("note", q); [...P, core].forEach((b, i) => tl.to(b, { scale: 1.06, duration: 0.2, yoyo: true, repeat: 1, transformOrigin: "50% 50%" }, q + 0.5 + i * 0.18)); net.pulse(q + 1.3);
});

scene("end", (s) => endCard(s, "Rules vs Learning", s.at("next", "why")));
