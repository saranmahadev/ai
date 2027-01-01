// Assembles one topic into build/<topic>/: the page HyperFrames renders, its fonts and scripts, the sound and
// the captions. Run after voice.py and after every change to the kit or scenes.
import { cpSync, existsSync, mkdirSync, readFileSync, writeFileSync } from "node:fs";
import { join } from "node:path";
import { ROOT, FPS, openFilm, run, topicArg } from "./lib.mjs";

const { src, out } = topicArg();
if (!existsSync(join(out, "timing.json"))) throw new Error("no timing.json: run scripts/voice.py for this topic first");
const timing = JSON.parse(readFileSync(join(out, "timing.json"), "utf8")), { title } = JSON.parse(readFileSync(join(src, "script.json"), "utf8"));
const scenes = [...new Set(timing.lines.map((l) => l.scene))];

mkdirSync(join(out, "fonts"), { recursive: true });
cpSync(join(ROOT, "..", ".site", "vendor", "fonts"), join(out, "fonts"), { recursive: true });
cpSync(join(ROOT, "kit"), out, { recursive: true });
cpSync(join(src, "scenes.js"), join(out, "scenes.js"));
cpSync(join(ROOT, "node_modules", "gsap", "dist", "gsap.min.js"), join(out, "gsap.min.js"));

const page = (sound) => `<!doctype html>
<html lang="en"><head><meta charset="utf8"><meta name="viewport" content="width=1920,height=1080"><title>${title}</title>
<link rel="stylesheet" href="theme.css"><script src="gsap.min.js"></script></head>
<body><div id="film" data-composition-id="main" data-start="0" data-duration="${timing.duration}" data-width="1920" data-height="1080" data-fps="${FPS}">
<svg id="backdrop" viewBox="0 0 1920 1080"></svg>
${scenes.map((s) => `<svg id="scene-${s}" viewBox="0 0 1920 1080"></svg>`).join("\n")}
<svg id="thread" viewBox="0 0 1920 1080"></svg>
${sound ? `<audio id="sound" src="mix.wav" data-start="0" data-duration="${timing.duration}"></audio>` : ""}
</div>
<script>window.TIMING = ${JSON.stringify(timing)};</script>
<script src="kit.js"></script><script src="icons.js"></script>
<script>backdrop(document.getElementById("backdrop")); dot.init(document.getElementById("thread"));</script>
<script src="scenes.js"></script>
<script>tl.set({}, {}, TIMING.duration); window.__timelines = { main: tl };</script>
</body></html>`;

// First without sound, to read which effects the scenes ask for and when.
writeFileSync(join(out, "index.html"), page(false));
const film = await openFilm(out);
const made = await film.page.evaluate(() => ({ cues: window.__cues, ready: !!window.__timelines?.main }));
await film.close();
if (film.errors.length || !made.ready) { console.error(`the scenes do not run:\n${film.errors.join("\n")}`); process.exit(1); }
writeFileSync(join(out, "cues.json"), JSON.stringify(made.cues));
process.stdout.write(run(join(ROOT, ".venv", "bin", "python"), [join(ROOT, "scripts", "sound.py"), out]));
writeFileSync(join(out, "index.html"), page(true));

// Captions: one cue per sentence, or per clause when a sentence is long.
const stamp = (s) => new Date(Math.max(0, s) * 1000).toISOString().slice(11, 23), caps = [];
for (const line of timing.lines) {
  const words = line.text.split(/\s+/); let from = 0;
  words.forEach((w, i) => {
    const size = words.slice(from, i + 1).join(" ").length, last = i === words.length - 1;
    if (last || (/[.?!]$/.test(w) && size > 18) || (/,$/.test(w) && size > 42) || size > 74) {
      caps.push({ a: line.words[from]?.t ?? line.start, b: last ? line.end + 0.2 : line.words[i + 1]?.t ?? line.end, t: words.slice(from, i + 1).join(" ") }); from = i + 1;
    }
  });
}
writeFileSync(join(out, "captions.vtt"), `WEBVTT\n\n${caps.map((c) => `${stamp(c.a)} --> ${stamp(c.b)}\n${c.t}\n`).join("\n")}`);
console.log(`built ${out}: ${timing.duration}s, ${scenes.length} scenes, ${made.cues.length} sounds, ${caps.length} captions`);
