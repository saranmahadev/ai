// Shared by the video scripts: paths, a tiny static server and the page the scenes run in.
import { createServer } from "node:http";
import { existsSync, readFileSync } from "node:fs";
import { execFileSync } from "node:child_process";
import { dirname, extname, join, normalize } from "node:path";
import { fileURLToPath } from "node:url";
import puppeteer from "puppeteer-core";

export const ROOT = join(dirname(fileURLToPath(import.meta.url)), "..");
export const FPS = 60;

/** "fundamentals/what-counts-as-ai" or "…@Serena" (the same scenes with another voice). */
export function topicArg() {
  const arg = process.argv[2];
  if (!arg || arg.startsWith("-")) throw new Error("name a topic, such as fundamentals/what-counts-as-ai");
  const [topic] = arg.split("@"), src = join(ROOT, "topics", topic), out = join(ROOT, "build", arg);
  if (!existsSync(join(src, "script.json"))) throw new Error(`no script.json in ${src}`);
  return { arg, topic, src, out };
}
export const flag = (name) => process.argv.find((a) => a.startsWith(`--${name}=`))?.split("=").slice(1).join("=");
export const run = (cmd, args, opts = {}) => execFileSync(cmd, args, { stdio: ["ignore", "pipe", "pipe"], encoding: "utf8", maxBuffer: 1 << 28, ...opts });

const TYPES = { ".html": "text/html", ".js": "text/javascript", ".css": "text/css", ".woff2": "font/woff2", ".wav": "audio/wav" };
const CHROMES = [process.env.CHROME_PATH, "/opt/pw-browsers/chromium", "/usr/bin/google-chrome", "/usr/bin/chromium", "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"];

/** Opens a built film and returns { page, errors, seek, close }. Much faster than a render, for stills and checks. */
export async function openFilm(out) {
  const server = createServer((req, res) => {
    const file = join(out, normalize(decodeURIComponent(req.url.split("?")[0])));
    if (!file.startsWith(out) || !existsSync(file)) { res.writeHead(404).end(); return; }
    res.writeHead(200, { "content-type": TYPES[extname(file)] || "application/octet-stream" }).end(readFileSync(file));
  });
  await new Promise((r) => server.listen(0, "127.0.0.1", r));
  const chrome = CHROMES.find((p) => p && existsSync(p));
  if (!chrome) throw new Error("no Chrome found: set CHROME_PATH");
  const browser = await puppeteer.launch({ executablePath: chrome, headless: true, args: ["--no-sandbox", "--hide-scrollbars"], defaultViewport: { width: 1920, height: 1080 } });
  const page = await browser.newPage(), errors = [];
  page.on("pageerror", (e) => errors.push(e.message || String(e)));
  page.on("requestfailed", (r) => errors.push(`failed: ${r.url()}`));
  page.on("response", (r) => { if (r.status() >= 400 && !r.url().endsWith("favicon.ico")) errors.push(`${r.status()}: ${r.url()}`); });
  await page.goto(`http://127.0.0.1:${server.address().port}/index.html`);
  await page.evaluate(() => document.fonts.ready);
  return { page, errors, seek: (t) => page.evaluate((t) => { window.__timelines.main.seek(t, false); }, t), close: async () => { await browser.close(); server.close(); } };
}
