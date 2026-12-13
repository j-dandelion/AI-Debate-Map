// Loads data/ into one object. Used by build.py (via node) and check.js.
const fs = require("fs"), path = require("path");
module.exports = function load(root = path.join(__dirname, "..")) {
  const rd = f => JSON.parse(fs.readFileSync(path.join(root, "data", f), "utf8"));
  const SRC = rd("sources.json"), AREAS = rd("areas.json"), PERSPECTIVES = rd("perspectives.json"), SUMMARY = rd("summary.json");
  const order = rd("order.json");
  const files = fs.readdirSync(path.join(root, "data/threads")).filter(f => f.endsWith(".json"));
  const all = Object.fromEntries(files.map(f => { const t = rd("threads/" + f); return [t.id, t]; }));
  const ids = [...order.filter(id => all[id]), ...Object.keys(all).filter(id => !order.includes(id)).sort()];
  const THREADS = [], NODES = [];
  for (const id of ids) {
    const t = all[id];
    THREADS.push({ id: t.id, area: t.area, open: t.open, name: t.name, sides: t.sides, lenses: t.lenses || [], balance: t.balance || "", qs: t.qs || [], root: t.nodes[0].id });
    t.nodes.forEach(n => NODES.push(n));
  }
  // Thread lenses come from the perspective inventory (single source of truth)
  for (const p of PERSPECTIVES) for (const tid of p.threads) { const th = THREADS.find(x => x.id === tid); if (th && !th.lenses.includes(p.id)) th.lenses.push(p.id); }
  return { SRC, AREAS, PERSPECTIVES, SUMMARY, THREADS, NODES };
};
