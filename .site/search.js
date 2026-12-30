// Lesson search: a keyboard-first overlay ("/" or Ctrl/Cmd+K) over the full text of every lesson. MiniSearch ranks
// one document per section, so a result opens at the passage that matched. The text (search-index.json) is fetched
// the first time the box opens; until it arrives, titles, summaries and key terms answer. Everything runs locally.
import MiniSearch from "./vendor/minisearch.js";

const esc = (s) => String(s).replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));
const fold = (s) => s.toLowerCase().normalize("NFKD").replace(/[\u0300-\u036f]/g, "");
const words = (s) => (fold(s).match(/[a-z0-9]+/g) || []);
// words too common to narrow anything down; with every term required, they would only hide good results
const STOP = new Set("a an and are as at be by can do does for from how in is it of on or the to vs was what when why with".split(" "));

export function buildIndex(content) {
  const docs = [];
  const courses = content.courses.filter((c) => !c.planned);
  for (const c of courses) docs.push({ id: c.id, kind: "course", title: c.title, sub: "Course", text: c.blurb, terms: "" });
  for (const t of Object.values(content.topics)) {
    if (t.status === "outlined") continue;
    const c = t.course && courses.find((x) => x.id === t.course), ch = c && c.chapters.find((x) => x.id === t.chapter);
    docs.push({ id: t.id, kind: "lesson", title: t.title, sub: c ? `${c.title}${ch && ch.title !== c.title ? " · " + ch.title : ""}` : "Overview", text: t.summary || "", terms: (t.glossary || []).map((g) => g.term).join(" ") });
  }
  return docs;
}

// rows: [[page id, heading id, heading, text]] from the content build; null until it has been fetched
export async function buildEngine(docs, rows) {
  const engine = new MiniSearch({
    fields: ["title", "heading", "terms", "summary", "body"],
    storeFields: ["page", "anchor", "heading", "body"],
    processTerm: (t) => { const w = fold(t); return STOP.has(w) ? null : w; }
  });
  const byId = new Map(docs.map((d) => [d.id, d])), first = new Set(), entries = [];
  for (const [page, anchor, heading, body] of rows || []) {
    const d = byId.get(page);
    if (!d) continue;
    const lead = !first.has(page);
    first.add(page);
    entries.push({ id: entries.length, page, anchor, heading, body, title: d.title, terms: lead ? d.terms : "", summary: lead ? d.text : "" });
  }
  for (const d of docs) if (!first.has(d.id)) entries.push({ id: entries.length, page: d.id, anchor: "", heading: "", body: "", title: d.title, terms: d.terms, summary: d.text });
  await engine.addAllAsync(entries, { chunkSize: 250 });
  return { engine, byId };
}

export function search({ engine, byId }, query, limit = 8) {
  const qw = words(query).filter((w) => !STOP.has(w));
  if (!qw.length) return [];
  const options = { combineWith: "AND", boost: { title: 8, heading: 3, terms: 3, summary: 2 }, prefix: (t) => t.length > 1 };
  let hits = engine.search(query, options);
  if (!hits.length) hits = engine.search(query, { ...options, fuzzy: (t) => (t.length > 4 ? 0.2 : false) }); // forgive a typo
  // "transformer" should favour "Transformers" and "The Transformer …": compare without a leading article or plural s
  const bare = (s) => words(s).filter((w) => !STOP.has(w)).map((w) => w.replace(/s$/, "")).join(" ");
  const q = bare(query), best = new Map();
  for (const h of hits) {
    const d = byId.get(h.page), title = bare(d.title);
    const score = h.score * (title === q ? 6 : title.startsWith(q) ? 3 : 1) * (d.kind === "course" ? 1.5 : 1);
    if (!best.has(h.page) || best.get(h.page).score < score) best.set(h.page, { ...d, score, anchor: h.anchor, heading: h.heading, body: h.body, matched: h.terms });
  }
  const ranked = [...best.values()].sort((a, b) => b.score - a.score || a.title.localeCompare(b.title));
  // a course and its landing note share a title: keep only the course
  const courses = new Set(ranked.filter((r) => r.kind === "course").map((r) => r.title));
  return ranked.filter((r) => r.kind === "course" || !courses.has(r.title)).slice(0, limit);
}

// The line under a result: the passage around the first matching word, or the summary, with matches marked
export function snippet(result, query) {
  const terms = [...new Set([...words(query), ...(result.matched || [])])].filter((w) => !STOP.has(w));
  const pattern = terms.length ? new RegExp(`\\b(${terms.join("|")})[a-z0-9]*`, "gi") : null;
  const inBody = pattern && result.body ? result.body.search(pattern) : -1;
  const source = inBody >= 0 ? result.body : result.text;
  const at = inBody >= 0 ? inBody : 0, start = at > 40 ? source.indexOf(" ", at - 40) + 1 : 0;
  let cut = source.slice(start, start + 130);
  if (start + 130 < source.length) cut = cut.replace(/\s+\S*$/, "") + "…";
  if (start > 0) cut = "…" + cut;
  if (!pattern) return esc(cut);
  let out = "", last = 0;
  for (const m of cut.matchAll(pattern)) { out += esc(cut.slice(last, m.index)) + `<mark>${esc(m[0])}</mark>`; last = m.index + m[0].length; }
  return out + esc(cut.slice(last));
}

export function mountSearch({ content, onGo }) {
  const docs = buildIndex(content), root = document.getElementById("search"), input = root.querySelector("input"), list = root.querySelector("ul");
  let results = [], active = 0, opener = null, engine = null, full = false, loading = null;
  // a titles-and-summaries engine first, replaced by the full-text one when the text has arrived
  const load = () => loading || (loading = (async () => {
    engine = await buildEngine(docs, null);
    render();
    try {
      const res = await fetch("/search-index.json");
      if (!res.ok) throw new Error(res.status);
      engine = await buildEngine(docs, await res.json());
      full = true;
    } catch { loading = null; } // offline and never fetched: keep the short index, try again next time
    render();
  })());
  const render = () => {
    const q = input.value.trim();
    results = q && engine ? search(engine, q) : [];
    active = 0;
    list.innerHTML = results.length
      ? results.map((d, i) => `<li role="option" id="sr-${i}" data-i="${i}" aria-selected="${i === active}"><b>${esc(d.title)}</b><small>${esc(d.sub)}${d.heading ? " · " + esc(d.heading) : ""}</small><span>${snippet(d, q)}</span></li>`).join("")
      : `<li class="empty" role="presentation">${!q ? "Type any word or phrase from a lesson." : !full && loading ? "Searching…" : "No lessons match. Try a shorter word."}</li>`;
    input.setAttribute("aria-activedescendant", results.length ? "sr-0" : "");
  };
  const mark = () => { list.querySelectorAll("[role=option]").forEach((li, i) => { li.setAttribute("aria-selected", String(i === active)); if (i === active) li.scrollIntoView({ block: "nearest" }); }); input.setAttribute("aria-activedescendant", results.length ? `sr-${active}` : ""); };
  const open = () => { opener = document.activeElement; root.hidden = false; document.body.classList.add("searching"); input.value = ""; render(); input.focus(); load(); };
  const close = () => { root.hidden = true; document.body.classList.remove("searching"); if (opener && opener.focus) opener.focus(); };
  const go = (d) => { close(); onGo(d); };
  input.addEventListener("input", render);
  input.addEventListener("keydown", (e) => {
    if (e.key === "ArrowDown") { e.preventDefault(); active = Math.min(results.length - 1, active + 1); mark(); }
    else if (e.key === "ArrowUp") { e.preventDefault(); active = Math.max(0, active - 1); mark(); }
    else if (e.key === "Enter" && results[active]) { e.preventDefault(); go(results[active]); }
    else if (e.key === "Escape") { e.preventDefault(); e.stopPropagation(); close(); }
  });
  list.addEventListener("click", (e) => { const li = e.target.closest("[data-i]"); if (li) go(results[+li.dataset.i]); });
  root.addEventListener("click", (e) => { if (e.target === root) close(); });
  addEventListener("keydown", (e) => {
    const typing = e.target.closest && e.target.closest("input, textarea, select, [contenteditable]");
    if ((e.key === "k" && (e.ctrlKey || e.metaKey)) || (e.key === "/" && !typing && !e.ctrlKey && !e.metaKey)) { e.preventDefault(); root.hidden ? open() : close(); }
  }, true);
  document.querySelectorAll("[data-search]").forEach((b) => b.addEventListener("click", open));
  return { open, close };
}
