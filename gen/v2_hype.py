# Approach v2: verdicts and anatomies for hype. Figures from the existing reviewed bodies.
import json
P = "data/threads/hype.json"; d = json.load(open(P)); N = {n["id"]: n for n in d["nodes"]}
d["qs"] = [
 {"id": "hyq1", "kind": "facts", "q": "Do people with nothing to sell also warn of catastrophic AI risk?",
  "level": "settled", "says": "Yes",
  "basis": "Geoffrey Hinton left Google to speak freely about the risks. Hundreds of scientists and public figures signed a 2025 call to ban superintelligence until it can be made safe, which the heads of the biggest labs didn't sign.",
  "quality": "documented public statements reported by several outlets",
  "change": "Evidence that most signers have a commercial stake in AI.",
  "src": ["super_nbc", "super_unsw"], "indep": ["super_nbc", "super_unsw"],
  "moves": {"hp1": "fits", "hp0": "partly"}, "checked": "2026-12"},
 {"id": "hyq2", "kind": "facts", "q": "Do big AI companies shape the rules that govern them?",
  "level": "leans", "says": "Leans yes",
  "basis": "A 2026 study led by Abeba Birhane, accepted at FAccT, examined 100 news stories around four AI policy moments in 2023 to 2025 and found 249 instances of 27 capture patterns, often paired with arguments that regulation stifles innovation or that national interest comes first. It covers regulation in general, not warnings of catastrophe specifically.",
  "quality": "one study of news coverage",
  "change": "Studies finding AI rules mostly unaffected by company lobbying.",
  "src": ["capture_birhane", "capture_tcd"], "indep": ["capture_birhane"],
  "moves": {"hp1a": "fits", "hp0": "partly"}, "checked": "2026-12"},
 {"id": "hyq3", "kind": "facts", "q": "Have lawmakers found existing law enough for today's AI harms?",
  "level": "leans", "says": "Leans no, for sexual deepfakes",
  "basis": "Almost forty states had some online-abuse law, but Congress passed the TAKE IT DOWN Act in May 2025, adding a federal crime and a duty for platforms to remove reported intimate images within 48 hours. The FTC began enforcing that duty in May 2026. This is one kind of harm.",
  "quality": "one law for one harm",
  "change": "Courts and regulators handling new AI harms well under older laws.",
  "src": ["takeitdown", "ftc_tida26"], "indep": ["takeitdown", "ftc_tida26"],
  "moves": {"hp2a": "partly", "hp2a1": "fits"}, "checked": "2026-12"},
 {"id": "hyq4", "kind": "facts", "q": "Are recorded AI incidents rising?",
  "level": "leans", "says": "Leans yes",
  "basis": "The Stanford AI Index 2026 counts 362 incidents in the AI Incident Database in 2025, a record, up from 233 in 2024. The report warns coverage leans toward English-language media and high-profile cases, so the count tracks reporting as well as harm.",
  "quality": "one database of reported cases",
  "change": "Evidence that the rise reflects only more reporting.",
  "src": ["aiindex26_rai"], "indep": ["aiindex26_rai"], "moves": {"hp2a1": "fits", "hp2": "partly"}, "checked": "2026-12"},
 {"id": "hyq5", "kind": "facts", "q": "Has a state-backed group already used an AI agent for cyber-espionage?",
  "level": "unknown", "says": "Reported by one company",
  "basis": "Anthropic reported disrupting what it called the first AI-orchestrated cyber-espionage campaign, by a state-backed group using its own model. The account is the company's own, and no independent investigation is on the map.",
  "change": "An independent investigation confirming or contradicting the account.",
  "src": ["espionage"], "moves": {"hp2": "partly"}, "checked": "2026-12"},
 {"id": "hyq6", "kind": "values", "q": "Should AI rules address speculative catastrophic risks, or only harms in view?",
  "level": "values", "says": "Values question", "moves": {"hp0": "fits", "hp2": "fits", "hp2a": "fits"}},
]
N["hp2a1"]["q"] = "hyq3"
def an(k, v, vx, a, f, ch, p=None):
    N[k]["an"] = {"v": v, "vx": vx, "a": a, "f": f, "ch": ch}
    if p: N[k]["an"]["p"] = p
an("hp0", ["truth", "accountability"], "Question the motives of those who profit from a story.",
   [{"t": "Warnings mainly come from people who profit from them", "hit": "hp1"},
    {"t": "Attention to future risks takes it from present harms", "hit": "hp2"}],
   [{"t": "Anthropic's chief urged the industry to slow capability gains in 2026"}],
   "Evidence that warnings come mostly from people with no stake.")
an("hp1", ["safety", "truth"], "Judge a warning by who gives it and why.",
   [{"t": "Sincere warnings can't be turned to companies' ends", "hit": "hp1a"}],
   [{"t": "Hinton left Google to speak freely about the risks", "q": "hyq1"},
    {"t": "Lab heads didn't sign the 2025 superintelligence call", "q": "hyq1"}],
   "Evidence that most prominent warners have a commercial stake.")
an("hp1a", ["accountability", "fairness"], "Watch how rules get shaped, whatever the intentions.",
   [{"t": "Catastrophe warnings get used the way other appeals do"}],
   [{"t": "One study found 249 capture instances in 100 news stories", "q": "hyq2"}],
   "Evidence that catastrophe warnings haven't shaped rules in companies' favor.")
an("hp2", ["safety", "accountability"], "Guard against today's and tomorrow's harms together.",
   [{"t": "Measures like testing and audits help with both kinds of risk", "hit": "hp2a"}],
   [{"t": "Anthropic reported a state-backed group using its AI for espionage", "q": "hyq5"}],
   "Evidence that safeguards for one kind of risk crowd out the other.")
an("hp2a", ["accountability", "autonomy"], "Rules should rest on harms that have happened.",
   [{"t": "Existing law covers most of today's AI harms", "hit": "hp2a1"}],
   [],
   "New harms that older laws plainly fail to cover.",
   p=[{"t": "Sweeping rules would be vague and easy for big firms to shape"}])
an("hp2a1", ["care for the vulnerable", "accountability"], "Fill legal gaps when harms outrun the law.",
   [{"t": "Recorded incidents reflect real harm, not only reporting"}],
   [{"t": "Recorded AI incidents rose from 233 in 2024 to 362 in 2025", "q": "hyq4"},
    {"t": "A 2025 federal law made platforms remove reported intimate images", "q": "hyq3"}],
   "Evidence that older laws were handling these harms well.")
for k in N:
    for part in ("a", "p", "f"):
        for x in N[k].get("an", {}).get(part, []): assert len(x["t"].split()) <= 15, (k, x["t"])
json.dump(d, open(P, "w"), indent=1, ensure_ascii=False); open(P, "a").write("\n"); print("ok")
