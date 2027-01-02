// One command for everything that needs no judgement, each step beside whatever it can run beside.
//   node scripts/make.mjs <topic>            draft: silent timings, build, check, stills. Use while drawing.
//   node scripts/make.mjs <topic> --voice    the same with the real voice (recorded if it is not cached)
//   node scripts/make.mjs <topic> --film     the same, then the finished film. Stops if the check finds anything.
import { spawn } from "node:child_process";
import { join } from "node:path";
import { ROOT, topicArg } from "./lib.mjs";

const { topic } = topicArg(), film = process.argv.includes("--film"), real = film || process.argv.includes("--voice"), name = real ? topic : `${topic}@draft`;
const go = (cmd, args) => new Promise((done) => { let text = ""; const p = spawn(cmd, args, { cwd: ROOT }); p.stdout.on("data", (d) => { text += d; }); p.stderr.on("data", (d) => { text += d; }); p.on("close", (code) => done({ code, text: text.split("\n").filter((l) => !/sox|flash-attn|^\*+$|pad_token_id|hyperframes\.studio/i.test(l) && l.trim()).join("\n") })); });
const node = (script, ...more) => go("node", [join("scripts", script), name, ...more]), stop = (r) => { console.log(r.text); if (r.code) process.exit(r.code); };
stop(await go(join(ROOT, ".venv", "bin", "python"), ["scripts/voice.py", topic, ...(real ? [] : ["--draft"])]));
stop(await node("build.mjs"));
const [checked, stills] = await Promise.all([node("check.mjs"), node("stills.mjs")]);
console.log(stills.text); stop(checked);
if (film) stop(await node("render.mjs"));
