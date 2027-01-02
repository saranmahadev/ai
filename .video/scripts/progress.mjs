// PROGRESS.md: every topic in course order and where its video is.
//   node scripts/progress.mjs                       add new topics, keep every status, print the next one
//   node scripts/progress.mjs <topic> <status> [link]
// Statuses: todo, making, review (sent to the owner), approved, published.
import { existsSync, readFileSync, writeFileSync } from "node:fs";
import { execFileSync } from "node:child_process";
import { dirname, join } from "node:path";
import { ROOT, logTime } from "./lib.mjs";

const SITE = join(ROOT, "..", ".site"), FILE = join(ROOT, "PROGRESS.md"), STATUS = ["todo", "making", "review", "approved", "published"];
if (!existsSync(join(SITE, "content.json"))) {
  if (!existsSync(join(SITE, "node_modules"))) execFileSync("npm", ["ci", "--ignore-scripts"], { cwd: SITE, stdio: "ignore" });
  execFileSync("node", ["scripts/build-content.mjs"], { cwd: SITE, stdio: "ignore" });
}
const content = JSON.parse(readFileSync(join(SITE, "content.json"), "utf8")), old = new Map();
if (existsSync(FILE)) for (const m of readFileSync(FILE, "utf8").matchAll(/^\| \d+ \| .*? \| `(.+?)` \| (\w+) \| (.*?) \|$/gm)) old.set(m[1], [m[2], m[3]]);
const [topic, status, link] = process.argv.slice(2);
if (status === "making") logTime(topic, "start"); // the clock retro.mjs measures from

const rows = [], body = [];
for (const course of content.courses) {
  body.push(`\n## ${course.title}`);
  for (const chapter of course.chapters) {
    body.push(`\n### ${chapter.title}\n\n| # | Topic | Id | Status | Video |\n| --- | --- | --- | --- | --- |`);
    const inFolder = (id) => { const p = content.topics[id].path; return dirname(p).split("/").length > 2; };
    for (const id of chapter.lessons) {
      const p = content.topics[id].path;
      // A topic folder is one video: only its overview note (same name as the folder) gets a row.
      if (inFolder(id) && dirname(p).split("/").at(-1) !== p.split("/").at(-1).replace(/\.md$/, "")) continue;
      const row = { id, state: old.get(id) || ["todo", ""] };
      if (id === topic) { if (!STATUS.includes(status)) throw new Error(`status is one of ${STATUS.join(", ")}`); row.state = [status, link ?? row.state[1]]; }
      rows.push(row); body.push(`| ${rows.length} | ${content.topics[id].title} | \`${id}\` | ${row.state[0]} | ${row.state[1]} |`);
    }
  }
}
if (topic && !rows.some((r) => r.id === topic)) throw new Error(`no topic ${topic}`);
const lost = [...old].filter(([id, [s]]) => s !== "todo" && !rows.some((r) => r.id === id));
if (lost.length) throw new Error(`these topics have a video but are gone from the vault, sort them out by hand first: ${lost.map(([id]) => id).join(", ")}`);
const n = (s) => rows.filter((r) => r.state[0] === s).length, next = rows.find((r) => r.state[0] === "making") || rows.find((r) => r.state[0] === "todo");
writeFileSync(FILE, `# Video progress

One video per topic, in course order. Written by \`node scripts/progress.mjs\`: change a status with that script, not by hand.

${STATUS.map((s) => `${s} ${n(s)}`).join(" · ")} · total ${rows.length}
${body.join("\n")}
`);
console.log(`${rows.length} topics: ${STATUS.map((s) => `${s} ${n(s)}`).join(", ")}\nnext: ${next?.id}`);
