# Approach v2: verdicts and anatomies for productivity. New 2026 firm-level sources in
# research/notes/productivity-firm-evidence-2026-12-13.md.
import json
S = json.load(open("data/sources.json"))
for k, t, u in [
 ("nber_firmdata26", "NBER: Yotzov, Barrero, Bloom et al., Firm Data on AI (working paper 34836, Feb 2026, revised Oct 2026)", "https://www.nber.org/papers/w34836"),
 ("statcan_aiprod26", "Statistics Canada: Artificial intelligence adoption and productivity in Canadian firms (Apr 2026)", "https://www150.statcan.gc.ca/n1/en/pub/36-28-0001/2026004/article/00002-eng.htm"),
 ("bis_aiprod26", "BIS Working Paper 1325: Aldasoro et al., AI adoption, productivity and employment, evidence from European firms (Jan 2026)", "https://www.bis.org/publications/working-paper-1325-ai-adoption-productivity-and-employment-evidence-european-firms.pdf")]:
    assert k not in S and all(v["url"] != u for v in S.values()), k
    S[k] = {"title": t, "url": u}
P = "data/threads/productivity.json"; d = json.load(open(P)); N = {n["id"]: n for n in d["nodes"]}
d["qs"] = [
 {"id": "prq1", "kind": "facts", "q": "Does AI help raise individual workers' output on measured tasks?",
  "level": "leans", "says": "Leans yes, for some tasks",
  "basis": "A staged rollout to 5,179 support agents raised issues resolved per hour by about 14%, and a randomized trial cut writing time by about 40%. But in METR's early-2025 trial, experienced developers took 19% longer with AI; METR's 2026 update says they are probably faster with newer tools but calls its own measurement unreliable.",
  "quality": "one large field study and one randomized trial on short tasks; mixed results for experienced coders",
  "change": "Large trials across many kinds of work finding no gain.",
  "src": ["genai_work", "noy_zhang", "metr", "metr_uplift26"], "indep": ["genai_work", "noy_zhang"],
  "moves": {"pd0": "fits", "pd1": "partly"}, "checked": "2026-12"},
 {"id": "prq2", "kind": "facts", "q": "Do less experienced workers gain the most?",
  "level": "leans", "says": "Leans yes, in the studies so far",
  "basis": "In the support study, novice and low-skilled agents gained about 34%, with little change for the most experienced. In the writing trial, weaker writers gained most. METR's experienced developers were slowed in early 2025.",
  "quality": "a few studies of particular jobs",
  "change": "Studies in other jobs where experts gain more than beginners.",
  "src": ["genai_work", "noy_zhang", "metr"], "indep": ["genai_work", "noy_zhang"],
  "moves": {"pd1": "fits", "pd1a": "fits", "pd0": "partly"}, "checked": "2026-12"},
 {"id": "prq3", "kind": "facts", "q": "Have AI's gains shown up as large company-wide productivity so far?",
  "level": "leans", "says": "Leans no: small so far",
  "basis": "In a 2026 NBER survey of nearly 9,000 executives in seven countries, firms said AI raised annual labor productivity growth by 0.2% over three years, and expected 0.6% a year next. Statistics Canada found no significant link between AI adoption and productivity once firms' prior productivity and other investments were accounted for. A BIS study of over 12,000 European and US firms found a 4% higher productivity level from adoption, mostly in medium and large firms.",
  "quality": "executive surveys and firm data from 2025 to 2026; early in adoption",
  "change": "Firm data showing large, broad productivity gains from AI adoption.",
  "src": ["nber_firmdata26", "statcan_aiprod26", "bis_aiprod26", "mit95", "faros_paradox"],
  "indep": ["nber_firmdata26", "statcan_aiprod26", "bis_aiprod26"],
  "moves": {"pd0": "partly", "pd2": "fits", "pd1a1": "fits", "pd2a": "partly"}, "checked": "2026-12"},
 {"id": "prq4", "kind": "prediction", "q": "Will bigger company-level gains arrive once firms reorganize?",
  "level": "unknown", "says": "Unknown",
  "basis": "The J-curve model says early statistics can understate gains while firms invest in reorganizing. Executives in the 2026 NBER survey expect a larger boost, and Statistics Canada and the BIS link gains to complementary investments. Expectations aren't results, and a delay can't yet be told apart from gains that stay small.",
  "change": "Measured productivity rising at firms that have reorganized around AI.",
  "src": ["jcurve", "nber_firmdata26", "statcan_aiprod26", "bis_aiprod26"], "moves": {"pd2a": "fits", "pd2": "partly"}, "checked": "2026-12"},
 {"id": "prq5", "kind": "facts", "q": "Does more AI-written code slow review and raise defects?",
  "level": "unknown", "says": "Unknown",
  "basis": "Faros AI's 2025 and 2026 reports find longer reviews and more bugs or incidents alongside more merged code at heavy AI users. Faros sells developer analytics, its data shows correlations rather than causes, and the 2026 figures come from a press summary. No independent study on the map tests it.",
  "change": "Independent studies of review times and defects as AI coding spreads.",
  "src": ["faros_paradox", "faros_2026_hn"], "moves": {"pd1a1": "fits"}, "checked": "2026-12"},
 {"id": "prq6", "kind": "values", "q": "Is a tool worth adopting widely if it mainly helps beginners and routine work?",
  "level": "values", "says": "Values question", "moves": {"pd1a": "fits", "pd1": "partly"}},
]
N["pd2a"]["q"] = "prq4"; N["pd1a1"]["q"] = "prq5"
def an(k, v, vx, a, f, ch, p=None):
    N[k]["an"] = {"v": v, "vx": vx, "a": a, "f": f, "ch": ch}
    if p: N[k]["an"]["p"] = p
an("pd0", ["progress"], "Tools that make work faster and better are worth having.",
   [{"t": "Gains in support and writing carry over to other work", "hit": "pd1"},
    {"t": "Individual gains add up across a company", "hit": "pd2"}],
   [{"t": "Support agents resolved about 14% more issues per hour", "q": "prq1"},
    {"t": "Writing time fell about 40% in a randomized trial", "q": "prq1"}],
   "Large trials in other work finding little or no gain.")
an("pd1", ["truth"], "Judge a tool by who it actually helps.",
   [{"t": "Results for experienced coders say something about other experts"}],
   [{"t": "Experienced developers took 19% longer with AI in early 2025", "q": "prq2"},
    {"t": "Most experienced support agents saw little change", "q": "prq2"}],
   "Studies showing experienced workers gain as much as beginners.")
an("pd1a", ["access", "progress"], "Helping people early in their careers is worth a lot.",
   [{"t": "Beginners' gains aren't offset by costs elsewhere", "hit": "pd1a1"}],
   [{"t": "Novice agents gained about 34%", "q": "prq2"}],
   "Evidence that beginners' gains don't last or hide new costs.")
an("pd1a1", ["truth", "accountability"], "Count the whole process, not just output per person.",
   [{"t": "Vendor tool data reflects typical teams"}],
   [{"t": "Heavy AI users merged 98% more pull requests; review time rose 91%", "q": "prq5"}],
   "Independent studies finding review and defects keep pace with output.")
an("pd2", ["truth"], "Judge AI by business results, not demos.",
   [{"t": "Early pilot results predict later ones", "hit": "pd2a"}],
   [{"t": "Executives report AI added 0.2% a year to productivity growth", "q": "prq3"}],
   "Firm data showing large gains from AI adoption.")
an("pd2a", ["progress"], "Give a new technology time before judging it.",
   [{"t": "AI is a general purpose technology like electricity"}],
   [{"t": "Executives expect a larger boost, about 0.6% a year", "q": "prq4"}],
   "Gains staying small after firms reorganize around AI.",
   p=[{"t": "Gains will arrive after firms reorganize"}])
for k in N:
    for part in ("a", "p", "f"):
        for x in N[k].get("an", {}).get(part, []): assert len(x["t"].split()) <= 15, (k, x["t"])
json.dump(S, open("data/sources.json", "w"), indent=1, ensure_ascii=False); open("data/sources.json", "a").write("\n")
json.dump(d, open(P, "w"), indent=1, ensure_ascii=False); open(P, "a").write("\n"); print("ok")
