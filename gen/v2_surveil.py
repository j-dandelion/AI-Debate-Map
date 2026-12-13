# Approach v2: verdicts, anatomies and a flag for surveil. Figures from the existing reviewed bodies (no new sources).
import json
P = "data/threads/surveil.json"; d = json.load(open(P)); N = {n["id"]: n for n in d["nodes"]}
d["qs"] = [
 {"id": "svq1", "kind": "facts", "q": "Have bad facial-recognition matches led to wrongful arrests?",
  "level": "settled", "says": "Yes, in documented cases",
  "basis": "By June 2026 the ACLU counted at least 15 people in the US wrongfully arrested after a bad match, and the Policing Project knew of 16 by September; most involved Black people. Cases include a Detroit settlement and a Tennessee woman jailed for months before charges were dropped. No overall error rate is known.",
  "quality": "documented cases from advocacy groups, courts and press; counts, not rates",
  "change": "Court findings that the documented arrests weren't caused by the matches.",
  "src": ["frt_aclu", "frt_detroit", "frt_lipps", "frt_reason"], "indep": ["frt_lipps", "frt_reason"],
  "moves": {"sv0": "fits", "sv2": "fits", "sv2a": "fits"}, "checked": "2026-12"},
 {"id": "svq2", "kind": "facts", "q": "Do police rules against arresting on a match alone hold up in practice?",
  "level": "leans", "says": "Leans no, for internal policies",
  "basis": "A Washington Post investigation published in January 2025 found 15 of 23 police departments with detailed records had arrested people on a match with no independent evidence, including some whose rules barred it. No study on the map tests a binding, enforced rule like Detroit's settlement.",
  "quality": "one investigation of departments that shared records",
  "change": "Audits showing departments with binding rules no longer arrest on a match alone.",
  "src": ["frt_wapo_fortune", "frt_wapo_bu"], "indep": ["frt_wapo_fortune"],
  "moves": {"sv2": "partly", "sv2a": "fits"}, "checked": "2026-12"},
 {"id": "svq3", "kind": "facts", "q": "Does live facial recognition help police catch wanted people?",
  "level": "leans", "says": "Leans yes, by police figures",
  "basis": "West Yorkshire Police's live system led to 82 arrests of wanted suspects in under a year, and the UK policing minister cited 580 Metropolitan Police arrests over a year. These are police and government figures; no independent study on the map weighs arrests against false matches or crime rates.",
  "quality": "arrest counts reported by police and government, not independent evaluations",
  "change": "Independent evaluations finding few arrests that wouldn't have happened anyway.",
  "src": ["frt_westyorks", "lfr_ind"], "indep": ["frt_westyorks"],
  "moves": {"sv1": "fits", "sv1a": "fits"}, "checked": "2026-12"},
 {"id": "svq4", "kind": "values", "q": "How much privacy in public should people give up to catch suspects?",
  "level": "values", "says": "Values question", "moves": {"sv0": "fits", "sv1": "fits", "sv1a": "fits"}},
 {"id": "svq5", "kind": "values", "q": "Should police facial recognition be banned or governed by rules?",
  "level": "values", "says": "Values question", "moves": {"sv2": "fits", "sv2a": "fits"}},
]
N["sv2a"]["q"] = "svq2"
def an(k, v, vx, a, f, ch, p=None):
    N[k]["an"] = {"v": v, "vx": vx, "a": a, "f": f, "ch": ch}
    if p: N[k]["an"]["p"] = p
an("sv0", ["privacy", "fairness", "accountability"], "Being in public shouldn't mean being tracked.",
   [{"t": "The tools' harms outweigh what they catch", "hit": "sv1"}, {"t": "Errors come from the tool, not just its use", "hit": "sv2"}],
   [{"t": "At least 15 documented US wrongful arrests after bad matches", "q": "svq1"},
    {"t": "UK live-scanning vans are set to grow from 10 to 50"}],
   "Evidence that arrests from matches are rarely wrong and rules keep the tools narrow.")
an("sv1", ["safety", "care for the vulnerable"], "Catching dangerous people protects the public.",
   [{"t": "Arrest counts show the tool works", "hit": "sv1a"}],
   [{"t": "West Yorkshire's system led to 82 arrests in under a year", "q": "svq3"}],
   "Independent evaluations finding few arrests that wouldn't have happened anyway.")
N["sv1"]["flags"] = [{"f": "self-graded", "why": "The arrest figures come from police, with no independent check of how many would have happened anyway."}]
an("sv1a", ["privacy", "autonomy", "human dignity"], "Freedom in public matters even when surveillance works.",
   [{"t": "The capability is a harm whoever controls it", "shared": False}],
   [{"t": "The EU AI Act generally bans real-time police face scanning in public"}],
   "None from evidence: this is a values claim.")
N["sv1a"]["an"]["a"][0].pop("shared")
an("sv2", ["safety", "accountability"], "Fix the misuse and keep the useful tool.",
   [{"t": "Police will follow rules against arresting on a match", "hit": "sv2a"}],
   [{"t": "Detroit's settlement barred warrants based on a match plus a lineup", "q": "svq1"}],
   "Evidence that binding rules like Detroit's still fail.")
an("sv2a", ["accountability", "fairness"], "Safeguards should be judged by practice, not on paper.",
   [{"t": "Internal policies predict how binding rules will work"}],
   [{"t": "15 of 23 departments arrested on a match with no other evidence", "q": "svq2"}],
   "Audits showing binding rules end arrests on a match alone.")
for k in N:
    for part in ("a", "p", "f"):
        for x in N[k].get("an", {}).get(part, []): assert len(x["t"].split()) <= 15, (k, x["t"])
json.dump(d, open(P, "w"), indent=1, ensure_ascii=False); open(P, "a").write("\n"); print("ok")
