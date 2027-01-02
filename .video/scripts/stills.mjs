// Saves stills and a contact sheet to build/<topic>/stills/, to review the film without rendering it.
//   node scripts/stills.mjs <topic>              the middle and end of every narration line
//   node scripts/stills.mjs <topic> --at=3.2,10  exact seconds, full size
//   node scripts/stills.mjs <topic> --scene=grid only that scene's lines
import { mkdirSync, readFileSync, rmSync, writeFileSync } from "node:fs";
import { join } from "node:path";
import { flag, frameWorkers, headlessShell, openFilm, run, topicArg } from "./lib.mjs";

const { out } = topicArg(), dir = join(out, "stills"), timing = JSON.parse(readFileSync(join(out, "timing.json"), "utf8"));
const at = flag("at"), only = flag("scene");
const times = at ? at.split(",").map(Number) : timing.lines.filter((l) => !only || l.scene === only).flatMap((l) => [(l.start + l.end) / 2, l.end]);
rmSync(dir, { recursive: true, force: true }); mkdirSync(dir, { recursive: true });
const name = (i) => join(dir, `${String(i).padStart(3, "0")}.png`);
if (headlessShell()) { let n = 0; await frameWorkers(out, async (shoot) => { while (n < times.length) { const i = n++; writeFileSync(name(i), await shoot(times[i])); } }); }
else { const film = await openFilm(out); for (const [i, t] of times.entries()) { await film.seek(t); await film.page.screenshot({ path: name(i) }); } await film.close(); }
const PER = 12;
for (let p = 0; p * PER < times.length; p++)
  run("ffmpeg", ["-v", "error", "-y", "-start_number", String(p * PER), "-i", join(dir, "%03d.png"), "-frames:v", "1", "-vf", `trim=end_frame=${PER},scale=640:-1,tile=3x${Math.ceil(Math.min(PER, times.length - p * PER) / 3)}:padding=6`, join(dir, `sheet-${p}.png`)]);
console.log(`${times.length} stills in ${dir}\n${times.map((t, i) => `${String(i).padStart(3, "0")} ${t.toFixed(2)}s`).join("  ")}`);
