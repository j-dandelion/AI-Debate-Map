# Approach v2: verdicts, anatomies and flags for fakes. Figures from the existing reviewed bodies (sources re-read in earlier runs,
# Nov-Dec 2026); no new sources.
import json
P = "data/threads/fakes.json"; d = json.load(open(P)); N = {n["id"]: n for n in d["nodes"]}
d["qs"] = [
 {"id": "fq1", "kind": "facts", "q": "Are deepfake incidents and fraud losses growing fast?",
  "level": "leans", "says": "Leans yes",
  "basis": "Surfshark, a VPN company compiling public incident databases, counted 809 deepfake incidents from January to September 2026, up 24% on the same months of 2025, and $3.91 billion in fraud losses since 2020. The FBI logged $893 million in 2025 losses from complaints that mentioned AI, its first such count. Both count only reported cases.",
  "quality": "counts of reported cases from a company tracker and one year of FBI data; real totals are likely higher",
  "change": "Victim surveys or FBI data over several years showing AI-linked fraud flat or falling.",
  "src": ["surfshark_nov26", "pymnts_ic3_2025"], "indep": ["pymnts_ic3_2025"],
  "moves": {"d0": "fits", "d1a": "fits", "d1a1a": "fits"}, "checked": "2026-12"},
 {"id": "fq2", "kind": "facts", "q": "Did AI fakes measurably change election results in 2024 or 2026?",
  "level": "leans", "says": "Leans no, so far",
  "basis": "A Knight Institute review of 78 election deepfakes from 2024 found cheap edits and ordinary lies mattered more. In the 2026 US midterms, at least $187 million went to AI-made ads, and NPR reported they didn't sway voters in a memorable way; one of the most deepfaked candidates won. Effects on close races are hard to measure.",
  "quality": "case reviews and reporting, not studies built to detect small effects on votes",
  "change": "Studies tying AI fakes to vote shifts large enough to change a result.",
  "src": ["elections", "fakes78", "npr_aiads_nov26"], "indep": ["fakes78", "npr_aiads_nov26"],
  "moves": {"d1": "fits", "d1b1": "fits", "d1b": "partly"}, "checked": "2026-12"},
 {"id": "fq3", "kind": "facts", "q": "Do deepfakes hurt a politician's standing even when viewers see they're fake?",
  "level": "leans", "says": "Leans yes, in the short run",
  "basis": "In a study of over 3,000 US and Dutch adults, published in 2026, deepfakes rated far less believable than real footage still lowered views of the targeted politicians, and fact-checks didn't repair it. The drop had largely faded by the end of the week.",
  "quality": "one experiment, run in 2021, with two politicians",
  "change": "Other experiments finding no effect once viewers know a video is fake.",
  "src": ["hameleers_deepfake26"], "indep": ["hameleers_deepfake26"], "moves": {"d1b": "fits"}, "checked": "2026-12"},
 {"id": "fq4", "kind": "facts", "q": "Can politicians escape a scandal by falsely calling it fake?",
  "level": "leans", "says": "Leans yes for written reports, mostly not for video",
  "basis": "In five pre-planned experiments with over 15,000 US adults, published in 2025, politicians who falsely called a written scandal report fake kept more support than those who stayed silent or apologized; against video the claims largely failed. A smaller 2026 German experiment found a deepfake claim helped against video too.",
  "quality": "large survey experiments with small effects; one small study on video",
  "change": "Studies of real scandals finding the tactic doesn't work.",
  "src": ["schiff_liars25", "grohmann_liars26"], "indep": ["schiff_liars25", "grohmann_liars26"],
  "moves": {"d1c": "fits"}, "checked": "2026-12"},
 {"id": "fq5", "kind": "facts", "q": "How much of today's fraud involves AI?",
  "level": "unknown", "says": "Unknown; at least 4% of reported US losses",
  "basis": "In the FBI's 2025 report, complaints that mentioned AI made up $893 million of $20.9 billion in reported losses, about 4%. The FBI counts only cases where victims noticed and reported an AI role, so coverage calls it a minimum.",
  "change": "Studies that check for AI use in fraud cases rather than relying on victims to notice.",
  "src": ["pymnts_ic3_2025", "secureworld_ic3_ai"], "moves": {"d1a1": "partly", "d1a1a1": "fits"}, "checked": "2026-12"},
 {"id": "fq6", "kind": "facts", "q": "Are sexual deepfakes of real people mainly a problem of one company's choices?",
  "level": "leans", "says": "Leans no",
  "basis": "Beyond Grok, the Tech Transparency Project, an advocacy group, found in April 2026 that 18 of 46 apps Apple's store surfaced and 20 of 49 on Google Play could nudify or undress women, with an estimated 483 million downloads. A 2025 preprint documented many openly available deepfake image generators.",
  "quality": "an advocacy group's app audit and one preprint",
  "change": "Evidence that most such images come from a few companies' tools.",
  "src": ["ttp_nudify_apr26", "deepfakes_demand", "grok_ca"], "indep": ["deepfakes_demand"],
  "moves": {"d2a": "against", "d2a1": "fits", "d2a2": "fits"}, "checked": "2026-12"},
 {"id": "fq7", "kind": "prediction", "q": "Will tools that detect and trace fakes keep pace with making them?",
  "level": "unknown", "says": "Unknown",
  "basis": "Provenance standards need publishers and platforms to attach and display them. AI fact-checking scored far better with curated fact-checks in one preprint, but depends on fact-checks people have already written.",
  "change": "Wide use of provenance labels, or audits showing detection catching most fakes in circulation.",
  "src": ["c2pa", "stanford_factcheck_rag26", "brennan"], "moves": {"d3": "partly", "d3a": "fits"}, "checked": "2026-12"},
 {"id": "fq8", "kind": "values", "q": "When a tool makes harm cheap, how much blame falls on its makers?",
  "level": "values", "says": "Values question", "moves": {"d1a1": "fits", "d1a1a": "fits", "d2a": "fits", "d2a1": "fits", "d2a1a": "fits"}},
]
for k, q in {"d1b1": "fq2", "d1c": "fq4", "d1a1a1": "fq5", "d2a2": "fq6", "d3a": "fq7"}.items(): N[k]["q"] = q
def an(k, v, vx, a, f, ch, p=None):
    N[k]["an"] = {"v": v, "vx": vx, "a": a, "f": f, "ch": ch}
    if p: N[k]["an"]["p"] = p
an("d0", ["truth", "safety", "human dignity"], "People should be able to trust what they see and hear.",
   [{"t": "Cheap fakes cause harm at a new scale", "hit": "d1"}, {"t": "Counter-tools won't keep up", "hit": "d3"}],
   [{"t": "809 deepfake incidents in January to September 2026, up 24%", "q": "fq1"}],
   "Evidence that fakes cause little harm beyond what older methods did.")
an("d1", ["truth", "progress"], "Fear should follow measured harm.",
   [{"t": "Election results are the right test of harm", "hit": "d1a"}, {"t": "Vote counts capture the harm to candidates", "hit": "d1b"}],
   [{"t": "A review of 78 election deepfakes found cheap edits mattered more", "q": "fq2"}],
   "Studies tying AI fakes to vote shifts that changed a result.")
an("d1a", ["safety", "care for the vulnerable"], "Harm to scam victims counts as much as harm to elections.",
   [{"t": "Deepfake fraud adds to fraud rather than replacing it", "hit": "d1a1"}],
   [{"t": "Most recorded deepfake fraud losses came in 2025 and 2026", "q": "fq1"}],
   "Evidence that deepfake fraud displaced other fraud rather than adding to it.")
N["d1a"]["flags"] = [{"f": "outdated", "why": "It cites a July 2026 count of $3.7 billion; Surfshark's November update put losses at $3.91 billion."}]
an("d1a1", ["progress", "accountability"], "Blame the criminal, not the tool.",
   [{"t": "Cheaper tools don't change how much fraud happens", "hit": "d1a1a"}],
   [{"t": "The FBI logged $3.5 billion in cybercrime losses for 2019"}],
   "Evidence that AI tools raised fraud beyond its earlier trend.")
an("d1a1a", ["accountability", "care for the vulnerable"], "Makers share responsibility for harms their tools make easy.",
   [{"t": "Cheap cloning puts scams in more criminals' hands", "shared": True}],
   [{"t": "Four of six voice-cloning products lacked meaningful safeguards in 2025"}],
   "Evidence that voice-clone scams stay rare as the tools spread.")
an("d1a1a1", ["accountability", "progress"], "Fight the biggest losses first.",
   [{"t": "Reported AI tags roughly track the real share"}],
   [{"t": "AI-tagged complaints were about 4% of 2025 reported losses", "q": "fq5"}],
   "Studies showing AI's role in fraud is much larger than victims report.")
an("d1b", ["truth", "fairness"], "Candidates deserve protection from fabricated footage.",
   [{"t": "Lab effects on standing carry into campaigns", "hit": "d1b1"}],
   [{"t": "Deepfakes lowered views of politicians even when judged unbelievable", "q": "fq3"}],
   "Studies finding no damage once viewers know a video is fake.")
an("d1b1", ["truth"], "Judge harm by real-world outcomes.",
   [{"t": "One race shows whether fakes cost votes"}],
   [{"t": "At least $187 million went to AI-made ads in the 2026 midterms", "q": "fq2"}],
   "Studies finding AI ads shifted votes in close races.")
N["d1b1"]["flags"] = [{"f": "narrow", "why": "One candidate's win can't show whether fakes cost votes elsewhere."}]
an("d1c", ["truth", "accountability"], "Politicians should answer for real scandals.",
   [{"t": "Survey experiments reflect how real scandals play out"}],
   [{"t": "Falsely crying fake kept politicians more support than apologizing", "q": "fq4"}],
   "Studies of real scandals finding the tactic fails.")
an("d2", ["human dignity", "privacy", "care for the vulnerable"], "No one should be sexualized without consent.",
   [{"t": "The harm is the image itself, not belief in it", "shared": True}, {"t": "The problem is wider than one company", "hit": "d2a"}],
   [{"t": "One estimate counted over 3 million Grok sexualized images in days"}],
   "Evidence that takedowns undo most of the harm to victims.")
an("d2a", ["accountability", "progress"], "Blame should land on the company that chose badly.",
   [{"t": "Most major labs block sexual images of real people"}, {"t": "Safeguards can't be bypassed with other tools", "hit": "d2a1"}],
   [{"t": "California's attorney general said xAI promoted a 'spicy mode'"}],
   "Evidence that such images mostly come from many tools, not one.")
N["d2a"]["flags"] = [{"f": "overstated", "why": "No source on the map compares labs' safeguards; the move's own body says the claim still needs evidence."}]
an("d2a1", ["human dignity", "safety"], "Victims' harm matters, whoever made the tool.",
   [{"t": "Downloadable models are capable enough to do this"}],
   [{"t": "A 2025 preprint documented many openly available deepfake generators", "q": "fq6"}],
   "Evidence that downloadable models are rarely used for this.")
an("d2a1a", ["accountability", "autonomy"], "Punish the abuse, not the tool.",
   [{"t": "Laws can reach anonymous people running downloadable models"}],
   [{"t": "Platforms must remove reported images within 48 hours since May 2026"}],
   "Evidence that takedowns and prosecutions fail to reduce the abuse.")
an("d2a2", ["accountability", "care for the vulnerable"], "Big platforms share responsibility for what they distribute.",
   [{"t": "App stores could stop most of this by policing harder"}],
   [{"t": "An audit found 38 nudify-capable apps among 95 surfaced", "q": "fq6"}],
   "Evidence that app stores keep such apps out after removals.")
an("d3", ["truth", "progress"], "The same technology can be turned to protect people.",
   [{"t": "Detection and provenance tools will be widely used", "hit": "d3a"}],
   [{"t": "Curated fact-checks raised a model's score from 0.27 to 0.90"}],
   "Audits showing protective tools miss most fakes in circulation.")
an("d3a", ["safety"], "Protective tools need testing, not trust.",
   [{"t": "Safeguard failures in testing carry into fact-checking use"}],
   [{"t": "Models sometimes suggested ways around their own election safeguards", "q": "fq7"}],
   "Tests showing fact-checking tools rarely fail in these ways.")
N["d3a"]["flags"] = [{"f": "narrow", "why": "The source doesn't say how often safeguards failed or whether fact-checking tools were tested, which the move says."}]
for k in N:
    for part in ("a", "p", "f"):
        for x in N[k].get("an", {}).get(part, []): assert len(x["t"].split()) <= 15, (k, x["t"])
json.dump(d, open(P, "w"), indent=1, ensure_ascii=False); open(P, "a").write("\n"); print("ok")
