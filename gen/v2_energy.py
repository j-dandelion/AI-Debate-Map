# Approach v2: verdicts, anatomies and flags for energy. Figures from the existing reviewed bodies (no new sources).
import json
P = "data/threads/energy.json"; d = json.load(open(P)); N = {n["id"]: n for n in d["nodes"]}
d["qs"] = [
 {"id": "eq1", "kind": "facts", "q": "Is data-center electricity use growing fast?",
  "level": "settled", "says": "Yes",
  "basis": "The IEA's April 2026 update reports data-center electricity use rose 17% in 2025, with AI-focused centers up 50%, and projects it roughly doubling from 485 TWh in 2025 to about 950 TWh in 2030.",
  "quality": "the IEA's measured 2025 growth plus its projections",
  "change": "IEA or grid data showing growth stalling.",
  "src": ["iea_kq26"], "indep": ["iea_kq26"], "moves": {"e0": "fits", "e1a1a": "fits", "e3a": "fits"}, "checked": "2026-12"},
 {"id": "eq2", "kind": "prediction", "q": "Will data centers stay a small share of the world's electricity through 2030?",
  "level": "leans", "says": "Leans yes worldwide, not in the US",
  "basis": "The IEA projects data centers at about 3% of global electricity demand in 2030. But it expects them to account for nearly half of US demand growth to 2030, and more than a fifth in advanced economies.",
  "quality": "IEA projections, which depend on growth and efficiency assumptions",
  "change": "Later IEA updates projecting a much larger global share.",
  "src": ["iea_kq26", "iea"], "indep": ["iea_kq26", "iea"], "moves": {"e1a1": "fits", "e3": "fits", "e3a": "partly"}, "checked": "2026-12"},
 {"id": "eq3", "kind": "facts", "q": "Do reasoning, image, video and agent tasks use far more energy than a text prompt?",
  "level": "leans", "says": "Leans yes",
  "basis": "The IEA's April 2026 update puts video, reasoning and agent tasks at hundreds to thousands of times a plain text query's energy. Google measured a typical Gemini text prompt at 0.24 Wh, by its own account.",
  "quality": "IEA estimates and one company's own measurement; few independent per-task measurements",
  "change": "Independent measurements finding small gaps between task types.",
  "src": ["iea_kq26", "google"], "indep": ["iea_kq26"], "moves": {"e1": "partly", "e1a": "fits"}, "checked": "2026-12"},
 {"id": "eq4", "kind": "facts", "q": "Are big tech's clean-power purchases cutting its emissions?",
  "level": "leans", "says": "Leans no, so far",
  "basis": "By the companies' own counts, Google's emissions rose 18% in 2025 and Microsoft's 25% in its 2025 fiscal year, despite record clean-energy buying. Google says its electricity-related emissions fell 3% while use rose 37%, and that most of the rise came from building and hardware.",
  "quality": "company-reported figures, reported by independent press",
  "change": "Several years of falling total emissions at the largest AI companies.",
  "src": ["axios_google", "axios_ms", "google_env26", "sp_netzero"], "indep": ["sp_netzero", "axios_ms"],
  "moves": {"e4": "partly", "e4a": "fits", "e4a1": "partly"}, "checked": "2026-12"},
 {"id": "eq5", "kind": "prediction", "q": "Are AI companies on track to cut AI's climate impact?",
  "level": "unknown", "says": "Unknown",
  "basis": "Electricity-related emissions fell at Google while use grew, but building and hardware emissions are rising fast, and Microsoft's rose too. One or two years of company reports can't show a trend.",
  "change": "Several years of falling total emissions, independently checked.",
  "src": ["google_env26", "axios_ms"], "moves": {"e4a1": "fits", "e4a": "partly"}, "checked": "2026-12"},
 {"id": "eq6", "kind": "facts", "q": "Does pollution from powering data centers measurably harm health?",
  "level": "leans", "says": "Leans yes, in modeled estimates",
  "basis": "An MIT study estimated extra air pollution from US data centers' 2023 electricity caused about 650 premature deaths, many far from the sites. A Caltech and UC Riverside preprint projects public health costs above $20 billion a year by 2028 in a high-growth scenario.",
  "quality": "models whose results depend on assumptions; one is a preprint",
  "change": "Other models finding much smaller health effects.",
  "src": ["mit_aq", "caltech_aq", "unpaid_toll"], "indep": ["mit_aq"], "moves": {"e5": "partly", "e5a": "fits", "e5a1": "partly"}, "checked": "2026-12"},
 {"id": "eq7", "kind": "prediction", "q": "Will AI's energy savings elsewhere outweigh its own footprint?",
  "level": "unknown", "says": "Unknown",
  "basis": "The IEA estimates well-documented AI uses could save over 13 exajoules by 2035 if barriers to adoption are overcome, and projects data-center emissions doubling to about 350 million tonnes. It gives no direct comparison of the two.",
  "change": "Measured savings from AI in energy-heavy sectors, compared with its own emissions.",
  "src": ["iea_kq26"], "moves": {"e2": "partly", "e2a": "fits", "e1a1": "partly", "e1a1a": "fits"}, "checked": "2026-12"},
 {"id": "eq8", "kind": "facts", "q": "How much electronic waste will AI add by 2030?",
  "level": "contested", "says": "Contested; estimates differ about a hundredfold",
  "basis": "A 2026 VU Amsterdam model puts AI-server e-waste at 131,000 to 224,800 tonnes a year in 2030. A 2024 Nature Computational Science model puts generative-AI e-waste at 0.4 to 2.5 million tonnes a year. The Basel Action Network, an advocacy group counting all AI-driven equipment, estimates 8.6 to 13.1 million tonnes. All are models.",
  "quality": "models with different scopes; no measured totals",
  "change": "Measured counts of retired AI hardware.",
  "src": ["vu_ewaste26", "ewaste_nat", "nw_ban26"], "indep": ["vu_ewaste26", "ewaste_nat"],
  "moves": {"e6": "fits", "e6a": "fits", "e6a1": "partly"}, "checked": "2026-12"},
 {"id": "eq9", "kind": "values", "q": "Should AI's energy use be judged by its share, its growth or what it buys?",
  "level": "values", "says": "Values question", "moves": {"e1a1": "fits", "e1a1a": "fits", "e3": "fits", "e3a": "fits"}},
 {"id": "eq10", "kind": "values", "q": "Is a harm that regulation can fix a reason to oppose the technology?",
  "level": "values", "says": "Values question", "moves": {"e1b": "fits", "e1b1": "fits", "e5": "fits", "e5a1": "fits"}},
 {"id": "eq11", "kind": "values", "q": "How should certain costs now be weighed against uncertain benefits later?",
  "level": "values", "says": "Values question", "moves": {"e2": "fits", "e2a": "fits"}},
]
N["e4a1"]["q"] = "eq5"; N["e6a1"]["q"] = "eq8"
def an(k, v, vx, a, f, ch, p=None):
    N[k]["an"] = {"v": v, "vx": vx, "a": a, "f": f, "ch": ch}
    if p: N[k]["an"]["p"] = p
an("e0", ["the environment", "care for the vulnerable"], "AI's growth shouldn't come at the climate's and communities' expense.",
   [{"t": "The build-out adds harm that wouldn't happen otherwise", "hit": "e3"}, {"t": "Clean-power deals won't keep pace", "hit": "e4"}],
   [{"t": "Data-center electricity use rose 17% in 2025", "q": "eq1"}],
   "Evidence that AI's growth is met with clean power and offset elsewhere.")
an("e1", ["progress", "autonomy"], "Individuals shouldn't feel guilty for small, ordinary uses.",
   [{"t": "A typical text prompt represents most use", "hit": "e1a"}, {"t": "Personal use is the right frame", "hit": "e1b"}],
   [{"t": "Google measured a typical Gemini text prompt at 0.24 Wh", "q": "eq3"}],
   "Independent measurements showing typical use costs far more.")
N["e1"]["flags"] = [{"f": "self-graded", "why": "The 0.24 Wh figure and the 33-fold cut are Google's own measurements of its own product."}]
an("e1a", ["the environment", "truth"], "Count the whole footprint, not the friendliest slice.",
   [{"t": "Heavier tasks are a growing share of use", "hit": "e1a1"}],
   [{"t": "Video, reasoning and agent tasks use hundreds to thousands of times more", "q": "eq3"}],
   "Data showing heavy tasks stay a small share of use.")
an("e1a1", ["progress"], "Judge a footprint by its size and what it can save.",
   [{"t": "Projected savings will materialize", "hit": "e1a1a"}],
   [{"t": "Data centers come to about 3% of world electricity in 2030", "q": "eq2"}],
   "Updated projections showing a much larger share or no savings.")
an("e1a1a", ["the environment", "accountability"], "Count costs that are happening now before promised savings.",
   [{"t": "Growth in onsite gas will lock in emissions"}],
   [{"t": "AI-focused data-center power use grew 50% in 2025", "q": "eq1"}],
   "Evidence that savings arrive as fast as the growth.")
an("e1b", ["the environment", "fairness"], "Judge the industry's choices, not one person's habits.",
   [{"t": "Build-out costs land on the public", "hit": "e1b1"}],
   [{"t": "FERC ordered grid operators to justify data-center rates in 2026"}],
   "Evidence that data centers pay their full grid and climate costs.")
an("e1b1", ["progress", "accountability"], "Fix the rules and keep the technology.",
   [{"t": "Regulators will act strongly and in time"}],
   [{"t": "FERC ordered grid operators to justify or reform data-center rates"}],
   "Rules adopted that still leave costs on households and the climate.",
   p=[{"t": "Data centers will be made to pay their own grid costs"}])
an("e2", ["progress", "the environment"], "A tool that can cut emissions elsewhere deserves credit for it.",
   [{"t": "AI will be used widely for climate work", "hit": "e2a"}],
   [{"t": "AI uses could save over 13 exajoules by 2035, conditionally", "q": "eq7"}],
   "Measured savings far below the IEA's estimate.")
an("e2a", ["the environment", "truth"], "Promised benefits don't offset present costs.",
   [{"t": "Most computing goes to uses other than climate work"}],
   [{"t": "Data-center emissions are projected to double by 2035", "q": "eq7"}],
   "Measured savings already exceeding AI's emissions.")
N["e2a"]["flags"] = [{"f": "overstated", "why": "Its claim about where most computing goes has no source, which the move says."}]
an("e3", ["fairness", "progress"], "Treat AI's energy use like other uses.",
   [{"t": "AI's growth is comparable to other new demand", "hit": "e3a"}],
   [{"t": "Data centers were about 1.5% of world electricity in 2024", "q": "eq2"}],
   "Evidence that AI's growth far outpaces other uses where it's built.")
an("e3a", ["the environment", "progress"], "New demand deserves scrutiny while choices are open.",
   [{"t": "Scrutiny now can change how it's built"}],
   [{"t": "Data-center use is growing over four times faster than other sectors", "q": "eq1"}],
   "Evidence that scrutiny doesn't change siting or power choices.")
an("e4", ["progress", "the environment"], "Credit companies that pay for clean power.",
   [{"t": "Clean-power purchases cut emissions", "hit": "e4a"}],
   [{"t": "Tech companies bought record clean energy in 2024 and 2025"}],
   "Total emissions at the largest companies keep rising.")
N["e4"]["flags"] = [{"f": "self-graded", "why": "Its figures come from Google and a buyers' association, which the move says."}]
an("e4a", ["the environment", "accountability"], "Judge companies by emissions, not purchases.",
   [{"t": "Total emissions are the right measure", "hit": "e4a1"}],
   [{"t": "Google's emissions rose 18% in 2025, by its own count", "q": "eq4"}],
   "Several years of falling total emissions.")
an("e4a1", ["progress", "truth"], "The breakdown shows what's working and what isn't.",
   [{"t": "Electricity emissions falling means clean power is working"}],
   [{"t": "Google says its electricity-related emissions fell 3% as use rose 37%", "q": "eq4"}],
   "Independent checks showing the electricity-related cut came from accounting, not cleaner power.")
N["e4a1"]["flags"] = [{"f": "self-graded", "why": "The breakdown is Google's own report on itself, which the move says."}]
an("e5", ["the environment", "progress"], "Aim rules at the source of the pollution.",
   [{"t": "Cleaner power and generator rules will come in time", "hit": "e5a"}],
   [{"t": "Virginia's data-center generators emitted about 7% of permitted pollution in 2023"}],
   "Evidence that harm persists after power gets cleaner.")
an("e5a", ["care for the vulnerable", "fairness"], "People harmed now shouldn't wait for future fixes.",
   [{"t": "The models' estimates are roughly right", "hit": "e5a1"}],
   [{"t": "An MIT study estimated about 650 premature deaths from 2023 use", "q": "eq6"}],
   "Other models finding much smaller health costs.")
an("e5a1", ["accountability", "progress"], "Pay for the harm and keep the technology.",
   [{"t": "Policies the authors propose will be adopted"}],
   [{"t": "The preprint's authors propose reporting rules and payments to communities", "q": "eq6"}],
   "Evidence the estimates are too high, or that fixes fail.")
an("e6", ["progress"], "Keep AI's waste in proportion to the whole.",
   [{"t": "Current growth estimates are reasonable", "hit": "e6a"}],
   [{"t": "A 2026 model puts AI-server e-waste near 131,000-225,000 tonnes in 2030", "q": "eq8"}],
   "Measured counts far above these models.")
an("e6a", ["the environment"], "Fast growth matters even from a small base.",
   [{"t": "No waste-reduction steps are taken", "hit": "e6a1"}],
   [{"t": "One model projects up to 2.5 million tonnes a year in 2030", "q": "eq8"}],
   "Evidence that reuse and recycling are cutting AI hardware waste.")
an("e6a1", ["progress", "the environment"], "Existing tools can handle the problem if used.",
   [{"t": "Companies will adopt reuse and recycling"}],
   [{"t": "Reuse and recycling could cut e-waste 16% to 86%, a model says", "q": "eq8"}],
   "Evidence that adoption of these steps stays low.",
   p=[{"t": "Reuse and recycling will cut a large share of AI e-waste"}])
for k in N:
    for part in ("a", "p", "f"):
        for x in N[k].get("an", {}).get(part, []): assert len(x["t"].split()) <= 15, (k, x["t"])
json.dump(d, open(P, "w"), indent=1, ensure_ascii=False); open(P, "a").write("\n"); print("ok")
