// Closes a video: node scripts/retro.mjs <topic>
// Adds its row to the table in LEARNINGS.md, from the times every script recorded, and says what to write next.
import { existsSync, readFileSync, writeFileSync } from "node:fs";
import { join } from "node:path";
import { ROOT, topicArg } from "./lib.mjs";

const { topic, out } = topicArg(), FILE = join(ROOT, "LEARNINGS.md"), log = join(ROOT, "build", topic, "times.jsonl");
if (!existsSync(log)) throw new Error("no times recorded for this topic on this machine");
const all = readFileSync(log, "utf8").trim().split("\n").map(JSON.parse), from = all.findLast((t) => t.step === "start")?.at ?? all[0].at;
const mine = all.filter((t) => t.at >= from && !["make", "retro", "progress"].includes(t.step)), end = Math.max(...mine.map((t) => t.at + t.s * 1000));
const min = (ms) => (ms / 60000).toFixed(0), sum = (s) => mine.filter((t) => t.step === s).reduce((a, t) => a + t.s * 1000, 0), times = (s) => mine.filter((t) => t.step === s).length;
const { duration } = JSON.parse(readFileSync(join(out, "timing.json"), "utf8"));
const row = `| \`${topic}\` | ${Math.floor(duration / 60)}:${String(Math.round(duration % 60)).padStart(2, "0")} | ${min(end - from)} | ${min(sum("voice"))} | ${times("build")} | ${times("render")}, ${min(sum("render"))} |`;
const text = readFileSync(FILE, "utf8").split("\n").filter((l) => !l.startsWith(`| \`${topic}\` |`)), at = text.findLastIndex((l) => l.startsWith("| ")) + 1;
text.splice(at, 0, row); writeFileSync(FILE, text.join("\n"));
console.log(`${row}\n\nNow write what this video taught in LEARNINGS.md: for each thing that cost time or came out wrong, change a tool, the kit, a check or the style guide so it cannot happen again, and note where. Slowest steps: ${[...new Set(mine.map((t) => t.step))].sort((a, b) => sum(b) - sum(a)).slice(0, 3).map((s) => `${s} ${min(sum(s))} min`).join(", ")}; the rest of the ${min(end - from)} minutes was writing, drawing and looking.`);
