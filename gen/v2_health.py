# Approach v2: verdicts, anatomies and flags for health. Sources re-read Dec 13, 2026: EurekAlert (MASAI, The Lancet),
# PsyPost (Kai trial, JAMA Netw Open), JMIR systematic review; case sources from the existing reviewed bodies.
import json
P = "data/threads/health.json"; d = json.load(open(P)); N = {n["id"]: n for n in d["nodes"]}
d["qs"] = [
 {"id": "hq1", "kind": "facts", "q": "Does AI-supported mammography screening find more cancers without more false alarms?",
  "level": "leans", "says": "Leans yes",
  "basis": "In the MASAI trial of over 100,000 Swedish women, published in The Lancet, AI-supported screening found 81% of cancers at screening against 74% with standard double reading, false positives were similar (1.5% and 1.4%), and cancers found between screenings fell 12%. Radiologists still read the scans.",
  "quality": "one large randomized trial, in one country, with one AI system and experienced radiologists",
  "change": "Trials in other countries or with other AI systems finding no gain, or more false alarms.",
  "src": ["masai"], "indep": ["masai"], "moves": {"hl1": "fits", "hl1a": "fits"}, "checked": "2026-12"},
 {"id": "hq2", "kind": "facts", "q": "Did UnitedHealth's algorithm override doctors to cut off care?",
  "level": "unknown", "says": "Unknown; the case is unresolved",
  "basis": "A class action alleges it, and says about 90% of appealed denials were reversed. A judge let parts of the case go forward in 2025 and ordered broad discovery in 2026. UnitedHealth says the tool supports care and medical directors decide coverage. No court has ruled on the facts.",
  "change": "Court findings, or the internal records now being turned over.",
  "src": ["nhpredict", "nhpredict_2025", "afslaw_uhc26", "uhc_aifaq"], "moves": {"hl0": "partly", "hl1a": "partly"}, "checked": "2026-12"},
 {"id": "hq3", "kind": "facts", "q": "Do general chatbots respond to suicide risk the way clinicians would?",
  "level": "leans", "says": "Leans no, in tests",
  "basis": "A 2026 review of 29 studies found chatbots were warm and validating but mostly did not assess suicide risk in line with clinical practice, did worst when risk was unclear, and pointed people to crisis help inconsistently. Overtly harmful replies were rare under standard conditions but common when safeguards were bypassed.",
  "quality": "13 of the 29 studies were preprints; most used made-up single prompts; none measured what happened to real users",
  "change": "Studies of real conversations showing current chatbots assess risk and refer people to help reliably.",
  "src": ["jmir_suicide_review26"], "indep": ["jmir_suicide_review26"], "moves": {"hl2": "fits", "hl2a1": "fits"}, "checked": "2026-12"},
 {"id": "hq4", "kind": "facts", "q": "Do purpose-built support chatbots with human backup ease distress?",
  "level": "unknown", "says": "Early signs of modest benefit",
  "basis": "In a 2026 randomized trial of 995 distressed Israeli students, a support chatbot with a human alert team cut anxiety more than group therapy or a waiting list. Gains were modest and self-reported, many dropped out by follow-up, and the lead author is the company's chief psychologist. The 2026 review found other clinical chatbots reported symptom gains, but not in crisis settings.",
  "change": "Independent trials, with clinician-rated outcomes, finding the same benefit.",
  "src": ["psypost_kai26", "md_kai26", "jmir_suicide_review26"], "moves": {"hl2a1a": "fits", "hl2a": "partly"}, "checked": "2026-12"},
 {"id": "hq5", "kind": "values", "q": "Should AI ever make, rather than inform, a decision about someone's care?",
  "level": "values", "says": "Values question", "moves": {"hl0": "fits", "hl1": "fits", "hl1a": "fits"}},
 {"id": "hq6", "kind": "values", "q": "Is an imperfect chatbot better than no help for people who can't get a therapist?",
  "level": "values", "says": "Values question", "moves": {"hl2": "fits", "hl2a": "fits", "hl2a1": "fits"}},
]
N["hl2a1a"]["q"] = "hq4"
N["hl0"]["an"] = {"v": ["accountability", "care for the vulnerable"],
 "vx": "Someone accountable, who knows the patient, should decide on care.",
 "a": [{"t": "Software predictions become hard limits on care in practice", "hit": "hl1"},
       {"t": "Patients can't easily see or challenge an algorithm's role"}],
 "f": [{"t": "A suit alleges about 90% of appealed denials were reversed", "q": "hq2"}],
 "ch": "Evidence that insurers' algorithms follow doctors' judgment and rarely drive denials."}
N["hl1"]["an"] = {"v": ["care for the vulnerable", "progress"],
 "vx": "Earlier diagnosis saves lives, and tools that help should be used.",
 "a": [{"t": "Misuse in one case calls for oversight, not a ban", "hit": "hl1a"},
       {"t": "Results from one Swedish trial carry over to other settings"}],
 "f": [{"t": "AI support found 81% of cancers at screening versus 74%", "q": "hq1"},
       {"t": "False positives were similar, 1.5% and 1.4%", "q": "hq1"}],
 "ch": "Trials elsewhere finding no gain, or more false alarms, with AI support."}
N["hl1a"]["an"] = {"v": ["accountability", "human dignity"],
 "vx": "Who holds the final say matters as much as accuracy.",
 "a": [{"t": "Assisting and overriding are different kinds of use", "shared": True},
       {"t": "Cost pressure pushes insurers' tools toward overriding doctors"}],
 "f": [{"t": "Radiologists still read every scan in the trial", "q": "hq1"},
       {"t": "The insurance allegations are unproven so far", "q": "hq2"}],
 "ch": "Evidence that rules can reliably keep AI in an assisting role."}
N["hl2"]["an"] = {"v": ["safety", "care for the vulnerable"],
 "vx": "People in distress deserve care that meets clinical standards.",
 "a": [{"t": "Most mental-health chatbot use happens without clinical oversight", "hit": "hl2a"},
       {"t": "Therapists' observations reflect real patterns, not a few cases"}],
 "f": [{"t": "Illinois banned AI therapy in 2025, after Nevada and Utah restrictions"},
       {"t": "36% of surveyed psychologists saw patients grow dependent on chatbots"}],
 "ch": "Studies showing unsupervised chatbot use leaves people no worse off."}
N["hl2a"]["an"] = {"v": ["access", "care for the vulnerable"],
 "vx": "Help people can reach beats ideal help they can't.",
 "a": [{"t": "Bans don't create more therapists"},
       {"t": "People using chatbots would otherwise go without help", "hit": "hl2a1"}],
 "f": [{"t": "30% of uninsured adults used AI for mental health information", "q": None}],
 "ch": "Evidence that chatbot users would have reached human care without them."}
N["hl2a"]["an"]["f"][0].pop("q")
N["hl2a1"]["an"] = {"v": ["safety"],
 "vx": "What counts most is how a tool does at the highest-stakes moments.",
 "a": [{"t": "Lab prompt tests reflect what real users meet", "hit": "hl2a1a"},
       {"t": "Results hold for current model versions"}],
 "f": [{"t": "Only 4% of replies matched evidence-based suicide care in one study", "q": "hq3"},
       {"t": "Unsafe replies reached 18% of prompts when safeguards were bypassed", "q": "hq3"}],
 "ch": "Real-world studies showing chatbots handle crises safely."}
N["hl2a1a"]["an"] = {"v": ["access", "progress"],
 "vx": "A tool that helps in a fair trial deserves a place.",
 "a": [{"t": "Human backup catches the crises the chatbot misses"},
       {"t": "One company-linked trial points to a real effect"}],
 "p": [{"t": "Supervised chatbots will be shown to help in more trials"}],
 "f": [{"t": "The chatbot cut anxiety more than group therapy or waiting", "q": "hq4"}],
 "ch": "Independent trials finding no benefit, or harm at moments of crisis."}
N["hl2a1a"]["flags"] = [{"f": "self-graded", "why": "The trial's lead author is chief psychologist at the company whose platform was tested; the move says so."}]
for k in N:
    for part in ("a", "p", "f"):
        for x in N[k].get("an", {}).get(part, []): assert len(x["t"].split()) <= 15, (k, x["t"])
json.dump(d, open(P, "w"), indent=1, ensure_ascii=False); open(P, "a").write("\n"); print("ok")
