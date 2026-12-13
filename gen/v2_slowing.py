# Approach v2: verdicts, anatomies and a flag for slowing. Figures from the existing reviewed bodies.
import json
P = "data/threads/slowing.json"; d = json.load(open(P)); N = {n["id"]: n for n in d["nodes"]}
d["qs"] = [
 {"id": "slq1", "kind": "facts", "q": "Do AI tools already deliver measured medical benefits?",
  "level": "leans", "says": "Leans yes, for some tools",
  "basis": "The MASAI trial in Sweden, with about 106,000 women and full results in The Lancet in 2026, found AI-supported mammogram reading caught more cancers without more false alarms and cut radiologists' reading work; 82 cancers turned up between rounds in the AI arm against 93 with standard reading. The AI-discovered drug rentosertib is in a Phase III trial and unproven.",
  "quality": "one large randomized trial; drug results pending",
  "change": "Further trials finding no benefit from AI-supported screening.",
  "src": ["masai", "insilico"], "indep": ["masai"], "moves": {"sl0": "fits"}, "checked": "2026-12"},
 {"id": "slq2", "kind": "facts", "q": "Do current proposals to slow AI target medical tools?",
  "level": "leans", "says": "Leans no: they target the most advanced systems",
  "basis": "The July 2026 'Pacing the Frontier' letter, signed by more than 1,200 employees of frontier AI companies, asked the US to help build the means to slow the most advanced AI work if needed, and asked for no slowdown yet. An October 2025 statement called for a prohibition on developing superintelligence until it can be made safe.",
  "quality": "two prominent statements; no survey of all proposals",
  "change": "A serious proposal that would pause narrow medical tools.",
  "src": ["pacing_letter_fortune", "pacing_letter_eweek", "super_unsw"], "indep": ["pacing_letter_fortune", "super_unsw"],
  "moves": {"sl1": "fits", "sl0": "partly", "sl1a": "partly"}, "checked": "2026-12"},
 {"id": "slq3", "kind": "facts", "q": "Are general-purpose models already finding real security flaws at scale?",
  "level": "leans", "says": "Leans yes for real flaws; scale unverified",
  "basis": "Anthropic reports its unreleased model helped partners find more than 10,000 high- or critical-severity vulnerabilities in a month, and Mozilla reported 271 fixes in Firefox 150 from testing it. The Cloud Security Alliance counted 97 of 1,596 findings reported to open-source maintainers as patched by May 22, 2026. The 10,000 figure is Anthropic's own.",
  "quality": "one company's count, partly checked by outside reports",
  "change": "Outside audits finding most reported flaws aren't real.",
  "src": ["glasswing", "glasswing_csa"], "indep": ["glasswing_csa"], "moves": {"sl1a": "fits"}, "checked": "2026-12"},
 {"id": "slq4", "kind": "values", "q": "How should a small chance of irreversible catastrophe weigh against delayed benefits?",
  "level": "values", "says": "Values question", "moves": {"sl2": "fits", "sl2a": "fits", "sl0": "partly"}},
]
N["sl1a"]["q"] = "slq3"
N["sl1a"]["flags"] = [{"f": "self-graded", "why": "The 10,000-vulnerability figure is Anthropic's own count for its own model."}]
def an(k, v, vx, a, f, ch, p=None):
    N[k]["an"] = {"v": v, "vx": vx, "a": a, "f": f, "ch": ch}
    if p: N[k]["an"]["p"] = p
an("sl0", ["care for the vulnerable", "progress"], "Lives that AI could save now count as much as future risks.",
   [{"t": "Proposed slowdowns would delay tools like these", "hit": "sl1"},
    {"t": "Delay costs outweigh any catastrophe risk", "hit": "sl2"}],
   [{"t": "82 interval cancers in the AI arm against 93 with standard reading", "q": "slq1"},
    {"t": "An AI-discovered drug entered a Phase III trial in 2026", "q": "slq1"}],
   "Evidence that proposed slowdowns wouldn't touch medical tools.",
   p=[{"t": "Each year of delay means lives not saved"}])
an("sl1", ["safety"], "Focus caution where the risks are largest.",
   [{"t": "Medical AI and frontier systems can be separated", "hit": "sl1a"}],
   [{"t": "Over 1,200 frontier-lab employees asked for means to slow advanced AI", "q": "slq2"}],
   "A slowdown proposal that would cover medical tools.")
an("sl1a", ["progress", "safety"], "The benefits and risks come from the same systems.",
   [{"t": "Slowing frontier models would slow their defensive uses"}],
   [{"t": "Mozilla reported 271 Firefox fixes from testing the model", "q": "slq3"},
    {"t": "97 of 1,596 open-source findings were patched by May 22", "q": "slq3"}],
   "Evidence that oversight wouldn't slow defensive or scientific uses.")
an("sl2", ["safety"], "Irreversible harms deserve extra weight.",
   [{"t": "The chance of catastrophe isn't negligible", "hit": "sl2a"}],
   [],
   "Evidence that catastrophic AI risk is negligible.",
   p=[{"t": "A catastrophe could not be undone"}])
an("sl2a", ["progress"], "Large, certain benefits shouldn't yield to unprovable fears.",
   [{"t": "Estimates of catastrophe are too weak to act on"}],
   [],
   "Firmer estimates showing catastrophic risk is real and sizable.")
for k in N:
    for part in ("a", "p", "f"):
        for x in N[k].get("an", {}).get(part, []): assert len(x["t"].split()) <= 15, (k, x["t"])
json.dump(d, open(P, "w"), indent=1, ensure_ascii=False); open(P, "a").write("\n"); print("ok")
