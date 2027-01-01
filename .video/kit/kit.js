/* The shared toolkit for every video: drawing, motion and timing on a 1920 x 1080 stage.

   A topic's scenes.js calls scene("name", (s) => { ... }) once per scene named in script.json. Inside it:
     s.at("line", "word")   the second a word is spoken, so motion lands on the voice whatever the voice is
     s.start, s.end         the scene's own span; the change between scenes is handled here
   Everything is placed on one paused GSAP timeline that the renderer seeks frame by frame, so there are no
   timers, no Math.random() and no Date: the same input draws the same film. */
const C = { bg: "#1c120c", deep: "#120b07", oat: "#2a1c13", crust: "#45311f", bark: "#6a4a31", muted: "#a68c74",
            cocoa: "#cdb79f", milk: "#f6eedf", orange: "#e8690f", glow: "#f58a3a" };
const SERIF = "Newsreader", SANS = "Inter", MONO = "JetBrains Mono";
const TIMING = window.TIMING;
const tl = gsap.timeline({ paused: true });
const CUES = (window.__cues = []);

// ---------- drawing ----------
function el(parent, tag, attrs = {}, text) {
  const n = document.createElementNS("http://www.w3.org/2000/svg", tag);
  for (const k in attrs) n.setAttribute(k, attrs[k]);
  if (text !== undefined) n.textContent = text;
  parent.append(n);
  return n;
}
/** A group placed at x, y. Animate the returned inner group: its own origin is 0, 0. */
function group(parent, x = 0, y = 0, scale = 1) {
  return el(el(parent, "g", { transform: `translate(${x} ${y}) scale(${scale})` }), "g");
}
const rect = (p, x, y, w, h, rx, fill, more = {}) => el(p, "rect", { x, y, width: w, height: h, rx, fill, ...more });
const circle = (p, cx, cy, r, fill, more = {}) => el(p, "circle", { cx, cy, r, fill, ...more });
const path = (p, d, stroke = C.milk, width = 5, more = {}) =>
  el(p, "path", { d, fill: "none", stroke, "stroke-width": width, "stroke-linecap": "round", "stroke-linejoin": "round", ...more });
/** Text. Nothing smaller than 30: most people watch on a phone. */
function text(p, x, y, str, o = {}) {
  const { size = 44, font = SANS, color = C.milk, anchor = "start", weight = font === SERIF ? 450 : 500, italic } = o;
  if (size < 30) throw new Error(`text under 30px will not be read on a phone: ${str}`);
  return el(p, "text", { x, y, "font-family": font, "font-size": size, "font-weight": weight, fill: color, "text-anchor": anchor,
    ...(italic ? { "font-style": "italic" } : {}), ...(size > 70 ? { "letter-spacing": "-0.02em" } : {}) }, str);
}

// ---------- motion ----------
// Elements start hidden and are brought in with .to(), so seeking to any time gives the right picture.
const list = (x) => (Array.isArray(x) ? x : [x]);
function rise(els, t, { d = 0.8, y = 34, stagger = 0.08, o = 1 } = {}) {
  gsap.set(els, { opacity: 0, y });
  tl.to(els, { opacity: o, y: 0, duration: d, ease: "power3.out", stagger }, t);
}
function pop(els, t, { d = 0.6, stagger = 0.06, from = 0.5, note = false } = {}) {
  gsap.set(els, { opacity: 0, scale: from, transformOrigin: "50% 50%" });
  tl.to(els, { scale: 1, duration: d, ease: "back.out(1.7)", stagger }, t);
  tl.to(els, { opacity: 1, duration: d * 0.4, ease: "none", stagger }, t);
  if (note) cue("note", t);
}
function draw(els, t, { d = 0.9, stagger = 0.1, ease = "power2.inOut" } = {}) {
  for (const e of list(els)) { e.setAttribute("pathLength", 1); gsap.set(e, { strokeDasharray: "1 1", strokeDashoffset: 1, opacity: 0 }); }
  tl.to(els, { opacity: 1, duration: 0.01, stagger }, t);
  tl.to(els, { strokeDashoffset: 0, duration: d, ease, stagger }, t);
}
const fade = (els, t, o = 0, d = 0.5) => tl.to(els, { opacity: o, duration: d, ease: "power1.inOut", overwrite: "auto" }, t);
const move = (els, t, vars, d = 0.9, ease = "power3.inOut") => tl.to(els, { ...vars, duration: d, ease }, t);
/** A slow float for things that would otherwise stand still. Ends at the scene's end. */
function float(e, t, end, { y = 8, period = 3.2 } = {}) {
  const n = Math.max(1, Math.floor((end - t) / (period / 2)));
  tl.to(e, { y: `+=${y}`, duration: period / 2, ease: "sine.inOut", yoyo: true, repeat: n - 1 }, t);
}
/** Run a number through a function while the timeline plays, for anything computed: curves, counters, borders. */
function drive(t, d, from, to, fn, ease = "power2.inOut") {
  const s = { v: from };
  tl.to(s, { v: to, duration: d, ease, onUpdate: () => fn(s.v) }, t);
}
/** Sounds: "tick" small contact, "note" something good appears, "sweep" a big move, "low" a refusal. */
function cue(kind, t, gain = 1) { CUES.push({ kind, t: +t.toFixed(3), gain }); }

// ---------- marks ----------
function check(p, x, y, t, size = 1, color = C.glow) {
  const m = path(group(p, x, y, size), "M-24 2 L-7 20 L26 -20", color, 10); draw(m, t, { d: 0.35 }); cue("note", t); return m;
}
function cross(p, x, y, t, size = 1, color = C.muted) {
  const g = group(p, x, y, size), a = path(g, "M-19 -19 L19 19", color, 10), b = path(g, "M19 -19 L-19 19", color, 10);
  draw([a, b], t, { d: 0.22, stagger: 0.14 }); cue("low", t); return g;
}

// ---------- the orange dot: one continuous thread through every video ----------
const dot = {
  init(svg) { this.g = el(svg, "g"); this.halo = circle(this.g, 0, 0, 30, C.orange, { opacity: 0.18 }); this.c = circle(this.g, 0, 0, 13, C.orange); gsap.set(this.g, { x: 960, y: 1130 });
    tl.to(this.halo, { scale: 1.35, duration: 0.9, ease: "sine.inOut", yoyo: true, repeat: Math.max(0, Math.floor(TIMING.duration / 0.9) - 1), transformOrigin: "50% 50%" }, 0); },
  /** Travel to x, y. The two axes are eased differently so it moves in an arc, not a straight slide. */
  to(t, x, y, d = 0.9) { tl.to(this.g, { x, duration: d, ease: "power2.inOut" }, t); tl.to(this.g, { y, duration: d, ease: "power3.out" }, t); },
  size(t, scale, d = 0.5) { tl.to(this.g, { scale, duration: d, ease: "back.out(1.6)", transformOrigin: "50% 50%" }, t); },
  show(t, o = 1, d = 0.3) { tl.to(this.g, { opacity: o, duration: d }, t); },
};

// ---------- scenes ----------
const clean = (w) => w.toLowerCase().replace(/[^a-z0-9']/g, "");
const LINES = Object.fromEntries(TIMING.lines.map((l) => [l.id, l]));
const FADE = 0.4, OUT = 0.3;
function scene(name, build) {
  const mine = TIMING.lines.filter((l) => l.scene === name);
  if (!mine.length) return; // a short sample leaves scenes out
  const after = TIMING.lines[TIMING.lines.indexOf(mine.at(-1)) + 1];
  const start = mine[0] === TIMING.lines[0] ? 0 : mine[0].start - 0.45;
  const end = after ? after.start - 0.45 : TIMING.duration;
  const svg = document.getElementById(`scene-${name}`), g = el(svg, "g");
  gsap.set(svg, { autoAlpha: 0 });
  tl.to(svg, { autoAlpha: 1, duration: start ? FADE : 0.01, ease: "power1.out" }, start);
  if (after) {
    // One scene clears before the next arrives: two half-faded drawings on top of each other look muddy.
    tl.to(g, { scale: 1.03, svgOrigin: "960 540", duration: OUT, ease: "power2.in" }, end - OUT);
    tl.to(svg, { autoAlpha: 0, duration: OUT, ease: "power1.in" }, end - OUT);
  }
  const at = (line, word, nth = 0) => {
    if (!LINES[line]) throw new Error(`${name}: no line "${line}"`);
    if (!word) return LINES[line].start;
    const hits = LINES[line].words.filter((w) => clean(w.w) === clean(word));
    if (!hits[nth]) throw new Error(`${name}: "${word}" (${nth}) is not in line "${line}"`);
    return hits[nth].t;
  };
  build({ g, at, start, end, done: (line) => LINES[line].end });
}

// ---------- background ----------
function backdrop(svg) {
  const defs = el(svg, "defs"), light = el(defs, "radialGradient", { id: "light", cx: "50%", cy: "42%", r: "75%" });
  el(light, "stop", { offset: "0", "stop-color": "#2b1c12" }); el(light, "stop", { offset: "1", "stop-color": "#150d08" });
  const dots = el(defs, "pattern", { id: "dots", width: 60, height: 60, patternUnits: "userSpaceOnUse" });
  circle(dots, 30, 30, 1.8, C.crust);
  rect(svg, 0, 0, 1920, 1080, 0, "url(#light)");
  const field = rect(svg, -120, -120, 2160, 1320, 0, "url(#dots)", { opacity: 0.55 });
  tl.to(field, { x: 60, y: 60, duration: TIMING.duration, ease: "none" }, 0);
}
