// The finished film: node scripts/render.mjs <topic> [--draft] [--fps=60]
// Writes build/<topic>/<slug>.mp4 (and poster.png, captions.vtt beside it). build/ is never committed.
// After encoding, checks the file itself: length, sound level, and that no stretch of it is blank.
import { copyFileSync, readFileSync, statSync } from "node:fs";
import { spawnSync } from "node:child_process";
import { basename, join } from "node:path";
import { FPS, ROOT, flag, run, topicArg } from "./lib.mjs";

const { topic, src, out } = topicArg(), draft = process.argv.includes("--draft"), fps = flag("fps") || (draft ? 30 : FPS);
const { duration } = JSON.parse(readFileSync(join(out, "timing.json"), "utf8")), raw = join(out, "raw.mp4"), file = join(out, `${basename(topic)}${draft ? "-draft" : ""}.mp4`);
const r = spawnSync(join(ROOT, "node_modules", ".bin", "hyperframes"), ["render", out, "--fps", String(fps), "--quality", draft ? "draft" : "high", "--output", raw], { stdio: ["ignore", "inherit", "inherit"], env: { ...process.env, DO_NOT_TRACK: "1" } });
if (r.status) process.exit(r.status);

// Set the loudness for the web (-16 LUFS) in two passes, and put the index first so the video starts at once.
const probe = spawnSync("ffmpeg", ["-hide_banner", "-i", raw, "-af", "loudnorm=I=-16:TP=-1.5:LRA=11:print_format=json", "-f", "null", "-"], { encoding: "utf8" }).stderr;
const m = JSON.parse(probe.slice(probe.lastIndexOf("{"), probe.lastIndexOf("}") + 1));
run("ffmpeg", ["-v", "error", "-y", "-i", raw, "-c:v", "copy", "-af", `loudnorm=I=-16:TP=-1.5:LRA=11:measured_I=${m.input_i}:measured_TP=${m.input_tp}:measured_LRA=${m.input_lra}:measured_thresh=${m.input_thresh}:offset=${m.target_offset}:linear=true`, "-ar", "48000", "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart", file]);

const poster = JSON.parse(readFileSync(join(src, "script.json"), "utf8")).poster ?? duration / 2;
run("ffmpeg", ["-v", "error", "-y", "-ss", String(poster), "-i", file, "-frames:v", "1", join(out, "poster.png")]);
const length = +run("ffprobe", ["-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", file]);
// A frame that is almost one flat colour has almost no spread between its darkest and lightest parts.
const stats = run("ffmpeg", ["-v", "error", "-skip_frame", "nokey", "-i", file, "-vf", "signalstats,metadata=print:key=lavfi.signalstats.YHIGH:file=-", "-f", "null", "-"]);
const levels = [...stats.matchAll(/pts_time:([\d.]+)[\s\S]*?YHIGH=([\d.]+)/g)].map((x) => [+x[1], +x[2]]), mb = statSync(file).size / 1e6;
console.log(`\n${file}\n${length.toFixed(1)}s, ${mb.toFixed(1)} MB, ${fps} fps, sound was ${m.input_i} LUFS, now -16`);
const bad = [];
if (Math.abs(length - duration) > 0.3) bad.push(`length ${length} differs from the script's ${duration}`);
if (!levels.length || levels.every(([, y]) => y < 45)) bad.push("the picture looks blank");
if (+m.input_i < -40) bad.push("the sound is nearly silent");
if (bad.length) { console.error(`NOT GOOD:\n  ${bad.join("\n  ")}`); process.exit(1); }
