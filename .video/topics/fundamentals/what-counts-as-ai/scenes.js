/* What Counts as AI. The picture: a border drawn around machines, which moves every time the definition does. */
const MACHINES = [["Calculator", calculator], ["Thermostat", thermostat], ["Route planner", routePlanner], ["Spam filter", spamFilter]];
const SLOT = [330, 750, 1170, 1590];

/** A rounded border whose left edge can slide, so it takes in more or fewer machines. */
function border(p, left, { top = 385, bottom = 880, right = 1800, color = C.orange, dash } = {}) {
  const r = rect(p, left, top, right - left, bottom - top, 56, "none", { stroke: color, "stroke-width": 7, ...(dash ? { "stroke-dasharray": dash } : {}) });
  const set = (x) => { r.setAttribute("x", x); r.setAttribute("width", right - x); };
  return { r, slide(t, a, b, d = 0.75) { drive(t, d, a, b, set, "back.inOut(1.2)"); cue("sweep", t, 0.8); } };
}
const edgeOf = (i) => SLOT[i] - 205;

scene("lineup", ({ g, at, end, done }) => {
  const shelf = path(g, "M130 770H1790", C.crust, 6); draw(shelf, 0.1, { d: 1.2 });
  const made = MACHINES.map(([name, make], i) => {
    const t = at("four", ["calculator", "thermostat", "route", "spam"][i]) - 0.15, m = group(g, SLOT[i], 614), parts = make(m);
    rise(m, t, { y: 70, d: 0.8 }); rise(text(g, SLOT[i], 842, name, { size: 42, anchor: "middle", color: C.cocoa }), t + 0.25); cue("tick", t + 0.3);
    return { m, parts, t };
  });
  made[0].parts.sum(made[0].t + 0.7); made[1].parts.warm(made[1].t + 0.7); made[2].parts.go(made[2].t + 0.6); made[3].parts.sort(made[3].t + 0.6);

  SLOT.forEach((x, i) => float(made[i].m, made[i].t + 1, end, { y: -5, period: 3.4 + i * 0.3 }));
  const ask = at("which", "which"), q = text(g, 960, 235, "Which of these is AI?", { font: SERIF, size: 118, anchor: "middle" });
  rise(q, ask, { y: 50 });
  dot.to(ask, 330, 345, 1.1);
  // The dot considers each machine in turn while the viewer chooses.
  const think = at("pick", "pick");
  SLOT.slice(1).forEach((x, i) => { dot.to(think + 0.5 + i * 0.85, x, 345, 0.6); cue("tick", think + 1.0 + i * 0.85, 0.6); });
  made[0].parts.sum(think + 0.3); made[1].parts.warm(think + 1, 21, 17); made[3].parts.sort(think + 2.2, 0.6);

  // Four answers: one border, sliding further out each time.
  const t4 = at("strange", "four", 0), gap = (end - 0.5 - t4) / 4;
  fade(q, t4 - 0.9, 0, 0.4);
  const b = border(g, edgeOf(3)); draw(b.r, t4 - 0.5, { d: 0.7 }); dot.to(t4 - 0.7, edgeOf(3), 345, 0.6); dot.show(t4 - 0.2, 0);
  ["Only what learns", "Anything that feels clever", "Anything with a goal", "Anything that computes"].forEach((s, i) => {
    const u = t4 + i * gap, a = group(g, 960, 0), n = text(a, 0, 185, `Answer ${i + 1}`, { size: 38, anchor: "middle", color: C.glow, font: MONO }), w = text(a, 0, 285, s, { font: SERIF, size: 96, anchor: "middle" });
    rise([n, w], u, { d: 0.45, y: 24 }); if (i < 3) fade(a, u + gap - 0.25, 0, 0.22);
    if (i) b.slide(u - 0.1, edgeOf(4 - i), edgeOf(3 - i), 0.65);
    made.forEach(({ m }, k) => tl.to(m, { opacity: k >= 3 - i ? 1 : 0.35, duration: 0.3 }, u));
  });
});

scene("proposal", ({ g, at, start, end }) => {
  const sheet = group(g, 500, 560), p = group(sheet, 0, 0);
  rect(p, -318, -418, 660, 860, 10, C.deep, { opacity: 0.6 }); rect(p, -330, -430, 660, 860, 10, C.milk);
  const ink = { font: SERIF, color: "#2e1b10", size: 56, weight: 500 };
  const mark = rect(p, -270, 10, 0, 74, 6, C.glow);
  ["A Proposal for the", "Dartmouth Summer", "Research Project on"].forEach((s, i) => text(p, -262, -250 + i * 74, s, ink));
  text(p, -262, -28, "", ink); const key = text(p, -262, 64, "Artificial Intelligence", { ...ink, weight: 700 });
  for (let i = 0; i < 6; i++) rect(p, -262, 165 + i * 38, [520, 486, 510, 530, 470, 300][i], 12, 6, "#d8c8ae");
  gsap.set(p, { y: 900, rotation: 6 }); tl.to(p, { y: 0, rotation: -3, duration: 1.2, ease: "power3.out" }, start + 0.05); cue("sweep", start + 0.1); float(sheet.parentNode.firstChild, start + 1.3, end, { y: 9, period: 5 });
  const hit = at("word", "itself") - 0.15;
  drive(hit, 0.8, 0, 570, (w) => mark.setAttribute("width", w)); cue("note", hit + 0.3);
  dot.to(start, 240, 640, 0.9); dot.show(start, 1); dot.to(hit, 795, 592, 0.85); dot.show(hit + 0.9, 0);

  const year = text(g, 980, 330, "1955", { font: SERIF, size: 250 }); rise(year, at("word", "1955") - 0.1, { y: 60 });
  const where = text(g, 990, 410, "Dartmouth College, a plan for the next summer", { size: 36, color: C.cocoa }); rise(where, at("word", "dartmouth") - 0.1);

  const goals = [["Use language", "language"], ["Form concepts", "form"], ["Solve problems reserved for humans", "solve"], ["Improve themselves", "improve"]].map(([s, w], i) => {
    const r = group(g, 1002, 530 + i * 92); circle(r, 0, -14, 11, "none", { stroke: C.glow, "stroke-width": 5 }); text(r, 40, 0, s, { size: 43 });
    rise(r, at("ambitions", w) - 0.1); cue("tick", at("ambitions", w)); return r;
  });
  // A border that cannot close: it is drawn, breaks into pieces and drifts away.
  const t = at("border", "ambitions") - 0.3;
  const bits = ["M950 630V510Q950 460 1000 460H1290", "M1420 460H1810Q1860 460 1860 510V610", "M1860 710V820Q1860 870 1810 870H1580", "M1440 870H1000Q950 870 950 820V750"].map((d) => path(g, d, C.orange, 6));
  draw(bits, t, { d: 0.8, stagger: 0.12 });
  const no = at("border", "not");
  bits.forEach((b, i) => move(b, no, { x: [-40, 50, 60, -50][i], y: [-40, -50, 50, 45][i], opacity: 0 }, 1.1, "power2.in"));
  rise(text(g, 980, 985, "Ambitions. Not a border.", { font: SERIF, size: 76, color: C.glow }), no - 0.1); cue("low", no);
});

scene("frontier", ({ g, at, start, end, done }) => {
  const land = rect(g, 0, 250, 420, 560, 0, C.oat), line = group(g), wall = path(line, "M0 215V845", C.orange, 9);
  const knob = circle(line, 0, 215, 20, C.orange);
  const set = (x) => { line.setAttribute("transform", `translate(${x} 0)`); land.setAttribute("width", x); };
  set(420);
  const names = [text(g, 90, 180, "Just software", { font: SERIF, size: 60, color: C.cocoa }), text(g, 1830, 180, "AI", { font: SERIF, size: 110, anchor: "end" })]; rise(names, start + 0.3);
  draw(wall, start + 0.2, { d: 0.8 }); pop(knob, start + 0.2);
  const card = (x, label) => { const c = group(g, x, 530), body = rect(c, -165, -150, 330, 300, 26, C.crust); const l = text(c, 0, 205, label, { size: 38, anchor: "middle", color: C.cocoa }); return { c, body, l }; };
  const postal = card(700, "Reading postal codes"), route = card(1130, "Planning a route"), next = card(1600, "Still hard");
  rect(postal.c, -135, -75, 270, 130, 10, C.milk); const code = text(postal.c, 0, 17, "90210", { font: SERIF, italic: true, size: 86, anchor: "middle", color: "#2e1b10" });
  const scan = path(postal.c, "M-135 -95V75", C.orange, 7), mapG = group(route.c, 0, 0, 0.82), planner = routePlanner(mapG, false);
  const q = text(next.c, 0, 58, "?", { font: SERIF, size: 190, anchor: "middle", color: C.glow });
  rise([postal.c, route.c, next.c], start + 0.35, { stagger: 0.15, y: 50 });
  const t1 = at("postal", "reading"); gsap.set(scan, { opacity: 0 }); tl.to(scan, { opacity: 1, duration: 0.1 }, t1); move(scan, t1, { x: 270 }, 1.2, "power1.inOut"); fade(scan, t1 + 1.2, 0, 0.2);
  planner.go(at("postal", "planning") + 0.1);
  let x = 420;
  const slide = (t, to, who) => { drive(t, 0.9, x, to, set, "power3.inOut"); cue("sweep", t); if (who) { fade(who.c, t + 0.35, 0.42, 0.6); } x = to; };
  slide(start + 1.1, 480); // the first uneasy shift, before anything is named
  slide(at("postal", "worked") - 0.2, 912, postal); slide(at("postal", "every") - 0.1, 1362, route);
  const title = at("effect", "effect") - 0.25;
  rise(text(g, 960, 965, "The AI effect", { font: SERIF, size: 112, anchor: "middle" }), title, { y: 50 }); cue("note", title);
  tl.to(next.c, { scale: 1.1, duration: 0.5, ease: "back.out(2)" }, at("effect", "hard") - 0.3);
  float(q, start + 1.2, end, { y: 10 });
});

const GX = 640, GY = 250, CW = 560, CH = 325;
scene("grid", ({ g, at, start, end, done }) => {
  const cells = [0, 1, 2, 3].map((i) => rect(g, GX + (i % 2) * CW + 8, GY + (i >> 1) * CH + 8, CW - 16, CH - 16, 24, C.oat));
  gsap.set(cells, { opacity: 0 });
  const t1 = at("axis1", "first"), t2 = at("axis2", "second");
  const mid = path(g, `M${GX} ${GY + CH}H${GX + 2 * CW}`, C.orange, 6), cut = path(g, `M${GX + CW} ${GY}V${GY + 2 * CH}`, C.orange, 6);
  const big = text(g, 960, 150, "Two questions", { font: SERIF, size: 96, anchor: "middle" }); rise(big, start + 0.3);
  fade(big, t2 + 0.2, 0, 0.4);
  dot.to(start - 0.1, 960, 560, 0.01); dot.show(start + 0.3, 1); dot.to(t1 - 1.1, GX, GY + CH, 0.7); dot.to(t1 - 0.3, GX + 2 * CW, GY + CH, 2.3); dot.to(t2 - 1.1, GX + CW, GY, 0.9); dot.to(t2 - 0.1, GX + CW, GY + 2 * CH, 2.3); dot.show(t2 + 2.3, 0);
  draw(mid, t1 - 0.4, { d: 2.4 }); draw(cut, t2 - 0.2, { d: 2.4 }); cue("sweep", t1); cue("sweep", t2);
  rise(text(g, 590, GY + CH / 2 + 14, "How it thinks", { font: SERIF, size: 58, anchor: "end" }), at("axis1", "thinks") - 0.2);
  rise(text(g, 590, GY + CH * 1.5 + 14, "What it does", { font: SERIF, size: 58, anchor: "end" }), at("axis1", "does") - 0.2);
  rise(text(g, GX + CW / 2, 205, "Against a human", { font: SERIF, size: 58, anchor: "middle" }), Math.max(at("axis2", "human") - 0.2, t2 + 0.6));
  rise(text(g, GX + CW * 1.5, 205, "Against an ideal", { font: SERIF, size: 58, anchor: "middle" }), at("axis2", "ideal") - 0.2);

  const order = [[0, "Think like a person", at("boxes", "think", 0)], [1, "Think by correct rules", at("boxes", "think", 1)], [2, "Act like a person", at("boxes", "act", 0)], [3, "Act to reach a goal", at("boxes", "act", 1)]];
  const names = order.map(([i, s, t]) => { const n = text(g, GX + (i % 2) * CW + CW / 2, GY + (i >> 1) * CH + 72, s, { size: 42, anchor: "middle" }); rise(n, t - 0.1, { y: 20 }); tl.to(cells[i], { opacity: 1, duration: 0.5 }, t - 0.1); cue("tick", t); return n; });

  // The same machine visits all four boxes.
  const where = [0, 1, 2, 3].map((i) => [GX + (i % 2) * CW + CW / 2 - 90, GY + (i >> 1) * CH + 200]);
  const go = group(g), m = group(go, 0, 0, 0.56), planner = routePlanner(m);
  gsap.set(go, { x: 320, y: 880, opacity: 0 }); tl.to(go, { opacity: 1, y: 850, duration: 0.6, ease: "power3.out" }, at("drop", "drop") - 0.1); planner.go(at("drop", "route") - 0.1, 0.9);
  const visit = [at("drop", "does", 0), at("drop", "does", 1), at("drop", "could"), at("drop", "does", 2)], said = [at("drop", "no", 0), at("drop", "no", 1), at("drop", "no", 2), at("drop", "yes")];
  visit.forEach((t, i) => { tl.to(go, { x: where[i][0], duration: 0.75, ease: "power2.inOut" }, t - 0.15); tl.to(go, { y: where[i][1], duration: 0.75, ease: "power3.inOut" }, t - 0.15); });
  said.forEach((t, i) => (i < 3 ? cross(g, where[i][0] + 190, where[i][1], t, 1.5) : check(g, where[i][0] + 190, where[i][1], t, 1.7)));
  tl.to(cells[3], { fill: "#4a2410", stroke: C.orange, strokeWidth: 6, duration: 0.5 }, said[3]);
  tl.to([cells[0], cells[1], cells[2], names[0], names[1], names[2]], { opacity: 0.45, duration: 0.5 }, at("same", "three"));
  const a = text(g, 940, 995, "Same machine.", { font: SERIF, size: 78, anchor: "end" }), b = text(g, 980, 995, "Different definition.", { font: SERIF, size: 78, color: C.glow });
  rise(a, at("same", "machine") - 0.2); rise(b, at("same", "only") - 0.1); cue("note", at("same", "only"));
});

scene("turing", ({ g, at, start, end, done }) => {
  const head = text(g, 960, 150, "The imitation game", { font: SERIF, size: 104, anchor: "middle" }), year = text(g, 960, 215, "Alan Turing, 1950", { size: 40, anchor: "middle", color: C.cocoa });
  rise(head, at("turing", "1950") - 0.1); rise(year, at("turing", "1950") + 0.1);
  const box = group(g, 960, 540); rect(box, -400, -190, 800, 380, 30, "#4a2410", { stroke: C.orange, "stroke-width": 7 }); text(box, 0, 26, "Act like a person", { font: SERIF, size: 92, anchor: "middle" });
  pop(box, start + 0.15, { from: 0.75 }); tl.to(box, { scale: 0.6, opacity: 0, y: -380, duration: 0.55, ease: "power2.in" }, at("turing", "1950") - 0.4);
  const seats = [430, 1490].map((x) => { const s = group(g, x, 470); rect(s, -190, -180, 380, 360, 30, C.oat, { stroke: C.crust, "stroke-width": 6 }); return s; });
  const judge = group(g, 960, 860); person(judge, C.milk); rect(judge, -190, 78, 380, 22, 10, C.bark); const tag = text(judge, 0, 160, "Judge", { size: 40, anchor: "middle", color: C.cocoa });
  const t = at("game", "judge"); rise(judge, t - 0.3, { y: 60 }); rise(seats, at("turing", "game") - 0.1, { stagger: 0.2, y: 50 });
  const wires = ["M840 850C640 850 430 800 430 668", "M1080 850C1280 850 1490 800 1490 668"].map((d) => path(g, d, C.bark, 6)); draw(wires, at("game", "types") + 0.1, { stagger: 0.1 });
  const who = [group(seats[0], 0, 40, 1.15), group(seats[1], 0, 40, 1.15)]; person(who[0]); robot(who[1]);
  pop(who[0], at("game", "person") - 0.1, { note: true }); pop(who[1], at("game", "machine") - 0.1, { note: true });
  // Messages go round while the faces are hidden behind shutters.
  const shut = at("game", "can't") - 0.3;
  const doors = seats.map((s) => { const d = rect(s, -178, -168, 356, 336, 22, C.crust), q = text(s, 0, 62, "?", { font: SERIF, size: 210, anchor: "middle", color: C.glow }); gsap.set(d, { scaleY: 0, transformOrigin: "50% 0%" }); tl.to(d, { scaleY: 1, duration: 0.55, ease: "power3.inOut" }, shut); pop(q, shut + 0.45); return q; }); cue("sweep", shut);
  const spot = [[840, 850], [430, 690], [1080, 850], [1490, 690]];
  dot.show(shut - 1.4, 1); dot.to(shut - 1.5, 840, 850, 0.01);
  [[0.9, 430, 690], [1.9, 840, 850], [2.7, 1080, 850], [3.5, 1490, 690], [4.5, 1080, 850]].forEach(([d, x, y]) => { dot.to(shut + d - 0.9, x, y, 0.75); cue("tick", shut + d - 0.2, 0.6); });
  rise([text(g, 960, 470, "Which one", { font: SERIF, size: 84, anchor: "middle" }), text(g, 960, 562, "is the person?", { font: SERIF, size: 84, anchor: "middle" })], shut + 0.5);
  const c = at("game", "credit");
  tl.to([who[0], who[1]], { opacity: 0, duration: 0.1 }, shut + 0.6);
  seats.forEach((s) => tl.to(s.firstChild, { stroke: C.orange, duration: 0.6 }, c)); cue("note", c);
  rise(text(g, 430, 262, "Thinking?", { size: 42, anchor: "middle", color: C.glow }), c); rise(text(g, 1490, 262, "Thinking?", { size: 42, anchor: "middle", color: C.glow }), c + 0.1);
  dot.show(end - 0.4, 0);
});

scene("score", ({ g, at, start, end }) => {
  const t = at("study", "73") - 0.35, dots = [], x0 = 260, y0 = 215;
  for (let i = 0; i < 100; i++) dots.push(circle(g, x0 + (i % 10) * 72, y0 + Math.floor(i / 10) * 72, 24, C.crust));
  pop(dots, start + 0.2, { d: 0.35, stagger: 0.008 });
  // Fill from the bottom, as if a level were rising.
  const lit = dots.slice().reverse().slice(0, 73); tl.to(lit, { fill: C.orange, duration: 0.2, stagger: 1.5 / 73 }, t); cue("sweep", t); cue("note", t + 1.5);
  rise(text(g, 1100, 262, "2025 study", { font: MONO, size: 40, color: C.glow }), at("study", "2025") - 0.1);
  // The model gets its instruction before the number arrives.
  const bot = group(g, 1400, 500, 1.7), face = group(bot); robot(face, C.cocoa); pop(face, at("study", "model") - 0.2, { note: true });
  const tag = group(g, 1400, 735), told = group(tag); rect(told, -260, -50, 520, 92, 46, C.milk); text(told, 0, 14, "Told to play a person", { size: 44, anchor: "middle", color: "#2e1b10" }); pop(told, at("study", "told") - 0.1); cue("tick", at("study", "told"));
  fade([face, told], t - 0.35, 0, 0.3);
  const n = text(g, 1085, 530, "0%", { font: SERIF, size: 290 }); gsap.set(n, { opacity: 0 }); tl.to(n, { opacity: 1, duration: 0.2 }, t);
  drive(t, 1.5, 0, 73, (v) => { n.textContent = `${Math.round(v)}%`; }, "none");
  rise([text(g, 1100, 620, "of the time, the machine", { size: 48 }), text(g, 1100, 682, "was judged to be the human", { size: 48 })], t + 0.5);
  const src = [text(g, 1100, 800, "GPT-4.5 playing a persona, five-minute chats", { size: 32, color: C.muted }), text(g, 1100, 846, "Jones and Bergen, 2025", { size: 32, color: C.muted })]; rise(src, at("study", "more"));
  const no = at("settled", "not") - 0.15; tl.to(dots, { opacity: 0.25, duration: 0.5 }, no); tl.to(n, { opacity: 0.3, duration: 0.5 }, no);
  rise(text(g, 1100, 985, "Not quite.", { font: SERIF, size: 110, color: C.glow }), no, { y: 50 }); cue("low", no);
});

scene("eliza", ({ g, at, start, end, done }) => {
  const w = group(g, 960, 500); rect(w, -720, -330, 1440, 660, 30, C.deep, { stroke: C.crust, "stroke-width": 6 }); rect(w, -717, -327, 1434, 80, 27, C.crust);
  text(w, -670, -274, "ELIZA", { font: MONO, size: 38, color: C.glow }); text(w, 670, -274, "1966", { font: MONO, size: 38, color: C.cocoa, anchor: "end" });
  rise(w, start + 0.1, { y: 60 });
  const S = 62, CWD = S * 0.6, X = -650, mono = { font: MONO, size: S }, type = (e, str, t, d) => { e.textContent = ""; drive(t, d, 0, str.length, (v) => { e.textContent = str.slice(0, Math.round(v)); }, "none"); };
  const t = at("eliza", "eliza") - 0.1, turn = at("eliza", "turned") - 0.1;
  const you = text(w, X, -130, "", { ...mono, color: C.cocoa }); type(you, "> I am unhappy", t, 0.9);
  const reply = text(w, X, 0, "", mono); type(reply, "Why do you say you are", turn, 1.2);
  // The user's own word is lifted out and handed back.
  const from = X + 7 * CWD, to = X + 23 * CWD, word = text(w, from, -130, "unhappy", { ...mono, color: C.glow }); gsap.set(word, { opacity: 0 });
  tl.to(word, { opacity: 1, duration: 0.25 }, turn); tl.to(word, { x: to - from, duration: 0.9, ease: "power2.inOut" }, turn + 0.9); tl.to(word, { y: 130, duration: 0.9, ease: "power2.inOut" }, turn + 0.9); cue("note", turn + 1.8);
  const mark = text(w, to + 7 * CWD, 0, "?", mono); pop(mark, turn + 1.8);
  const none = at("eliza", "model") - 0.3; rise(text(g, 960, 935, "No model of anything. Just a mirror.", { font: SERIF, size: 72, anchor: "middle" }), none);
  // Longer and longer confessions.
  const c = at("eliza", "still") - 0.1; [420, 680, 960].forEach((len, i) => { const b = rect(w, X, 75 + i * 76, 0, 40, 12, i % 2 ? C.cocoa : C.bark); drive(c + i * 0.55, 0.6, 0, len, (v) => b.setAttribute("width", v)); cue("tick", c + i * 0.55, 0.6); });
});

/** Symbols the person inside cannot read: simple characters drawn as strokes. */
const SIGNS = ["M0 -34V38 M-28 -18H28V12H-28Z", "M0 -32C-2 0 -16 24 -32 36 M-2 -6C6 14 18 28 32 36", "M-32 -8H32 M0 -36C-2 2 -16 26 -32 38 M2 -4C8 16 20 30 32 38", "M0 -34V32 M-30 -10V32H30V-10"];
scene("room", ({ g, at, start, end, done }) => {
  const room = group(g, 960, 520); rect(room, -430, -330, 860, 660, 20, C.oat, { stroke: C.bark, "stroke-width": 14 });
  for (const x of [-430, 430]) rect(room, x - 16, -50, 32, 100, 8, C.orange);
  rise(room, start + 0.1, { y: 40 });
  const man = group(room, 0, 60, 1.35); person(man); rect(room, -250, 184, 500, 24, 10, C.bark);
  const book = group(room, 0, 150); el(book, "path", { d: "M0 20C-40 -6 -90 -6 -130 8V-62C-90 -76 -40 -76 0 -50C40 -76 90 -76 130 -62V8C90 -6 40 -6 0 20Z", fill: C.milk, stroke: C.muted, "stroke-width": 5 }); path(book, "M0 -50V20", C.muted, 5);
  [-1, 1].forEach((s) => [0, 1].forEach((i) => path(book, `M${s * 30} ${-34 + i * 20}L${s * 104} ${-46 + i * 20}`, C.cocoa, 6)));
  rise(man, at("room", "someone") - 0.2); pop(book, at("room", "rule") - 0.2); cue("tick", at("room", "rule"));
  const slip = (sign, warm) => { const s = group(g); rect(s, -58, -62, 116, 124, 12, warm ? C.glow : C.milk); path(s, SIGNS[sign], "#2e1b10", 8); gsap.set(s, { opacity: 0, x: 160, y: 520 }); return s; };
  const enter = (s, t) => { tl.to(s, { opacity: 1, duration: 0.2 }, t); tl.to(s, { x: 800, duration: 1.1, ease: "power2.inOut" }, t); tl.to(s, { scale: 0.5, opacity: 0, y: 600, duration: 0.3, transformOrigin: "50% 50%" }, t + 1.05); cue("tick", t + 0.5); };
  const leave = (s, t) => { gsap.set(s, { x: 1120, y: 600, scale: 0.5, transformOrigin: "50% 50%" }); tl.to(s, { opacity: 1, scale: 1, y: 520, duration: 0.3 }, t); tl.to(s, { x: 1770, duration: 1.1, ease: "power2.inOut" }, t + 0.15); cue("tick", t + 0.6); fade(s, t + 1.6, 0, 0.5); };
  const tin = at("room", "symbols", 0) - 0.2, tout = at("room", "symbols", 1) - 0.2;
  enter(slip(0), tin); enter(slip(1), tin + 0.8); leave(slip(2, true), tout); leave(slip(3, true), tout + 0.8);
  [0, 1, 2].forEach((i) => tl.to(book, { scaleX: 0.93, duration: 0.16, yoyo: true, repeat: 1, transformOrigin: "50% 50%" }, at("room", "follow") + i * 0.36));

  // From outside, a wall comes down and only the slots are left.
  const out = at("inside", "from") - 0.1, ins = at("inside", "inside") - 0.15, wall = rect(room, -423, -323, 846, 646, 14, C.crust), says = text(room, 0, 30, "Fluent", { font: SERIF, size: 130, anchor: "middle" });
  gsap.set(wall, { scaleY: 0, transformOrigin: "50% 0%" }); tl.to(wall, { scaleY: 1, duration: 0.6, ease: "power3.inOut" }, out); cue("sweep", out); pop(says, out + 0.6);
  enter(slip(3), out + 0.2); leave(slip(1, true), out + 1.0);
  fade(says, ins - 0.1, 0, 0.2); tl.to(wall, { scaleY: 0, duration: 0.6, ease: "power3.inOut" }, ins); cue("sweep", ins);
  const q = text(room, 0, -150, "?", { font: SERIF, size: 150, anchor: "middle", color: C.glow }); pop(q, at("inside", "nothing") - 0.2);
  const a = at("inside", "philosophers") - 0.1; rise(text(g, 920, 985, "The person doesn’t understand.", { font: SERIF, size: 58, anchor: "end" }), a); rise(text(g, 1000, 985, "But does the whole room?", { font: SERIF, size: 58, color: C.glow }), a + 1.0);
});

scene("plane", ({ g, at, start, end, done }) => {
  const t = at("plane", "nobody") - 0.3;
  const clouds = [[300, 300, 1], [1500, 220, 1.3], [1050, 760, 1.1], [180, 820, 0.8]].map(([x, y, s], i) => { const c = group(g, x, y, s); rect(c, -150, 0, 300, 50, 25, C.oat); rect(c, -80, -38, 170, 70, 35, C.oat); tl.to(c, { x: -160 - i * 40, duration: end - start, ease: "none" }, start); return c; });
  rise(text(g, 960, 170, "Was looking human ever the goal?", { font: SERIF, size: 92, anchor: "middle" }), at("plane", "looking") - 0.2);
  // A bird, its wings beating, and an aeroplane that looks nothing like it.
  const bird = group(g, 0, 0), b = group(bird, 0, 0, 1.15), wing = (d) => { const w = el(b, "path", { d, fill: C.cocoa }); tl.to(w, { scaleY: -0.55, duration: 0.24, ease: "sine.inOut", yoyo: true, repeat: Math.floor((end - start) / 0.24), svgOrigin: "0 0" }, start); return w; };
  wing("M-18 0C-70 -96 -120 -120 -176 -120C-136 -70 -96 -20 30 10Z"); el(b, "path", { d: "M-130 26L-60 -2C-10 -24 62 -24 92 -4L128 4L92 16C50 34 -30 34 -60 16Z", fill: C.milk }); circle(b, 76, -2, 5, C.bg); wing("M24 0C-20 -110 -50 -150 -100 -170C-84 -96 -50 -30 -10 14Z");
  gsap.set(bird, { x: -250, y: 400 }); tl.to(bird, { x: 1480, duration: end - start, ease: "sine.out" }, start); tl.to(bird, { y: 360, duration: (end - start) / 4, ease: "sine.inOut", yoyo: true, repeat: 3 }, start);
  const plane = group(g, 0, 0), p = group(plane, 0, 0, 1.5);
  el(p, "path", { d: "M-60 -18L-150 -150H-104L40 -18Z", fill: C.bark }); el(p, "path", { d: "M-250 -20L-292 -112H-250L-196 -28Z", fill: C.orange });
  el(p, "path", { d: "M-268 -18C-230 -34 -180 -36 120 -36C190 -36 246 -14 262 6C240 28 180 34 110 34H-120C-190 34 -240 14 -268 -18Z", fill: C.milk });
  for (let i = 0; i < 8; i++) rect(p, -110 + i * 34, -14, 17, 20, 7, C.bark); el(p, "path", { d: "M178 -24C214 -18 236 -8 244 0H186Z", fill: C.bark });
  el(p, "path", { d: "M-30 8H70L-60 150H-116Z", fill: C.cocoa });
  gsap.set(plane, { x: -520, y: 690, rotation: -3 }); tl.to(plane, { x: 1100, y: 620, duration: end - t, ease: "power2.out" }, t); cue("sweep", t, 1.2);
  rise(text(g, 960, 985, "Judge it by whether it flies.", { font: SERIF, size: 76, anchor: "middle", color: C.glow }), at("plane", "mistake"));
});

const LAMPS = [[0.5, 0, 0], [1, 1, 0], [1, 1, 0], [1, 1, 1]];
scene("tests", ({ g, at, start, end, done }) => {
  const title = text(g, 960, 560, "Three tests", { font: SERIF, size: 190, anchor: "middle" }); rise(title, at("three", "three") - 0.3, { y: 60 }); cue("note", at("three", "three"));
  const lead = text(g, 960, 370, "A definition you can use", { font: SERIF, size: 72, anchor: "middle", color: C.cocoa }); rise(lead, start + 0.3);
  const t0 = at("tests") - 0.4; fade([title, lead], t0, 0, 0.35);
  // The four candidates wait on the left while the tests are read out.
  const queue = MACHINES.map(([, make], i) => { const q = group(g, 310 + (i % 2) * 320, 390 + (i >> 1) * 330); make(group(q, 0, 0, 0.85)); return q; });
  rise(queue, t0 + 0.35, { stagger: 0.12 }); tl.to(queue, { opacity: 0, x: -120, duration: 0.35, ease: "power2.in" }, at("calc") - 0.8);
  const Y = [330, 560, 790], rows = ["Takes in information", "Chooses toward a goal", "Improves from experience"].map((s, i) => {
    const r = group(g, 960, Y[i]), ring = circle(r, 0, 0, 52, C.oat, { stroke: C.bark, "stroke-width": 7 }), lamp = circle(r, 0, 0, 40, C.orange); gsap.set(lamp, { opacity: 0, scale: 0.3, transformOrigin: "50% 50%" });
    text(r, 92, 4, s, { font: SERIF, size: 70 }); rise(r, [at("tests", "take"), at("tests", "choose"), at("tests", "improve")][i] - 0.15); cue("tick", [at("tests", "take"), at("tests", "choose"), at("tests", "improve")][i]); return { r, lamp, ring };
  });
  const plinth = path(g, "M170 800H770", C.crust, 7); draw(plinth, at("calc") - 0.5, { d: 0.6 });
  // Words that carry each answer, so a lamp lights exactly when the reason is spoken.
  const beats = [
    ["calc", ["only the sum you type", "sum"], ["it just computes", "choose"], ["the same forever", "learn"]],
    ["thermo", ["the room’s temperature", "temperature"], ["holds a target", "target"], ["never gets better", "never"]],
    ["route", ["a start and a destination", "destination"], ["the shortest way", "shortest"], ["the map is fixed", "two"]],
    ["spam", ["reads your email", "email"], ["keeps the junk out", "junk"], ["learns from every report", "learns"]],
  ];
  beats.forEach(([line, ...notes], k) => {
    const a = at(line) - 0.45, z = k < 3 ? at(beats[k + 1][0]) - 0.55 : end - 0.05, hero = group(g, 470, 540), m = group(hero, 0, 0, 1.62), parts = MACHINES[k][1](m);
    gsap.set(hero, { opacity: 0, x: -260 }); tl.to(hero, { opacity: 1, x: 0, duration: 0.7, ease: "power3.out" }, a); cue("sweep", a, 0.7);
    const name = text(g, 470, 895, MACHINES[k][0], { font: SERIF, size: 66, anchor: "middle" }); rise(name, a + 0.15);
    if (k === 0) parts.sum(a + 0.8); if (k === 1) parts.warm(a + 0.9); if (k === 2) parts.go(a + 0.9); if (k === 3) parts.sort(a + 0.8, 0.7);
    notes.forEach(([s, w], i) => {
      const t = at(line, w) - 0.1, v = LAMPS[k][i], why = text(rows[i].r, 94, 62, s, { size: 38, color: v ? C.glow : C.muted }); rise(why, t, { y: 14, d: 0.45 });
      if (v) { tl.to(rows[i].lamp, { opacity: v === 1 ? 1 : 0.35, scale: 1, duration: 0.45, ease: "back.out(2)" }, t); cue("note", t); } else { cue("low", t, 0.8); tl.to(rows[i].ring, { scale: 0.88, duration: 0.12, yoyo: true, repeat: 1, transformOrigin: "50% 50%" }, t); }
      if (k < 3) fade(why, z, 0, 0.25); if (v && k < 3) tl.to(rows[i].lamp, { opacity: 0, scale: 0.3, duration: 0.3 }, z);
    });
    if (k < 3) { tl.to(hero, { opacity: 0, x: -200, duration: 0.35, ease: "power2.in" }, z); fade(name, z, 0, 0.25); }
  });
});

scene("verdict", ({ g, at, start, end, done }) => {
  path(g, "M130 740H1790", C.crust, 6);
  const made = MACHINES.map(([name, make], i) => {
    const m = group(g, SLOT[i], 584), parts = make(m); rise(m, start + 0.1 + i * 0.1, { y: 40, d: 0.6 }); rise(text(g, SLOT[i], 806, name, { size: 42, anchor: "middle", color: C.cocoa }), start + 0.2 + i * 0.1);
    LAMPS[i].forEach((v, k) => { const x = SLOT[i] - 50 + k * 50; circle(g, x, 850, 17, C.oat, { stroke: C.bark, "stroke-width": 4 }); if (v) circle(g, x, 850, 14, C.orange, { opacity: v === 1 ? 1 : 0.35 }); });
    return { m, parts };
  });
  const box = { top: 360, bottom: 905 };
  rise(text(g, 130, 190, "So which ones are AI?", { font: SERIF, size: 100 }), at("verdict", "which") - 0.2);
  const t1 = at("verdict", "spam") - 0.3, b1 = border(g, edgeOf(3), box); draw(b1.r, t1, { d: 0.9 }); cue("note", t1 + 0.6); made[3].parts.sort(t1 + 0.6, 0.6);
  rise(text(g, 1810, 306, "Must learn", { size: 42, anchor: "end", color: C.glow }), t1 + 0.4);
  const t2 = at("verdict", "thermostat") - 0.2, b2 = border(g, edgeOf(3) - 22, { ...box, top: 338, bottom: 927, right: 1822, color: C.cocoa, dash: "4 22" }); b2.r.setAttribute("stroke-linecap", "round");
  gsap.set(b2.r, { opacity: 0 }); tl.to(b2.r, { opacity: 1, duration: 0.3 }, t2); b2.slide(t2, edgeOf(3) - 22, edgeOf(1) - 22, 1.2);
  rise(text(g, edgeOf(1) - 10, 306, "A goal is enough", { size: 42 }), at("verdict", "goal") - 0.2); cue("note", at("verdict", "goal"));
  made[1].parts.warm(t2 + 0.5); made[2].parts.go(t2 + 0.9);
  tl.to(made[0].m, { opacity: 0.35, duration: 0.5 }, at("verdict", "calculator")); cue("low", at("verdict", "outside"));
});

scene("close", ({ g, at, start, end, done }) => {
  const talk = (x, s, side) => { const b = group(g, x, 330); rect(b, -260, -110, 520, 190, 44, side < 0 ? C.crust : C.milk); el(b, "path", { d: `M${side * 120} 70L${side * 190} 150L${side * 30} 78Z`, fill: side < 0 ? C.crust : C.milk }); text(b, 0, 18, s, { font: SERIF, size: 82, anchor: "middle", color: side < 0 ? C.milk : "#2e1b10" }); const p = group(g, x + side * 250, 590, 1.1); person(p, side < 0 ? C.bark : C.cocoa); return [b, p]; };
  const [b1, p1] = talk(590, "It’s AI.", -1), [b2, p2] = talk(1330, "No, it isn’t.", 1);
  rise([p1, p2], start + 0.2, { y: 50, stagger: 0.12 }); pop(b1, at("argue", "argue") - 0.1, { note: true }); pop(b2, at("argue", "about") + 0.25, { note: true });
  const w = at("argue", "don't") - 0.1, who = text(g, 960, 850, "Who is right?", { font: SERIF, size: 110, anchor: "middle", color: C.cocoa }), strike = path(g, "M640 818H1280", C.orange, 9); rise(who, w); draw(strike, at("argue", "right") + 0.15, { d: 0.45 }); cue("low", at("argue", "right") + 0.2);
  const ask = at("argue", "ask", 0) > w + 1.2 ? at("argue", "ask", 0) : at("argue", "which"); fade([who, strike], ask - 0.25, 0, 0.3); tl.to([b1, b2, p1, p2], { opacity: 0.3, duration: 0.5 }, ask);
  const q = text(g, 960, 880, "Which tests do you require?", { font: SERIF, size: 136, anchor: "middle" }); rise(q, ask, { y: 50 }); cue("note", ask);
  float(b1, ask + 0.6, end, { y: 7 }); float(b2, ask + 0.9, end, { y: 7 });
});

scene("end", ({ g, at, start, end, done }) => {
  // The dot comes home: the site's mark is the same orange dot on brown.
  const badge = rect(g, 850, 200, 220, 220, 48, "#2e1b10", { stroke: C.crust, "stroke-width": 5 }); pop(badge, start + 0.3);
  dot.to(start - 0.2, 960, 1130, 0.05); dot.show(start, 1, 0.05); dot.to(start + 0.2, 960, 310, 1.0); dot.size(start + 0.9, 3.4, 0.6); tl.to(dot.halo, { opacity: 0, duration: 0.4 }, start + 0.9); cue("note", start + 1.1);
  rise(text(g, 960, 560, "AI Base", { font: SERIF, size: 150, anchor: "middle" }), start + 0.9);
  rise(text(g, 960, 635, "ai.saranmahadev.in", { font: MONO, size: 40, anchor: "middle", color: C.cocoa }), start + 1.05);
  rise(text(g, 960, 800, "Next", { font: MONO, size: 38, anchor: "middle", color: C.glow }), at("next", "how") - 0.2); rise(text(g, 960, 880, "AI, ML, DL and Generative AI", { font: SERIF, size: 84, anchor: "middle" }), at("next", "how"));
});
