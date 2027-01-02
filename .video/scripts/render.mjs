// The finished film: node scripts/render.mjs <topic> [--hyperframes]
// Writes build/<topic>/<slug>.mp4 with poster.png and captions.vtt beside it. build/ is never committed.
//
// The film is cut into two-second pieces. A piece is named after the exact drawing of each of its frames, so a
// piece whose pictures did not change since the last render is reused, and a repeated picture is drawn once.
// Changing one scene re-renders one scene. --hyperframes uses the slower engine that also runs on macOS.
import { createHash } from "node:crypto";
import { spawn, spawnSync } from "node:child_process";
import { existsSync, mkdirSync, readFileSync, renameSync, statSync, writeFileSync } from "node:fs";
import { basename, join } from "node:path";
import { FPS, ROOT, frameWorkers, headlessShell, openFilm, run, topicArg } from "./lib.mjs";

const { topic, src, out } = topicArg(), began = Date.now();
const { duration } = JSON.parse(readFileSync(join(out, "timing.json"), "utf8")), raw = join(out, "raw.mp4"), file = join(out, `${basename(topic)}.mp4`);
const PIECE = 2 * FPS, ENGINE = "2", CACHE = join(ROOT, "build", ".pieces");

async function renderPieces() {
  mkdirSync(CACHE, { recursive: true });
  const total = Math.ceil(duration * FPS), film = await openFilm(out);
  const names = await film.page.evaluate((total, fps) => {
    const tl = window.__timelines.main, parts = [...document.querySelectorAll("#film > svg")], list = [];
    const shown = (s) => !(s.style.visibility === "hidden" || s.style.opacity === "0" || (s.id === "thread" && getComputedStyle(s.firstChild).opacity === "0"));
    const hash = (s) => { let a = 5381, b = 52711; for (let i = 0; i < s.length; i++) { const c = s.charCodeAt(i); a = (Math.imul(a, 33) ^ c) | 0; b = (Math.imul(b, 31) + c) | 0; } return `${a}.${b}`; };
    for (let i = 0; i < total; i++) { tl.seek(i / fps, false); list.push(hash(parts.filter(shown).map((s) => s.style.opacity + s.innerHTML).join("|"))); }
    return list;
  }, total, FPS);
  await film.close();
  if (film.errors.length) throw new Error(film.errors.join("\n"));
  const look = readFileSync(join(out, "theme.css"), "utf8"), pieces = [];
  for (let a = 0; a < total; a += PIECE) {
    const frames = names.slice(a, a + PIECE), key = createHash("sha256").update(JSON.stringify([ENGINE, FPS, look, frames])).digest("hex").slice(0, 20);
    pieces.push({ a, frames, path: join(CACHE, `${key}.mp4`) });
  }
  const todo = pieces.filter((p, i) => !existsSync(p.path) && pieces.findIndex((q) => q.path === p.path) === i);
  console.log(`${pieces.length} pieces, ${pieces.length - todo.length} unchanged, drawing ${todo.length}`);
  let next = 0, drawn = 0;
  if (todo.length) await frameWorkers(out, async (shoot) => {
    while (next < todo.length) {
      const piece = todo[next++], part = `${piece.path}.part.mp4`;
      const enc = spawn("ffmpeg", ["-v", "error", "-y", "-f", "image2pipe", "-c:v", "png", "-framerate", String(FPS), "-i", "-", "-vf", "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p",
        "-c:v", "libx264", "-preset", "veryfast", "-crf", "15", "-tune", "animation", "-threads", "1", "-g", String(PIECE), "-bf", "2", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-video_track_timescale", "15360", part], { stdio: ["pipe", "ignore", "inherit"] });
      const ended = new Promise((ok, no) => enc.on("close", (c) => (c ? no(new Error(`ffmpeg failed on a piece (${c})`)) : ok())));
      let picture = null;
      for (let i = 0; i < piece.frames.length; i++) {
        if (i === 0 || piece.frames[i] !== piece.frames[i - 1]) { picture = await shoot((piece.a + i) / FPS); drawn++; }
        if (!enc.stdin.write(picture)) await new Promise((r) => enc.stdin.once("drain", r));
      }
      enc.stdin.end(); await ended; renameSync(part, piece.path);
    }
  });
  writeFileSync(join(out, "pieces.txt"), pieces.map((p) => `file '${p.path}'`).join("\n"));
  run("ffmpeg", ["-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", join(out, "pieces.txt"), "-i", join(out, "mix.wav"), "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "pcm_s16le", "-f", "mov", raw]);
  console.log(`${drawn} pictures drawn for ${total} frames`);
}

if (headlessShell() && !process.argv.includes("--hyperframes")) await renderPieces();
else {
  const r = spawnSync(join(ROOT, "node_modules", ".bin", "hyperframes"), ["render", out, "--fps", String(FPS), "--quality", "high", "--output", raw], { stdio: ["ignore", "inherit", "inherit"], env: { ...process.env, DO_NOT_TRACK: "1" } });
  if (r.status) process.exit(r.status);
}

// Set the loudness for the web (-16 LUFS) in two passes, and put the index first so the video starts at once.
const probe = spawnSync("ffmpeg", ["-hide_banner", "-i", raw, "-vn", "-af", "loudnorm=I=-16:TP=-1.5:LRA=11:print_format=json", "-f", "null", "-"], { encoding: "utf8" }).stderr;
const m = JSON.parse(probe.slice(probe.lastIndexOf("{"), probe.lastIndexOf("}") + 1));
run("ffmpeg", ["-v", "error", "-y", "-i", raw, "-c:v", "copy", "-af", `loudnorm=I=-16:TP=-1.5:LRA=11:measured_I=${m.input_i}:measured_TP=${m.input_tp}:measured_LRA=${m.input_lra}:measured_thresh=${m.input_thresh}:offset=${m.target_offset}:linear=true`, "-ar", "48000", "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart", file]);

const poster = JSON.parse(readFileSync(join(src, "script.json"), "utf8")).poster ?? duration / 2;
run("ffmpeg", ["-v", "error", "-y", "-ss", String(poster), "-i", file, "-frames:v", "1", join(out, "poster.png")]);
const [length, count] = [["format=duration", "a"], ["stream=nb_frames", "v"]].map(([e, s]) => +run("ffprobe", ["-v", "error", "-select_streams", s, "-show_entries", e, "-of", "csv=p=0", file]).trim().split("\n").at(-1));
// A frame that is almost one flat colour has almost no spread between its darkest and lightest parts.
const stats = run("ffmpeg", ["-v", "error", "-skip_frame", "nokey", "-i", file, "-vf", "signalstats,metadata=print:key=lavfi.signalstats.YMAX:file=-", "-f", "null", "-"]);
const levels = [...stats.matchAll(/YMAX=([\d.]+)/g)].map((x) => +x[1]), dark = levels.filter((y) => y < 90).length, mb = statSync(file).size / 1e6;
console.log(`\n${file}\n${length.toFixed(1)}s, ${mb.toFixed(1)} MB, ${FPS} fps, sound was ${m.input_i} LUFS, now -16, rendered in ${((Date.now() - began) / 1000).toFixed(0)}s`);
const bad = [];
if (Math.abs(length - duration) > 0.3) bad.push(`length ${length} differs from the script's ${duration}`);
if (Math.abs(count - duration * FPS) > 2) bad.push(`${count} frames, expected ${Math.ceil(duration * FPS)}`);
if (!levels.length || dark > levels.length * 0.1) bad.push(`${dark} of ${levels.length} sampled frames look blank`);
if (+m.input_i < -40) bad.push("the sound is nearly silent");
if (bad.length) { console.error(`NOT GOOD:\n  ${bad.join("\n  ")}`); process.exit(1); }
