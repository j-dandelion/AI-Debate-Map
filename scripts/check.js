// Validates data/ and prints a balance report.
// Errors (exit 1): broken structure. Warnings: lopsided threads, opening imbalance, stale evidence.
const load = require("./assemble.js");
const { SRC, AREAS, PERSPECTIVES, SUMMARY, THREADS, NODES } = load();
const err = [], warn = [];
const by = {}, par = {}, home = {};
const areaIds = new Set(AREAS.map(a => a.id));
const OPEN = ["against", "for", "question"], KINDS = ["values", "facts", "prediction"];

for (const n of NODES) { if (by[n.id]) err.push("duplicate id " + n.id); by[n.id] = n; }
for (const t of THREADS) {
  if (!areaIds.has(t.area)) err.push(`thread ${t.id}: unknown area ${t.area}`);
  if (!OPEN.includes(t.open)) err.push(`thread ${t.id}: bad open ${t.open}`);
  if (!Array.isArray(t.sides) || t.sides.length !== 2) err.push(`thread ${t.id}: needs two side labels`);
  const walk = id => { if (!by[id]) return err.push(`thread ${t.id}: missing node ${id}`); home[id] = t.id; by[id].n.forEach(walk); };
  walk(t.root);
}
for (const n of NODES) {
  for (const c of n.n) { if (!by[c]) err.push(`missing child ${c} of ${n.id}`); if (par[c]) err.push("two parents: " + c); par[c] = n.id; }
  for (const s of n.src || []) if (!SRC[s]) err.push(`unknown source ${s} in ${n.id}`);
  for (const x of n.xr || []) { if (!by[x.to]) err.push(`cross-link from ${n.id} to missing ${x.to}`); else if (!x.note) err.push(`cross-link from ${n.id} to ${x.to} has no note`); }
  if (!["c", "d", "q"].includes(n.w)) err.push("bad side " + n.id);
  if (n.w === "q" && par[n.id]) err.push("question node must be a thread opening: " + n.id);
  if (n.w !== "q" && ![1, 2, 3].includes(n.s)) err.push("bad strength " + n.id);
  if (!/^\d{4}-\d{2}$/.test(n.checked || "")) err.push("missing checked date (YYYY-MM) " + n.id);
  const end = n.n.length === 0;
  if (end && !(n.cx && n.tk)) err.push("end point missing cx/tk: " + n.id);
  if (end && !KINDS.includes(n.kind)) err.push("end point missing kind: " + n.id);
  if (!end && (n.cx || n.tk || n.kind)) err.push("non-end has cx/tk/kind: " + n.id);
  if (n.by !== undefined && (typeof n.by !== "string" || !n.by.trim())) err.push("'by' must be a non-empty string: " + n.id);
  if (n.body !== undefined && (!Array.isArray(n.body) || !n.body.length || n.body.some(x => typeof x !== "string" || !x.trim()))) err.push("'body' must be a non-empty list of paragraphs: " + n.id);
  if (n.s === 3 && !n.why) err.push("strong move needs a 'why' note: " + n.id);
  if (n.s !== 3 && n.why) err.push("'why' is only for strong moves: " + n.id);
  if (!home[n.id]) err.push("not in any thread: " + n.id);
}
{ // the same page listed under two source keys splits its citations; merge them
  const seen = {};
  for (const [k, v] of Object.entries(SRC)) { const u = String(v.url || "").toLowerCase().replace(/\/+$/, ""); if (seen[u]) warn.push(`sources ${seen[u]} and ${k} have the same URL; merge them`); else seen[u] = k; }
}
{ // approach v2 (docs/approach-v2.md): evidence verdicts per question, move anatomy, argument flags
  const LEVELS = ["settled", "leans", "contested", "unknown", "values"], FITS = ["fits", "partly", "against", "answered"];
  const FLAGS = ["misleading", "overstated", "self-graded", "outdated", "narrow"];
  const VALUES = ["safety", "fairness", "livelihood", "autonomy", "privacy", "truth", "accountability", "care for the vulnerable", "human dignity", "creativity", "progress", "access", "the environment"];
  const qById = Object.create(null), short = (t, where) => { if (typeof t !== "string" || !t.trim()) err.push(`${where}: empty text`); else if (t.split(/\s+/).length > 15) err.push(`${where}: over 15 words`); };
  for (const t of THREADS) for (const q of t.qs) {
    const w = `thread ${t.id} question ${q.id}`;
    if (!q.id || qById[q.id]) err.push(`${w}: missing or duplicate id`); qById[q.id] = { q, t: t.id };
    if (!KINDS.includes(q.kind)) err.push(`${w}: kind must be values, facts or prediction`);
    if (!LEVELS.includes(q.level)) err.push(`${w}: level must be one of ${LEVELS.join(", ")}`);
    if ((q.kind === "values") !== (q.level === "values")) err.push(`${w}: a values question takes level "values", and only it does`);
    for (const k of ["q", "says"]) if (typeof q[k] !== "string" || !q[k].trim()) err.push(`${w}: needs '${k}'`);
    if (q.kind !== "values") {
      for (const k of ["basis", "change"]) if (typeof q[k] !== "string" || !q[k].trim()) err.push(`${w}: needs '${k}'`);
      if (!Array.isArray(q.src) || !q.src.length) err.push(`${w}: needs sources`);
      if (!/^\d{4}-\d{2}$/.test(q.checked || "")) err.push(`${w}: needs checked (YYYY-MM)`);
      if (q.kind === "prediction" && !/^\d{4}-\d{2}$/.test(q.by || "")) err.push(`${w}: a prediction needs a check-by month (by: YYYY-MM)`);
    }
    for (const s of q.src || []) if (!SRC[s]) err.push(`${w}: unknown source ${s}`);
    for (const s of q.indep || []) if (!(q.src || []).includes(s)) err.push(`${w}: indep source ${s} isn't in src`);
    if (["settled", "leans"].includes(q.level) && !(q.indep || []).length) err.push(`${w}: a ${q.level} verdict needs at least one independent source (indep)`);
    for (const [id, fit] of Object.entries(q.moves || {})) {
      if (home[id] !== t.id) err.push(`${w}: move ${id} isn't in this debate`);
      if (!FITS.includes(fit)) err.push(`${w}: move ${id} has fit '${fit}' (use ${FITS.join(", ")})`);
      if (["settled", "leans"].includes(q.level) && fit === "against" && by[id] && by[id].s === 3) err.push(`${w}: ${id} is rated strong but runs against a ${q.level} verdict (rubric test 4, fit)`);
      if (fit === "answered" && q.level === "values") err.push(`${w}: only an evidence verdict can mark a move answered`);
    }
  }
  for (const n of NODES) {
    if (n.q !== undefined) {
      if (n.n.length) err.push(`'q' is only for end points: ${n.id}`);
      else if (!qById[n.q] || qById[n.q].t !== home[n.id]) err.push(`end point ${n.id} points to unknown question ${n.q}`);
      else if (!["facts", "prediction"].includes(n.kind)) err.push(`end point ${n.id} points to question ${n.q}; only facts or prediction end points can`);
      else if (qById[n.q].q.kind === "values") err.push(`end point ${n.id} points to values question ${n.q}; only evidence questions can be followed`);
    }
    for (const f of n.flags || []) { if (!FLAGS.includes(f.f)) err.push(`unknown flag '${f.f}' on ${n.id}`); if (!f.why) err.push(`flag '${f.f}' on ${n.id} needs a 'why'`); }
    const a = n.an; if (!a) continue;
    const w = "anatomy of " + n.id;
    for (const v of a.v || []) if (!VALUES.includes(v)) err.push(`${w}: value '${v}' isn't on the list in docs/approach-v2.md`);
    const below = new Set(); const walk = id => by[id] && by[id].n.forEach(c => { below.add(c); walk(c); }); walk(n.id);
    (a.a || []).forEach((x, i) => { short(x.t, `${w} assumption ${i + 1}`); if (x.hit && !below.has(x.hit)) err.push(`${w}: assumption ${i + 1} is challenged by ${x.hit}, which isn't a reply below it`); if (x.shared !== undefined && typeof x.shared !== "boolean") err.push(`${w}: 'shared' must be true or false`); });
    (a.p || []).forEach((x, i) => { short(x.t, `${w} prediction ${i + 1}`); if (x.by && !/^\d{4}$/.test(String(x.by))) err.push(`${w}: prediction ${i + 1} 'by' must be a year`); });
    (a.f || []).forEach((x, i) => { short(x.t, `${w} fact ${i + 1}`); if (x.q && (!qById[x.q] || qById[x.q].t !== home[n.id])) err.push(`${w}: fact ${i + 1} points to unknown question ${x.q}`); });
    if (a.ch !== undefined && (typeof a.ch !== "string" || !a.ch.trim())) err.push(`${w}: 'ch' must be text`);
    if (a.vx !== undefined && typeof a.vx !== "string") err.push(`${w}: 'vx' must be text`);
  }
}
for (const p of PERSPECTIVES) for (const t of p.threads || []) if (!THREADS.find(x => x.id === t)) err.push(`perspective ${p.id}: unknown thread ${t}`);
for (const e of [...SUMMARY.exposed, ...SUMMARY.weak]) if (!by[e[2]]) err.push("summary points to missing " + e[2]);

// Balance report
const pad = (s, k) => String(s).padEnd(k);
console.log(pad("thread", 14) + pad("open", 9) + pad("moves", 7) + pad("strong c/d", 12) + "last word c/d");
for (const t of THREADS) {
  const ids = Object.keys(home).filter(i => home[i] === t.id).map(i => by[i]);
  const followsEvidence = n => { const q = THREADS.find(x => x.id === t.id).qs.find(x => x.id === n.q); return q && ["settled", "leans"].includes(q.level); };
  const ends = ids.filter(n => !n.n.length && !followsEvidence(n)); // end points tied to a leans or settled verdict follow the evidence, not the balance rule
  const lc = ends.filter(n => n.w === "c").length, ld = ends.filter(n => n.w === "d").length;
  const sc = ids.filter(n => n.w === "c" && n.s === 3).length, sd = ids.filter(n => n.w === "d" && n.s === 3).length;
  console.log(pad(t.id, 14) + pad(t.open, 9) + pad(ids.length, 7) + pad(`${sc}/${sd}`, 12) + `${lc}/${ld}`);
  if (ends.length >= 3 && Math.max(lc, ld) / ends.length > 0.75 && !t.balance)
    warn.push(`${t.id}: one side has the last word in ${Math.max(lc, ld)} of ${ends.length} branches; add a reply or a "balance" note explaining why`);
}
{ // cross-debate links: every debate should connect to at least one other, and a link should be argued from both sides when it can be
  const deg = {}, dir = new Set();
  for (const n of NODES) for (const x of n.xr || []) { const a = home[n.id], b = home[x.to]; if (a === b) continue; dir.add(a + ">" + b); deg[a] = (deg[a] || 0) + 1; deg[b] = (deg[b] || 0) + 1; }
  const pairs = new Set([...dir].map(k => k.split(">").sort().join("|")));
  const oneWay = [...pairs].filter(k => { const [a, b] = k.split("|"); return !(dir.has(a + ">" + b) && dir.has(b + ">" + a)); }).length;
  for (const n of NODES) for (const x of n.xr || []) { if (home[n.id] !== home[x.to] && !(by[x.to].xr || []).some(y => y.to === n.id)) err.push(`cross-link ${n.id} -> ${x.to} has no link back from ${x.to} (links between debates must run both ways)`); }
  for (const t of THREADS) if (!deg[t.id]) warn.push(`${t.id}: no links to other debates`);
  console.log(`\ncross-debate links: ${pairs.size} (${pairs.size - oneWay} two-way, ${oneWay} one-way)`);
}
const ends = NODES.filter(n => !n.n.length);
const ops = OPEN.map(o => THREADS.filter(t => t.open === o).length);
console.log(`\n${NODES.length} moves, ${THREADS.length} threads, ${ends.length} end points, ${Object.keys(SRC).length} sources`);
console.log(`openings: against ${ops[0]}, for ${ops[1]}, question ${ops[2]}`);
console.log(`strong: c ${NODES.filter(n => n.w === "c" && n.s === 3).length}/${NODES.filter(n => n.w === "c").length}, d ${NODES.filter(n => n.w === "d" && n.s === 3).length}/${NODES.filter(n => n.w === "d").length}`);
console.log(`last word: c ${ends.filter(n => n.w === "c").length}, d ${ends.filter(n => n.w === "d").length}`);
{ // the same question asked in two debates should carry the same verdict
  const seen = Object.create(null), norm = x => String(x || "").toLowerCase().replace(/[^a-z0-9]+/g, " ").trim();
  for (const t of THREADS) for (const q of t.qs) (seen[norm(q.q)] = seen[norm(q.q)] || []).push(`${t.id} ${q.id} (${q.level})`);
  for (const k in seen) { const l = seen[k]; if (l.length > 1 && new Set(l.map(x => x.split("(")[1])).size > 1) warn.push(`same question, different verdicts: ${l.join(", ")}`); } }
{ const qs = THREADS.flatMap(t => t.qs), lv = l => qs.filter(q => q.level === l).length;
  console.log(`evidence verdicts: ${qs.length} questions in ${THREADS.filter(t => t.qs.length).length} debates (strong consensus ${lv("settled")}, leans ${lv("leans")}, contested ${lv("contested")}, unknown ${lv("unknown")}, values ${lv("values")}); anatomies ${NODES.filter(n => n.an).length}/${NODES.length}; end points following a verdict ${NODES.filter(n => n.q).length}`); }
const deep = NODES.filter(n => n.body), words = n => (n.body || []).join(" ").split(/\s+/).length;
const firstTwo = NODES.filter(n => !par[n.id] || !par[par[n.id]]);
console.log(`depth: ${deep.length}/${NODES.length} moves have an in-depth body (${Math.round(deep.length / NODES.length * 100)}%); openings and first replies: ${firstTwo.filter(n => n.body).length}/${firstTwo.length}`);
const contrast = deep.filter(n => (n.body.join(" ").match(/[a-z')], not (?!only|just|merely|yet|all |every|always|even|necessarily|until|because|a lot|that )/g) || []).length > 2);
if (contrast.length) warn.push(`${contrast.length} bodies use "X, not Y" more than twice (reads as machine-written): ${contrast.map(n => n.id).join(", ")}`);
const thin = deep.filter(n => words(n) < 80);
if (thin.length) warn.push(`${thin.length} in-depth bodies are under 80 words: ${thin.map(n => n.id).join(", ")}`);
const full = THREADS.filter(t => Object.keys(home).filter(i => home[i] === t.id).every(i => by[i].body)).map(t => t.id);
if (full.length) console.log(`fully deepened debates: ${full.join(", ")}`);
const sided = ops[0] + ops[1];
if (sided && Math.max(ops[0], ops[1]) / sided > 0.6) warn.push(`openings lean one way: ${ops[0]} against vs ${ops[1]} for (limit 60%)`);
const now = new Date(), stale = NODES.filter(n => { const [y, m] = (n.checked || "0-0").split("-").map(Number); return (now.getFullYear() - y) * 12 + now.getMonth() + 1 - m > 6; });
if (stale.length) warn.push(`${stale.length} moves have evidence last checked over 6 months ago: ${stale.slice(0, 8).map(n => n.id).join(", ")}${stale.length > 8 ? "…" : ""}`);
const missing = PERSPECTIVES.filter(p => p.status === "missing");
if (missing.length) warn.push(`${missing.length} perspectives still missing: ${missing.map(p => p.id).join(", ")}`);

if (warn.length) console.log("\nWARNINGS:\n- " + warn.join("\n- "));
if (err.length) { console.error("\nERRORS:\n- " + err.join("\n- ")); process.exit(1); }
console.log("\nOK");
