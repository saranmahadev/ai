// Markdown features lessons need beyond GFM: math (rendered to MathML at build time, so the page needs
// no script or font for it), Python highlighting, program output blocks and inline SVG figures.
import { readFileSync, existsSync } from "node:fs";
import { join } from "node:path";
import katex from "katex";

export const escapeHtml = (s) => s.replace(/[&<>"]/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]));

// $$ … $$ as a block, $ … $ inline. As in Obsidian and Pandoc, an inline "$" must touch its formula and the
// closing one must not be followed by a digit, so "$4 and $6" stays money.
const BLOCK = /^\$\$([\s\S]+?)\$\$[ \t]*(?:\n|$)/;
const INLINE = /^\$(?![\s$])((?:\\.|[^\\$\n])*?(?:\\.|[^\s\\$]))\$(?!\d)/;

export function mathExtensions(onError) {
  const tex = (src, displayMode) => {
    try { return katex.renderToString(src.trim(), { displayMode, output: "mathml", throwOnError: true, strict: "ignore" }); }
    catch (e) { onError(`bad math "${src.trim().slice(0, 40)}": ${e.message.split("\n")[0]}`); return `<code>${escapeHtml(src)}</code>`; }
  };
  return [
    {
      name: "mathBlock", level: "block",
      start: (src) => src.indexOf("$$"),
      tokenizer(src) { const m = BLOCK.exec(src); if (m) return { type: "mathBlock", raw: m[0], text: m[1] }; },
      renderer: (t) => `<div class="math">${tex(t.text, true)}</div>\n`
    },
    {
      name: "mathInline", level: "inline",
      start: (src) => src.indexOf("$"),
      tokenizer(src) { const m = INLINE.exec(src); if (m) return { type: "mathInline", raw: m[0], text: m[1] }; },
      renderer: (t) => tex(t.text, false)
    }
  ];
}

// A small Python tokenizer: comments, strings, numbers, keywords and called names. Enough to read by.
const KEYWORDS = new Set("False None True and as assert async await break class continue def del elif else except finally for from global if import in is lambda nonlocal not or pass raise return try while with yield".split(" "));
const TOKEN = /(#[^\n]*)|((?:\b[rbfRBF]{1,2})?(?:"""[\s\S]*?"""|'''[\s\S]*?'''|"(?:\\.|[^"\\\n])*"|'(?:\\.|[^'\\\n])*'))|(\b\d[\d_]*(?:\.\d*)?(?:[eE][+-]?\d+)?\b)|([A-Za-z_]\w*)/g;
export function highlightPython(code) {
  let out = "", last = 0;
  for (const m of code.matchAll(TOKEN)) {
    out += escapeHtml(code.slice(last, m.index));
    const [all, comment, string, number, word] = m;
    const cls = comment ? "c" : string ? "s" : number ? "n" : KEYWORDS.has(word) ? "k" : code[m.index + all.length] === "(" ? "f" : "";
    out += cls ? `<span class="tk-${cls}">${escapeHtml(all)}</span>` : escapeHtml(all);
    last = m.index + all.length;
  }
  return out + escapeHtml(code.slice(last));
}

export function codeBlock(text, lang) {
  const [name] = (lang || "").trim().split(/\s+/);
  if (name === "python") return `<pre class="code python"><code class="language-python">${highlightPython(text)}</code></pre>\n`;
  if (name === "output") return `<pre class="code output" aria-label="Output"><code>${escapeHtml(text)}</code></pre>\n`;
  return false;
}

// ![caption](_figures/name.svg) is inlined, so a figure follows the page's colours in light and dark.
export function figure(vault, folder, href, caption, onError) {
  if (!/\.svg$/i.test(href) || /^[a-z]+:/i.test(href)) return false;
  const file = join(vault, folder, decodeURI(href));
  if (!existsSync(file)) { onError(`figure ${href} not found`); return ""; }
  const svg = readFileSync(file, "utf8").replace(/<\?xml[\s\S]*?\?>|<!--[\s\S]*?-->/g, "").replace(/\n\s*/g, " ")
    .replace(/<svg\b/, `<svg role="img" aria-label="${escapeHtml(caption)}"`);
  return `<span class="figure">${svg.trim()}${caption ? `<span class="caption">${escapeHtml(caption)}</span>` : ""}</span>`;
}
