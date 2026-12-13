# Approach v2: verdicts and anatomies for capture. Figures from the existing reviewed bodies.
import json
P = "data/threads/capture.json"; d = json.load(open(P)); N = {n["id"]: n for n in d["nodes"]}
d["qs"] = [
 {"id": "cpq1", "kind": "facts", "q": "Do the EU AI Act's compliance costs weigh more on small developers?",
  "level": "leans", "says": "Leans yes, on one estimate",
  "basis": "A June 2026 Bruegel brief cites a 2021 estimate that compliance would cost about 14,600 to 29,300 euros for an average AI system costing 170,000 euros to build, roughly 9% to 17%, and says the requirements don't shrink for small developers. It adds that total costs across the economy may be low.",
  "quality": "one think-tank brief relying on a 2021 estimate",
  "change": "Measured compliance costs that scale with firm size.",
  "src": ["bruegel_aiact26"], "indep": ["bruegel_aiact26"], "moves": {"cp0": "fits"}, "checked": "2026-12"},
 {"id": "cpq2", "kind": "facts", "q": "Is AI companies' federal lobbying growing fast?",
  "level": "leans", "says": "Leans yes",
  "basis": "Federal lobbying filings compiled by POGO show Anthropic's spending rising from $1.04 million in 2024 to $8.11 million so far in 2026, Nvidia's from $0.64 million to $6.04 million, and OpenAI's from $2.45 million to $4.77 million. The totals cover every issue the companies lobby on, and their stances on regulation differ.",
  "quality": "public filings for three companies, all issues",
  "change": "AI-specific lobbying data showing flat spending.",
  "src": ["pogo_ai_lobby26"], "indep": ["pogo_ai_lobby26"], "moves": {"cp0": "fits"}, "checked": "2026-12"},
 {"id": "cpq3", "kind": "facts", "q": "Has an AI rule been written to shut out competitors?",
  "level": "unknown", "says": "Unknown",
  "basis": "A 2026 FAccT study by Birhane and colleagues documents capture patterns in AI policy news coverage, and lobbying has grown. No source on the map shows a specific rule written to shut out competitors.",
  "change": "A documented case of an AI rule drafted to block new entrants.",
  "src": ["capture_birhane", "pogo_ai_lobby26"], "moves": {"cp0": "partly", "cp1": "partly"}, "checked": "2026-12"},
 {"id": "cpq4", "kind": "facts", "q": "Can existing laws reach today's AI harms?",
  "level": "leans", "says": "Leans yes for deception; not shown for other harms",
  "basis": "In September 2024 the FTC announced five actions against deceptive AI claims and schemes, and in 2025 it started more than a dozen cases over exaggerated AI claims, according to Holland & Knight. These cases concern misleading claims, not hiring discrimination or chatbots' effects on children, and Congress passed a new law for sexual deepfakes.",
  "quality": "enforcement records for one kind of harm",
  "change": "Enforcement under older laws against AI hiring bias or harms to children.",
  "src": ["ftc_aicomply24", "hk_aicomply26", "ftc_tida26"], "indep": ["ftc_aicomply24", "hk_aicomply26"],
  "moves": {"cp2a": "partly", "cp2": "partly"}, "checked": "2026-12"},
 {"id": "cpq5", "kind": "values", "q": "Which is worse: rules that favor incumbents, or weak or absent rules?",
  "level": "values", "says": "Values question", "moves": {"cp0": "fits", "cp1": "fits", "cp1a": "fits", "cp2": "fits", "cp2a": "fits"}},
]
def an(k, v, vx, a, f, ch, p=None):
    N[k]["an"] = {"v": v, "vx": vx, "a": a, "f": f, "ch": ch}
    if p: N[k]["an"]["p"] = p
an("cp0", ["fairness", "progress"], "Rules shouldn't protect incumbents from new competitors.",
   [{"t": "Without new rules, competition stays open", "hit": "cp1"},
    {"t": "Today's harms can wait for better-designed rules", "hit": "cp2"}],
   [{"t": "EU AI Act compliance may cost 9% to 17% of an average system", "q": "cpq1"},
    {"t": "Anthropic's federal lobbying rose from $1.04 million to $8.11 million", "q": "cpq2"}],
   "Evidence that AI rules have lowered barriers for small firms.")
an("cp1", ["accountability", "fairness"], "Dominant firms shouldn't set the terms alone.",
   [{"t": "Rules can be written so big firms can't shape them", "hit": "cp1a"}],
   [{"t": "One study documents capture patterns in AI policy coverage", "q": "cpq3"}],
   "Evidence that unregulated AI markets stay competitive.")
an("cp1a", ["fairness", "progress"], "Duties should match power.",
   [{"t": "Size thresholds can't be easily gamed"}],
   [],
   "Tiered rules failing or being gamed in practice.",
   p=[{"t": "Tiered rules can protect small developers"}])
an("cp2", ["care for the vulnerable", "safety"], "People being hurt now shouldn't wait.",
   [{"t": "Existing laws don't cover these harms", "hit": "cp2a"}],
   [{"t": "Congress passed a new law for sexual deepfakes", "q": "cpq4"}],
   "Older laws proving enough for hiring bias and harms to children.")
an("cp2a", ["accountability", "progress"], "Use the laws already on the books first.",
   [{"t": "Enforcers have the resources to apply old laws to AI"}],
   [{"t": "The FTC started more than a dozen AI-claim cases in 2025", "q": "cpq4"}],
   "Old laws failing against AI hiring bias or harms to children.")
for k in N:
    for part in ("a", "p", "f"):
        for x in N[k].get("an", {}).get(part, []): assert len(x["t"].split()) <= 15, (k, x["t"])
json.dump(d, open(P, "w"), indent=1, ensure_ascii=False); open(P, "a").write("\n"); print("ok")
