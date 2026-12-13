# Approach v2: verdicts, anatomies and a flag for smallbiz. Figures from the existing reviewed bodies.
import json
P = "data/threads/smallbiz.json"; d = json.load(open(P)); N = {n["id"]: n for n in d["nodes"]}
d["qs"] = [
 {"id": "sbq1", "kind": "facts", "q": "Are more startups being founded by one person?",
  "level": "unknown", "says": "Rising on one platform's data",
  "basis": "Carta, which runs equity software for startups, reports the share of new US startups with a single founder rose from 23.7% in 2019 to 36.3% in the first half of 2025. Both reports use Carta's own platform data, and neither covers small businesses in general. No independent count is on the map.",
  "change": "Census or other independent data on solo-founded businesses.",
  "src": ["carta_solo25", "carta_owner26"], "moves": {"sb0": "partly"}, "checked": "2026-12"},
 {"id": "sbq2", "kind": "facts", "q": "Is AI the reason more founders start alone?",
  "level": "unknown", "says": "Unknown",
  "basis": "Carta's authors suggest AI lets one person get more done, but the report doesn't measure it. Solo-led startups were 30% of new startups in 2024 but got 14.7% of money raised in priced rounds that year.",
  "change": "Studies linking founders' AI use to starting alone.",
  "src": ["carta_solo25"], "moves": {"sb0": "partly"}, "checked": "2026-12"},
 {"id": "sbq3", "kind": "facts", "q": "Did demand for easily automated freelance work fall after ChatGPT?",
  "level": "leans", "says": "Leans yes",
  "basis": "A study in Management Science found demand for easily automated writing and coding jobs on online freelance platforms fell sharply after ChatGPT arrived.",
  "quality": "one peer-reviewed study of online platforms",
  "change": "Other platform studies finding no drop in automatable work.",
  "src": ["mgmtsci"], "indep": ["mgmtsci"], "moves": {"sb1": "fits", "sb1a": "partly"}, "checked": "2026-12"},
 {"id": "sbq4", "kind": "facts", "q": "Are higher-value freelance contracts growing as cheap work shrinks?",
  "level": "unknown", "says": "Unknown",
  "basis": "Upwork's own research on its platform found high-value contracts did better while cheap, repetitive work shrank. Upwork runs the marketplace, and no independent study on the map checks it.",
  "change": "Independent platform data on contract values since 2022.",
  "src": ["upwork"], "moves": {"sb1a": "fits"}, "checked": "2026-12"},
 {"id": "sbq5", "kind": "facts", "q": "Is business use of AI models concentrated in a few providers?",
  "level": "leans", "says": "Leans yes",
  "basis": "A World Economic Forum piece reports that three providers handle about 88% of US business use of AI through their APIs.",
  "quality": "one secondary report",
  "change": "Market data showing business AI use spread across many providers.",
  "src": ["open_wef"], "indep": ["open_wef"], "moves": {"sb2": "fits"}, "checked": "2026-12"},
 {"id": "sbq7", "kind": "values", "q": "Is cheaper, more crowded work a gain or a loss for small businesses?",
  "level": "values", "says": "Values question", "moves": {"sb1": "fits", "sb1a": "fits", "sb0": "partly"}},
]
N["sb1a"]["q"] = "sbq4"  # sb2a: no evidence question; no source on the map covers open-model use by small firms
N["sb1a"]["flags"] = [{"f": "self-graded", "why": "Upwork's findings about high-value work on its own marketplace come from Upwork."}]
def an(k, v, vx, a, f, ch, p=None):
    N[k]["an"] = {"v": v, "vx": vx, "a": a, "f": f, "ch": ch}
    if p: N[k]["an"]["p"] = p
an("sb0", ["access", "autonomy"], "More people should be able to start something of their own.",
   [{"t": "Cheaper tools keep their value when everyone has them", "hit": "sb1"},
    {"t": "Founders keep control rather than depend on platforms", "hit": "sb2"}],
   [{"t": "Solo-founder share of new US startups rose from 23.7% to 36.3%", "q": "sbq1"},
    {"t": "Solo-led startups got 14.7% of 2024 priced-round money", "q": "sbq2"}],
   "Independent data showing no rise in businesses started alone.")
an("sb1", ["livelihood", "fairness"], "Cheaper work can mean lower pay for people who do it.",
   [{"t": "Lower prices mostly hurt the people doing the work", "hit": "sb1a"}],
   [{"t": "Demand for automatable writing and coding jobs fell after ChatGPT", "q": "sbq3"}],
   "Evidence that freelancers' total earnings held up after ChatGPT.")
an("sb1a", ["progress", "creativity"], "Judgment about what to build is what's worth paying for.",
   [{"t": "People losing cheap work can move to higher-value work"}],
   [{"t": "Upwork reports high-value contracts did better on its platform", "q": "sbq4"}],
   "Independent data showing high-value work isn't growing.")
an("sb2", ["autonomy", "fairness"], "Small firms shouldn't depend on a few powerful suppliers.",
   [{"t": "Providers will use their position to raise prices", "hit": "sb2a"}],
   [{"t": "Three providers handle about 88% of US business AI use", "q": "sbq5"}],
   "Evidence of easy switching and steady prices among AI providers.")
an("sb2a", ["autonomy", "access"], "Keep real alternatives open for smaller players.",
   [{"t": "Small firms can run or host open models"}],
   [],
   "Evidence that open models fall far behind or are too hard to run.",
   p=[{"t": "Open models will stay close enough to the best closed ones"}])
for k in N:
    for part in ("a", "p", "f"):
        for x in N[k].get("an", {}).get(part, []): assert len(x["t"].split()) <= 15, (k, x["t"])
json.dump(d, open(P, "w"), indent=1, ensure_ascii=False); open(P, "a").write("\n"); print("ok")
