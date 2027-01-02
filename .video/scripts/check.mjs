// The gate before a render: node scripts/check.mjs <topic>
// 1. The scenes run without an error or a missing file.
// 2. Every half second: no empty frame, no text outside the frame, no two pieces of text on top of each other.
// 3. HyperFrames' own check (layout, motion, contrast): stillness and unreadable labels count, the rest is printed to judge.
// It cannot tell whether a frame is beautiful or true: look at the stills and read the numbers as well.
import { execFile } from "node:child_process";
import { readFileSync, statSync } from "node:fs";
import { join } from "node:path";
import { openFilm, topicArg, ROOT } from "./lib.mjs";

const { out } = topicArg(), { duration, lines } = JSON.parse(readFileSync(join(out, "timing.json"), "utf8"));
// HyperFrames' check starts first and runs beside ours.
const theirs = new Promise((done) => execFile(join(ROOT, "node_modules", ".bin", "hyperframes"), ["check", out, "--samples=40", "--max-issues=25"], { encoding: "utf8", maxBuffer: 1 << 26, env: { ...process.env, DO_NOT_TRACK: "1" } }, (e, a, b) => done(`${a || ""}${b || ""}`)));
const film = await openFilm(out), problems = new Map();
const say = (kind, t) => { const p = problems.get(kind) || [t, t]; p[1] = t; problems.set(kind, p); };
let bare = 0;
for (let t = 1; t < duration - 0.5; t += 0.5) {
  const found = await film.page.evaluate((t) => {
    window.__timelines.main.seek(t, false);
    const seen = (e) => { let o = 1; for (let n = e; n && n.id !== "film"; n = n.parentElement) { const s = getComputedStyle(n); if (s.visibility === "hidden") return 0; o *= +s.opacity; } return o; };
    const texts = [...document.querySelectorAll("#film text")].filter((e) => e.textContent.trim() && seen(e) > 0.6).map((e) => {
      // The box of a line of type has empty space above and below the letters; drop it.
      const b = e.getBoundingClientRect(), v = b.height * 0.22; return { s: e.textContent, r: { left: b.left, right: b.right, top: b.top + v, bottom: b.bottom - v, height: b.height - 2 * v } }; });
    const out = [];
    for (const { s, r } of texts) if (r.left < 40 || r.right > 1880 || r.top < 20 || r.bottom > 1060) out.push(`text leaves the safe area: "${s}"`);
    texts.forEach((a, i) => texts.slice(i + 1).forEach((b) => {
      const w = Math.min(a.r.right, b.r.right) - Math.max(a.r.left, b.r.left), h = Math.min(a.r.bottom, b.r.bottom) - Math.max(a.r.top, b.r.top);
      if (!a.s.includes(b.s) && !b.s.includes(a.s) && w > 8 && h > Math.min(a.r.height, b.r.height) * 0.3) out.push(`text on text: "${a.s}" and "${b.s}"`);
    }));
    const shapes = [...document.querySelectorAll('[id^="scene-"] :is(rect, circle, path, text, ellipse)')].filter((e) => seen(e) > 0.25).length;
    return { out, shapes };
  }, t);
  found.out.forEach((f) => say(f, t));
  bare = found.shapes < 1 ? bare + 1 : 0;
  if (bare >= 2) say("empty frame for a second or more", t);
}
await film.close();
for (const e of film.errors) say(e, 0);

const own = await theirs;
// Of their findings, two have always been right: a picture that stands still while the voice talks, and a label gone
// before it can be read. Those stop the render; the rest are for judgement.
for (const [, n, a, b] of own.matchAll(/dead_stretch: Nothing on screen changes for ([\d.]+) s \(([\d.]+).([\d.]+) s\)/g)) if (+n > 3.5) problems.set(`nothing moves for ${n}s`, [+a, +b]);
for (const [, what, n, need] of own.matchAll(/line_unread: "(.*?)" .*? on screen ([\d.]+) s .*?under its ([\d.]+) s/g)) if (+n < +need * 0.95) problems.set(`"${what}" is gone after ${n}s`, [0, 0]);

// Something caught in only one sample is passing through, usually on its way in.
const report = [...problems].filter(([k, [a, b]]) => b > a || !/^text/.test(k)).map(([k, [a, b]]) => `  ${a.toFixed(1)}-${b.toFixed(1)}s  ${k}`);
console.log(report.length ? `to fix:\n${report.join("\n")}` : `ok: ${lines.length} lines, ${duration}s, no empty frames, no clipped or overlapping text`);

console.log(`\nHyperFrames (judge each one; container_overflow is usually something entering or leaving):\n${own.split("\n").filter((l) => /^\s*[⚠✗✖]|error\(s\)|errors,|pass WCAG/.test(l)).map((l) => l.slice(0, 220)).join("\n")}`);
if (statSync(join(out, "mix.wav")).size < 1e6) { console.log("the sound is missing"); process.exit(1); }
process.exit(report.length ? 1 : 0);
