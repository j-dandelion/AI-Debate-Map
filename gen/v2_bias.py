# Approach v2: verdicts and anatomies for bias. Figures from the existing reviewed bodies (no new sources). No flags: none earned.
import json
P = "data/threads/bias.json"; d = json.load(open(P)); N = {n["id"]: n for n in d["nodes"]}
d["qs"] = [
 {"id": "bq1", "kind": "facts", "q": "Do AI hiring tools in real use produce racially unequal outcomes?",
  "level": "leans", "says": "Leans yes, in the cases studied",
  "basis": "In May 2026, Stanford researchers studying one hiring vendor's recommendations across many employers found substantial racial disparities, with significant adverse impact on Black and Asian applicants. Earlier lab tests, such as a 2024 University of Washington study, found language models favored white-associated names 85% of the time and Black-associated names 9%.",
  "quality": "one real-world study of one vendor, plus lab tests on older models",
  "change": "Audits across several vendors finding no adverse impact, or less than human screeners.",
  "src": ["hai_hiring_2026", "uw_bias"], "indep": ["hai_hiring_2026", "uw_bias"],
  "moves": {"b0": "fits", "b2": "partly", "b2a": "fits"}, "checked": "2026-12"},
 {"id": "bq2", "kind": "facts", "q": "Have newer language models stopped favoring White applicants in resume tests?",
  "level": "leans", "says": "Leans yes, with some gaps now the other way",
  "basis": "A June 2026 preprint tested 14 models released from 2023 to 2026: the 2023 model favored White candidates by about 2 points, and every model from 2024 on showed no racial gap or a gap favoring Black candidates, of up to 3 points.",
  "quality": "one preprint, not yet peer reviewed, on a standard resume test rather than real use",
  "change": "Other audits of current models finding a gap favoring White applicants.",
  "src": ["llm_hire_audit26"], "indep": ["llm_hire_audit26"],
  "moves": {"b0": "partly", "b2": "fits", "b2a": "partly"}, "checked": "2026-12"},
 {"id": "bq3", "kind": "facts", "q": "Are hiring AI tools independently audited in practice?",
  "level": "leans", "says": "Leans no",
  "basis": "New York City's Local Law 144 appears to be the only US rule requiring independent bias audits, and Bloomberg Law reports most employers concluded it didn't cover them. In December 2025 the New York State Comptroller called the city's enforcement ineffective. Illinois requires notice but no audits.",
  "quality": "legal reporting and one government audit; voluntary private audits are hard to count",
  "change": "Evidence that most employers using hiring AI audit it, voluntarily or under law.",
  "src": ["osc_ll144", "bl_auditlaws", "dla_ll144"], "indep": ["osc_ll144", "bl_auditlaws"],
  "moves": {"b1": "partly", "b1a": "fits", "b1a1": "fits"}, "checked": "2026-12"},
 {"id": "bq4", "kind": "values", "q": "Should AI be used now and fixed later, or proven fair first?",
  "level": "values", "says": "Values question", "moves": {"b1a1": "fits", "b2a": "fits"}},
 {"id": "bq5", "kind": "values", "q": "Should AI be judged against perfect fairness or against biased people?",
  "level": "values", "says": "Values question", "moves": {"b0": "fits", "b1": "fits"}},
]
def an(k, v, vx, a, f, ch, p=None):
    N[k]["an"] = {"v": v, "vx": vx, "a": a, "f": f, "ch": ch}
    if p: N[k]["an"]["p"] = p
an("b0", ["fairness", "accountability"], "People shouldn't lose chances because of the group they belong to.",
   [{"t": "Bias in training data carries into decisions", "hit": "b2"}, {"t": "Bias at scale is worse than scattered human bias", "hit": "b1"}],
   [{"t": "One vendor's screening showed adverse impact on Black and Asian applicants", "q": "bq1"}],
   "Real-world audits showing AI screening is fairer than the people it replaces.")
an("b1", ["fairness", "progress"], "A bias you can measure is a bias you can fix.",
   [{"t": "Audits will actually be run", "hit": "b1a"}, {"t": "Human screeners are at least as biased"}],
   [{"t": "Models favored white-associated names 85% of the time in a 2024 test", "q": "bq1"}],
   "Evidence that audited AI stays as biased as unaudited AI.")
an("b1a", ["accountability", "fairness"], "Fairness has to be checked, not just possible.",
   [{"t": "Without rules, companies won't audit", "hit": "b1a1"}],
   [{"t": "New York City's audit law was called ineffectively enforced in 2025", "q": "bq3"},
    {"t": "In one study, people given AI recommendations copied its biases"}],
   "Evidence that voluntary audits are common and acted on.")
an("b1a1", ["accountability", "progress"], "Fix a useful tool with rules rather than give it up.",
   [{"t": "Audit rules can be written and enforced well"}],
   [{"t": "Most employers concluded New York City's law didn't cover them", "q": "bq3"}],
   "Evidence that broader, enforced audit rules still fail to reduce bias.",
   p=[{"t": "Well-enforced audits will make hiring AI fairer than people"}])
an("b2", ["progress", "fairness"], "Judge today's tools on today's evidence.",
   [{"t": "Resume tests reflect how models behave in real hiring", "hit": "b2a"}],
   [{"t": "Every model from 2024 on showed no gap or one favoring Black candidates", "q": "bq2"}],
   "Audits of current models in real use finding a gap favoring White applicants.")
an("b2a", ["fairness", "accountability"], "Each use should prove itself fair where it's used.",
   [{"t": "Benchmarks miss bias that appears in specific settings", "shared": True}],
   [{"t": "One vendor's tool showed racial disparities across many employers", "q": "bq1"}],
   "Evidence that benchmark results predict fairness in real deployments.")
for k in N:
    for part in ("a", "p", "f"):
        for x in N[k].get("an", {}).get(part, []): assert len(x["t"].split()) <= 15, (k, x["t"])
json.dump(d, open(P, "w"), indent=1, ensure_ascii=False); open(P, "a").write("\n"); print("ok")
