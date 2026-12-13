# Approach v2: verdicts and anatomies for power. Figures from the existing reviewed bodies.
import json
P = "data/threads/power.json"; d = json.load(open(P)); N = {n["id"]: n for n in d["nodes"]}
d["qs"] = [
 {"id": "pwq1", "kind": "facts", "q": "Are AI spending and market value concentrated in a few firms?",
  "level": "leans", "says": "Leans yes",
  "basis": "After mid-2026 earnings, Microsoft, Alphabet, Amazon and Meta were expected to spend about $760 billion on capital investment in 2026, up from $413 billion in 2025. Axios counted the eight largest companies at nearly half the S&P 500's value early in 2026. A Jefferies report put the four biggest cloud companies and Nvidia at 24.7% in 2026, down from a record 27.4% in November 2025.",
  "quality": "market data from analysts and press; shares shift with prices",
  "change": "AI spending and market value spreading across many more firms.",
  "src": ["statista_capex_q2", "conc", "jefferies_share"], "indep": ["statista_capex_q2", "conc"],
  "moves": {"k0": "fits", "k1": "partly"}, "checked": "2026-12"},
 {"id": "pwq2", "kind": "facts", "q": "Are downloadable open models close behind the best closed ones?",
  "level": "leans", "says": "Leans yes, about four months behind",
  "basis": "Epoch AI found that since January 2026 the strongest open-weight models have trailed the top closed models by an average of four months on its capabilities index.",
  "quality": "one research group's index",
  "change": "The gap between open and closed models widening sharply.",
  "src": ["epoch_open"], "indep": ["epoch_open"], "moves": {"k1": "fits", "k1a": "partly"}, "checked": "2026-12"},
 {"id": "pwq3", "kind": "facts", "q": "Is AI getting cheaper to use?",
  "level": "leans", "says": "Leans yes for a given level; frontier costs rising",
  "basis": "Gundlach and colleagues found the price of reaching a given benchmark score dropped roughly 5 to 10 times a year for frontier models. The same study finds the price of running frontier models rising by 3 to 18 times a year.",
  "quality": "one study of benchmark prices",
  "change": "Prices for a given level of capability rising.",
  "src": ["gundlach"], "indep": ["gundlach"], "moves": {"k1": "partly", "k1a": "partly"}, "checked": "2026-12"},
 {"id": "pwq4", "kind": "facts", "q": "Is the federal government moving to block state AI laws?",
  "level": "leans", "says": "Leans yes, with pushback",
  "basis": "A December 2025 executive order set up a Justice Department task force to challenge state AI laws, as described by Ropes & Gray and Loyola University. Earlier, the Senate voted 99 to 1 against a blanket ban on state AI rules.",
  "quality": "documented legal actions; outcomes still pending",
  "change": "Courts or Congress ending the federal challenge to state laws.",
  "src": ["ropes", "luc", "cap"], "indep": ["ropes", "luc", "cap"],
  "moves": {"k1a": "fits", "k1a1": "partly"}, "checked": "2026-12"},
 {"id": "pwq5", "kind": "facts", "q": "Can antitrust law still reach the largest tech firms?",
  "level": "leans", "says": "Leans yes, so far modestly",
  "basis": "A federal judge ruled that Google illegally monopolized search and in September 2025 set remedies, including limits on its contracts for search and AI apps. Bloomberg Law described them as modest; Google avoided a forced sale of Chrome, and the Justice Department and states appealed in February 2026.",
  "quality": "one major case, under appeal",
  "change": "Courts overturning the Google ruling or remedies.",
  "src": ["bgov_google_appeal26"], "indep": ["bgov_google_appeal26"], "moves": {"k2": "fits", "k2a": "partly"}, "checked": "2026-12"},
 {"id": "pwq6", "kind": "prediction", "q": "Will today's leading AI firms escape the correction past giants faced?",
  "level": "unknown", "says": "Unknown",
  "basis": "A JPMorgan analysis, described by EconoFact, estimated AI-related stocks made up about 75% of S&P 500 returns from November 2022 to September 2025, which raises the cost of reining them in. But antitrust has reached Google, and the outcome of current cases is pending.",
  "change": "Major antitrust or regulatory action against AI's leading firms succeeding, or failing.",
  "src": ["econofact_ai_sp", "bgov_google_appeal26"], "moves": {"k2a": "fits", "k2": "partly", "k0": "partly"}, "checked": "2026-12"},
 {"id": "pwq7", "kind": "values", "q": "Is one national AI standard a fair replacement for state rules?",
  "level": "values", "says": "Values question", "moves": {"k1a1": "fits", "k1a": "partly"}},
]
N["k2a"]["q"] = "pwq6"
def an(k, v, vx, a, f, ch, p=None):
    N[k]["an"] = {"v": v, "vx": vx, "a": a, "f": f, "ch": ch}
    if p: N[k]["an"]["p"] = p
an("k0", ["fairness", "accountability"], "Power shouldn't pool in a few unaccountable firms.",
   [{"t": "Money and market value turn into power over people", "hit": "k1"},
    {"t": "This concentration won't be corrected as past ones were", "hit": "k2"}],
   [{"t": "Four firms expected about $760 billion of 2026 capital spending", "q": "pwq1"},
    {"t": "Eight largest firms were nearly half the S&P 500", "q": "pwq1"}],
   "AI value and capacity spreading across many firms.")
an("k1", ["progress", "access"], "Competition and cheap access keep power in check.",
   [{"t": "Open models and falling prices limit what giants can do", "hit": "k1a"}],
   [{"t": "Open models trail the top closed ones by about four months", "q": "pwq2"},
    {"t": "A given benchmark score gets 5 to 10 times cheaper a year", "q": "pwq3"}],
   "The open-model gap widening or prices for capability rising.")
an("k1a", ["fairness", "accountability"], "A few rivals at the top is still concentration.",
   [{"t": "Frontier costs keep the field to a few players", "hit": "k1a1"}],
   [{"t": "A 2025 executive order created a task force against state AI laws", "q": "pwq4"},
    {"t": "Running frontier models gets 3 to 18 times pricier a year", "q": "pwq3"}],
   "Many new players building frontier models.")
an("k1a1", ["fairness", "autonomy"], "One clear national rule can be fair to everyone.",
   [{"t": "A national standard would be as strong as state laws"}],
   [{"t": "The Senate voted 99 to 1 against a blanket ban on state rules", "q": "pwq4"}],
   "A federal standard that weakens protections states had.")
an("k2", ["progress", "accountability"], "Trust the law to correct dominant firms over time.",
   [{"t": "Antitrust tools work as well on AI firms", "hit": "k2a"}],
   [{"t": "A judge found Google illegally monopolized search", "q": "pwq5"}],
   "Antitrust cases against AI's leaders failing.")
an("k2a", ["accountability", "fairness"], "Concentrated power can protect itself from checks.",
   [{"t": "Control of information weakens political checks"}],
   [{"t": "AI stocks made about 75% of S&P 500 returns, Nov 2022 to Sept 2025", "q": "pwq6"}],
   "Antitrust or regulators reining in AI's leading firms.",
   p=[{"t": "The usual correction may not come on schedule"}])
for k in N:
    for part in ("a", "p", "f"):
        for x in N[k].get("an", {}).get(part, []): assert len(x["t"].split()) <= 15, (k, x["t"])
json.dump(d, open(P, "w"), indent=1, ensure_ascii=False); open(P, "a").write("\n"); print("ok")
