# Approach v2: verdicts, anatomies and flags for labor. Figures from the existing reviewed bodies (no new sources).
import json
P = "data/threads/labor.json"; d = json.load(open(P)); N = {n["id"]: n for n in d["nodes"]}
d["qs"] = [
 {"id": "lq1", "kind": "facts", "q": "Have some AI data workers faced harmful conditions?",
  "level": "settled", "says": "Yes, in documented cases",
  "basis": "TIME's 2023 investigation found Kenyan workers labeling violent and sexual text for an OpenAI contractor for about $1.32 to $2 an hour; four said the work left them mentally scarred. In April 2026 Sama said more than 1,000 Kenyan workers would be laid off after Meta ended its contract, and a Kenyan court ruled for 187 former moderators in a procedural step of their case. Companies dispute parts of these accounts.",
  "quality": "investigative reporting, court records and worker accounts; cases, not rates",
  "change": "Evidence that the documented accounts were false.",
  "src": ["time_sama", "ap_sama_layoffs", "allafrica_meta26", "bhrrc_sama"], "indep": ["time_sama", "ap_sama_layoffs"],
  "moves": {"l0": "fits", "l1a": "fits"}, "checked": "2026-12"},
 {"id": "lq2", "kind": "facts", "q": "How common are harsh conditions in AI data work?",
  "level": "unknown", "says": "Unknown",
  "basis": "The evidence is a set of cases and one workers' association of about 1,100 members in Kenya. No source on the map surveys conditions across AI data work as a whole.",
  "change": "Broad surveys of pay, hours and mental-health support across AI data-work firms and countries.",
  "src": ["wageindicator_dla26", "fairwork"], "moves": {"l0": "partly", "l1": "partly", "l1a": "partly"}, "checked": "2026-12"},
 {"id": "lq3", "kind": "facts", "q": "Does AI data work pay better than workers' local alternatives?",
  "level": "unknown", "says": "Unknown; no wage comparison on the map",
  "basis": "Reporting says many young Kenyans seek these jobs amid high unemployment, but no source on the map compares the pay with local alternatives.",
  "change": "Wage data comparing AI data work with similar local jobs.",
  "src": ["kenya"], "moves": {"l1": "fits"}, "checked": "2026-12"},
 {"id": "lq4", "kind": "values", "q": "Does pay above local alternatives excuse risky work without protections?",
  "level": "values", "says": "Values question", "moves": {"l1": "fits", "l1a": "fits"}},
 {"id": "lq5", "kind": "values", "q": "Is a problem shared by many industries a reason to tolerate it in AI?",
  "level": "values", "says": "Values question", "moves": {"l2": "fits", "l2a": "fits"}},
]
def an(k, v, vx, a, f, ch, p=None):
    N[k]["an"] = {"v": v, "vx": vx, "a": a, "f": f, "ch": ch}
    if p: N[k]["an"]["p"] = p
an("l0", ["fairness", "human dignity", "accountability"], "Companies answer for how their supply chains treat workers.",
   [{"t": "The documented cases reflect a wider pattern", "hit": "l1"}, {"t": "AI firms can fix conditions they outsource", "hit": "l2"}],
   [{"t": "Kenyan workers labeled violent text for about $1.32 to $2 an hour", "q": "lq1"}],
   "Broad surveys showing harsh conditions are rare in AI data work.")
an("l1", ["livelihood", "access"], "A job that beats the alternatives is worth having.",
   [{"t": "Pay is the main thing that matters to workers", "hit": "l1a"}],
   [{"t": "Many young Kenyans seek these jobs amid high unemployment"}],
   "Wage data showing the jobs pay no better than local alternatives.")
N["l1"]["flags"] = [{"f": "overstated", "why": "No source on the map compares the pay with local alternatives."}]
an("l1a", ["human dignity", "care for the vulnerable"], "No pay level makes unprotected trauma acceptable.",
   [{"t": "Better protection is affordable within the work"}],
   [{"t": "Sama said more than 1,000 Kenyan workers would be laid off", "q": "lq1"},
    {"t": "Kenya has no law specific to data-labeling work"}],
   "Evidence that workers rank pay far above protection.")
an("l2", ["fairness", "progress"], "Fix labor standards everywhere rather than single out one industry.",
   [{"t": "AI data work is no worse than other low-paid work", "hit": "l2a"}],
   [{"t": "Nearly 300 million workers earn under $3 a day, per the ILO"}],
   "Evidence that AI data work is worse than comparable jobs.")
an("l2a", ["fairness", "accountability"], "A common wrong is still a wrong.",
   [{"t": "Fair pay would cost AI companies little"}],
   [{"t": "Kenyan data workers have organized to press for standards"}],
   "Figures showing fair pay would be costly for AI companies.")
N["l2a"]["flags"] = [{"f": "overstated", "why": "It says fair pay would cost AI companies little without figures, which the move admits."}]
for k in N:
    for part in ("a", "p", "f"):
        for x in N[k].get("an", {}).get(part, []): assert len(x["t"].split()) <= 15, (k, x["t"])
json.dump(d, open(P, "w"), indent=1, ensure_ascii=False); open(P, "a").write("\n"); print("ok")
