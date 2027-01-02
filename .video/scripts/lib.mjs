// Shared by the video scripts: paths, a tiny static server and the page the scenes run in.
import { createServer } from "node:http";
import { appendFileSync, existsSync, mkdirSync, readFileSync, readdirSync } from "node:fs";
import { execFileSync } from "node:child_process";
import { cpus } from "node:os";
import { basename, dirname, extname, join, normalize } from "node:path";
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
  logTime(topic);
  return { arg, topic, src, out };
}

/** Every script notes how long it ran in build/<topic>/times.jsonl, so retro.mjs can show where a video's time went. */
export function logTime(topic, step = basename(process.argv[1], ".mjs")) {
  const at = Date.now(), dir = join(ROOT, "build", topic);
  process.on("exit", (code) => { mkdirSync(dir, { recursive: true }); appendFileSync(join(dir, "times.jsonl"), `${JSON.stringify({ step, at, s: +((Date.now() - at) / 1000).toFixed(1), ok: !code })}\n`); });
}
export const flag = (name) => process.argv.find((a) => a.startsWith(`--${name}=`))?.split("=").slice(1).join("=");
export const run = (cmd, args, opts = {}) => execFileSync(cmd, args, { stdio: ["ignore", "pipe", "pipe"], encoding: "utf8", maxBuffer: 1 << 28, ...opts });

const TYPES = { ".html": "text/html", ".js": "text/javascript", ".css": "text/css", ".woff2": "font/woff2", ".wav": "audio/wav" };
const CHROMES = [process.env.CHROME_PATH, "/opt/pw-browsers/chromium", "/usr/bin/google-chrome", "/usr/bin/chromium", "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"];

async function serve(out) {
  const server = createServer((req, res) => {
    const file = join(out, normalize(decodeURIComponent(req.url.split("?")[0])));
    if (!file.startsWith(out) || !existsSync(file)) { res.writeHead(404).end(); return; }
    res.writeHead(200, { "content-type": TYPES[extname(file)] || "application/octet-stream" }).end(readFileSync(file));
  });
  await new Promise((r) => server.listen(0, "127.0.0.1", r));
  return { url: `http://127.0.0.1:${server.address().port}/index.html`, close: () => server.close() };
}

/** Opens a built film in ordinary Chrome and returns { page, errors, seek, close }: for reading the page, not for pictures. */
export async function openFilm(out) {
  const server = await serve(out), chrome = CHROMES.find((p) => p && existsSync(p));
  if (!chrome) throw new Error("no Chrome found: set CHROME_PATH");
  const browser = await puppeteer.launch({ executablePath: chrome, headless: true, args: ["--no-sandbox", "--hide-scrollbars"], defaultViewport: { width: 1920, height: 1080 } });
  const page = await browser.newPage(), errors = [];
  page.on("pageerror", (e) => errors.push(e.message || String(e)));
  page.on("requestfailed", (r) => errors.push(`failed: ${r.url()}`));
  page.on("response", (r) => { if (r.status() >= 400 && !r.url().endsWith("favicon.ico")) errors.push(`${r.status()}: ${r.url()}`); });
  await page.goto(server.url);
  await page.evaluate(() => document.fonts.ready);
  return { page, errors, seek: (t) => page.evaluate((t) => { window.__timelines.main.seek(t, false); }, t), close: async () => { await browser.close(); server.close(); } };
}

/** chrome-headless-shell can be told to draw one frame at a time, which is about six times faster than taking
    screenshots of a running page. Linux only; null when it is not installed. */
export function headlessShell() {
  const roots = ["/opt/pw-browsers", join(process.env.HOME || "", ".cache/ms-playwright")].filter(existsSync);
  const found = roots.flatMap((r) => readdirSync(r).filter((d) => /^chromium_headless_shell-/.test(d)).flatMap((d) => ["chrome-headless-shell-linux64/chrome-headless-shell", "chrome-linux/headless_shell"].map((f) => join(r, d, f))));
  return process.platform === "linux" ? [process.env.HEADLESS_SHELL, ...found].find((p) => p && existsSync(p)) || null : null;
}

/** Several browsers drawing frames in parallel. work(shoot, next) runs once per browser; shoot(t) returns a PNG. */
export async function frameWorkers(out, work, count = cpus().length) {
  const server = await serve(out);
  const one = async () => {
    const browser = await puppeteer.launch({ executablePath: headlessShell(), headless: "shell", defaultViewport: null,
      args: ["--no-sandbox", "--hide-scrollbars", "--enable-begin-frame-control", "--run-all-compositor-stages-before-draw", "--deterministic-mode", "--disable-gpu"] });
    try {
      const root = await browser.target().createCDPSession();
      const { targetId } = await root.send("Target.createTarget", { url: "about:blank", width: 1920, height: 1080, enableBeginFrameControl: true });
      const target = await browser.waitForTarget((t) => t._targetId === targetId), cdp = await target.createCDPSession();
      await cdp.send("Page.enable"); await cdp.send("Runtime.enable");
      await cdp.send("Emulation.setDeviceMetricsOverride", { width: 1920, height: 1080, deviceScaleFactor: 1, mobile: false });
      await cdp.send("Page.navigate", { url: server.url });
      let n = 0;
      const draw = (screenshot) => cdp.send("HeadlessExperimental.beginFrame", { frameTimeTicks: 1000 + n++ * 16.667, interval: 16.667, ...(screenshot ? { screenshot } : {}) });
      const ask = async (expression) => (await cdp.send("Runtime.evaluate", { expression, returnByValue: true })).result.value;
      // Ready means the timeline exists and every font the film uses has loaded.
      const ready = '!!(window.__timelines && window.__timelines.main) && document.fonts.status === "loaded" && [...document.fonts].filter((f) => f.status === "loaded").length';
      for (let i = 0, still = 0, last = 0; still < 5; i++) {
        if (i > 400) throw new Error("the film did not get ready to render");
        await draw(); await new Promise((r) => setTimeout(r, 20));
        const fonts = await ask(ready); still = fonts && fonts === last ? still + 1 : 0; last = fonts;
      }
      const shoot = async (t) => {
        await ask(`window.__timelines.main.seek(${t}, false); 0`);
        for (let i = 0; i < 5; i++) { const { screenshotData } = await draw({ format: "png", optimizeForSpeed: true }); if (screenshotData) return Buffer.from(screenshotData, "base64"); }
        throw new Error(`no picture at ${t}s`);
      };
      await work(shoot);
    } finally { await browser.close(); }
  };
  try { await Promise.all(Array.from({ length: count }, one)); } finally { server.close(); }
}
