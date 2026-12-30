// Copies the built site into the folder that gets published, leaving build files behind, and stamps the
// service worker's cache version with a hash of the app shell, so returning readers get new files without
// anyone remembering to bump it. Run after `npm run content`: `node scripts/dist.mjs [out-dir]`.
import { cpSync, rmSync, readFileSync, writeFileSync } from "node:fs";
import { createHash } from "node:crypto";
import { join, dirname, relative, resolve } from "node:path";
import { fileURLToPath } from "node:url";

const SITE = join(dirname(fileURLToPath(import.meta.url)), "..");
const OUT = resolve(process.argv[2] || join(SITE, "..", "_site"));
const SKIP = new Set(["README.md", "package.json", "package-lock.json", "requirements-notes.txt", "node_modules", "scripts", "courses.json", ".gitignore"]);

rmSync(OUT, { recursive: true, force: true });
cpSync(SITE, OUT, { recursive: true, filter: (src) => !SKIP.has(relative(SITE, src)) });

const sw = readFileSync(join(OUT, "sw.js"), "utf8");
const list = sw.match(/SHELL_FILES = \[([\s\S]*?)\];/);
const files = list ? [...list[1].replace(/\/\/.*$/gm, "").matchAll(/"([^"]+)"/g)].map((m) => m[1]).filter((f) => f !== "/") : [];
if (!files.length || !/const CACHE_VERSION = "[^"]*";/.test(sw)) throw new Error("sw.js: SHELL_FILES or CACHE_VERSION not found");
const hash = createHash("sha256").update(sw);
for (const f of files) hash.update(readFileSync(join(OUT, f)));
const version = hash.digest("hex").slice(0, 10);
writeFileSync(join(OUT, "sw.js"), sw.replace(/const CACHE_VERSION = "[^"]*";/, `const CACHE_VERSION = "${version}";`));
console.log(`dist: ${OUT} (cache version ${version})`);
