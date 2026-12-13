# Approach v2: verdicts, anatomies and a flag for military. Figures from the existing reviewed bodies (no new sources).
import json
P = "data/threads/military.json"; d = json.load(open(P)); N = {n["id"]: n for n in d["nodes"]}
d["qs"] = [
 {"id": "mq1", "kind": "facts", "q": "Does autonomous final-approach navigation make drone strikes more likely to hit?",
  "level": "leans", "says": "Leans yes, by Ukrainian operators' accounts",
  "basis": "A 2025 CSIS report, based on interviews with Ukrainian officers, operators and makers, puts drone strike success at about 10% to 20% without autonomous navigation and about 70% to 80% with it. In the cases described, an operator confirms the target before the system flies the last stretch.",
  "quality": "one think-tank report built on interviews, not measured trials",
  "change": "Measured battlefield data showing little gain from autonomous navigation.",
  "src": ["ukraine_csis"], "indep": ["ukraine_csis"], "moves": {"ml1": "fits", "ml1a": "partly"}, "checked": "2026-12"},
 {"id": "mq2", "kind": "facts", "q": "Have fully autonomous weapons already killed people?",
  "level": "unknown", "says": "Unknown; claimed but not verified",
  "basis": "A senior figure in Ukraine's defense industry claimed AI-controlled drones with no human oversight killed soldiers near Bakhmut; the outlet that reported it says it can't verify such accounts.",
  "change": "Verified accounts or official confirmation of a strike chosen without human sign-off.",
  "src": ["ukraine_u24"], "moves": {"ml1a": "partly", "ml0": "partly"}, "checked": "2026-12"},
 {"id": "mq3", "kind": "prediction", "q": "Will states agree to binding rules on autonomous weapons?",
  "level": "unknown", "says": "Unknown",
  "basis": "The UN General Assembly voted 164 to 6 in December 2025 to address these weapons, and 76 states call for negotiations. But the treaty body works by consensus, and its November 2026 review conference only extended talks through 2028.",
  "change": "Formal treaty negotiations opening, with major military powers taking part.",
  "src": ["laws_un", "ccw_apils", "laws_hrw"], "moves": {"ml0": "partly", "ml2a": "fits", "ml2": "partly"}, "checked": "2026-12"},
 {"id": "mq4", "kind": "values", "q": "Must a person make each decision to use lethal force?",
  "level": "values", "says": "Values question", "moves": {"ml0": "fits", "ml1": "fits", "ml1a": "fits"}},
 {"id": "mq5", "kind": "values", "q": "Should a country under attack accept limits its enemy might ignore?",
  "level": "values", "says": "Values question", "moves": {"ml2": "fits", "ml2a": "fits"}},
]
N["ml2a"]["q"] = "mq3"
def an(k, v, vx, a, f, ch, p=None):
    N[k]["an"] = {"v": v, "vx": vx, "a": a, "f": f, "ch": ch}
    if p: N[k]["an"]["p"] = p
an("ml0", ["human dignity", "accountability"], "A person who can answer for it should decide to kill.",
   [{"t": "Autonomy removes meaningful human judgment", "hit": "ml1"}, {"t": "Rules can be agreed before it's too late", "hit": "ml2"}],
   [{"t": "The UN General Assembly voted 164 to 6 to address these weapons", "q": "mq3"}],
   "None from evidence alone: this is a moral line.")
an("ml1", ["safety", "care for the vulnerable"], "Fewer missed strikes means fewer civilians harmed.",
   [{"t": "More accurate strikes mean less harm to civilians", "hit": "ml1a"}],
   [{"t": "Strike success rose from about 10-20% to 70-80%, operators say", "q": "mq1"}],
   "Data showing autonomous strikes harm civilians as often or more.")
an("ml1a", ["human dignity", "accountability"], "Hitting precisely matters only if the target is right.",
   [{"t": "Human sign-off weakens under battlefield pressure"}],
   [{"t": "A defense-industry figure claimed autonomous drones killed soldiers; unverified", "q": "mq2"}],
   "Evidence that autonomous systems pick lawful targets as reliably as people.")
an("ml2", ["safety", "autonomy"], "A nation has the right to defend itself with what works.",
   [{"t": "Unilateral limits would hand the attacker an edge", "hit": "ml2a"}],
   [{"t": "Ukraine says it uses more than 70 AI-enabled strike systems"}],
   "Evidence that limits on autonomy don't weaken a defender.")
N["ml2"]["flags"] = [{"f": "self-graded", "why": "The count of AI-enabled systems comes from Ukraine's own defense ministry."}]
an("ml2a", ["safety", "accountability"], "Shared rules can stop a race no one can quit alone.",
   [{"t": "States at war will accept and keep such rules"}],
   [{"t": "76 states call for negotiations, per Human Rights Watch", "q": "mq3"}],
   "States openly breaking or refusing rules once agreed.",
   p=[{"t": "A binding treaty can be agreed and kept in wartime"}])
for k in N:
    for part in ("a", "p", "f"):
        for x in N[k].get("an", {}).get(part, []): assert len(x["t"].split()) <= 15, (k, x["t"])
json.dump(d, open(P, "w"), indent=1, ensure_ascii=False); open(P, "a").write("\n"); print("ok")
