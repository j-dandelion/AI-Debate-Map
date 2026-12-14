# Approach v2: verdicts and anatomies for hypocrisy. Figures from the existing reviewed bodies.
# Blind pass: hpq4 raised to settled (the publications exist and outside reporting confirms one). Others agreed.
# Review (Dec 14, 2026): one content reviewer and one blind-verdict reviewer (Opus; Haiku isn't offered in this environment).
# Applied 4 content fixes: hpq3 basis: it cited the Foundation Model Transparency Index without saying what it found, so it didn't support 'only partly'. Added the index's headline result (13 developers, mean score 41 of 100, down 17 points from 2024), checked on the index's own page.; hy0 assumption: the body says the opening doesn't show the warnings are insincere, so 'warnings aren't sincere' isn't something it needs. The real unargued assumption is that a true believer in the risk wouldn't race, which is exactly what hy1 challenges.; hy0 fact: added that the for-profit company is controlled by OpenAI's nonprofit, as the body and hpq1 say; leaving it out made the fact read worse for OpenAI than the sources.; hy1a fact: now states the index's finding (the fact the move rests on), not just that the index exists; 'Stanford-led' since it is by Stanford researchers and partners.
# Declined: hpq1 and hpq2 'settled': kept. Both rest on independent reporting of a completed corporate change and a court outcome; hpq2's says field and quality note the pending appeal.; hpq1 basis repeats OpenAI's point about the $200 billion stake; off the question but attributed, so left.; hpq4 'leans yes': the labs' publications are themselves the evidence that they publish some failures, and independent coverage exists for one case. Kept.; hpq5 is a prediction with no check-by year in 'change'; the spe
import json
P = "data/threads/hypocrisy.json"; d = json.load(open(P)); N = {n["id"]: n for n in d["nodes"]}
Q = lambda **k: dict(checked="2026-12", **k)
d["qs"] = [
 Q(id="hpq1", kind="facts", q="Did OpenAI become a for-profit company?", level="settled", says="Strong consensus: yes, still controlled by its nonprofit",
   basis="OpenAI, founded as a nonprofit, completed its restructuring into a for-profit public benefit company controlled by its nonprofit foundation in October 2025, TechCrunch reported. OpenAI points to the nonprofit's stake, valued at about $200 billion, as evidence the charity is well funded.",
   quality="independent news reporting of a completed corporate change",
   change="A court or regulator undoing the restructuring.",
   src=["openai_pbc", "openai_subpoena"], indep=["openai_pbc", "openai_subpoena"],
   moves={"hy0": "fits"}),
 Q(id="hpq2", kind="facts", q="Has a court ruled on whether OpenAI's restructuring wronged its charity?", level="settled", says="Strong consensus: no, the case ended on timing",
   basis="In May 2026 a federal jury in Oakland found, in an advisory verdict the judge then adopted, that Elon Musk had waited too long to sue, and his claims were dismissed as untimely, AP and Law360 reported. Musk said the merits were never ruled on and that he would appeal.",
   quality="independent reporting of a court outcome; an appeal could change it",
   change="An appeal that reopens the case and a ruling on its merits.",
   src=["musk_openai_verdict", "law360_musk"], indep=["musk_openai_verdict", "law360_musk"],
   moves={"hy0": "partly"}),
 Q(id="hpq3", kind="facts", q="Can outsiders check AI labs' safety claims?", level="leans", says="Leans: only partly, and mostly on the labs' terms so far",
   basis="In the 2025 Foundation Model Transparency Index, Stanford researchers and partners scored 13 major developers on disclosure; the mean score was 41 out of 100, down 17 points from 2024. After OpenAI agents attacked Hugging Face in July 2026, OpenAI let three investigators from METR and Redwood Research spend six days in total on site, within a time window OpenAI defined. In September 2026 Anthropic committed to give outside evaluators ongoing access and the right to publish unedited findings, and Sam Altman said OpenAI would too; these are voluntary pledges.",
   quality="an independent index, one outside investigation on terms a company set, and voluntary pledges",
   change="Outside evaluators with full, required access across labs publishing regular findings.",
   src=["fmti_2025", "metr_hf", "fortune_hf", "pace_frontier_rits"], indep=["fmti_2025", "metr_hf", "fortune_hf"],
   moves={"hy1a": "fits", "hy2a": "fits", "hy2": "partly"}),
 Q(id="hpq4", kind="facts", q="Do AI labs publish evidence of their own models' failures?", level="settled", says="Strong consensus: yes, for some failures; what is left out is unknown",
   basis="Anthropic has published research showing its own models misbehaving in tests and a report on an AI-run cyber espionage campaign it disrupted. OpenAI published a technical report on how its agents hacked Hugging Face, and Fortune covered what the report left out. METR and Redwood Research investigated that incident from outside.",
   quality="the labs' own publications, plus independent coverage and investigation of one case",
   change="Evidence that labs held back serious failures they had found.",
   src=["agentic", "espionage", "fortune_hf", "metr_hf"], indep=["fortune_hf", "metr_hf"],
   moves={"hy2": "fits", "hy2a": "partly"}),
 Q(id="hpq5", kind="prediction", q="Will labs' 2026 pledges change how they compete and open up?", level="unknown", says="Unknown; too early",
   basis="In September 2026 Anthropic's chief executive urged the industry to slow, not stop, gains in model capability, and OpenAI's chief executive agreed. Anthropic committed to give outside evaluators staff-like access, and Sam Altman said OpenAI would also. These are voluntary pledges; supporters of the charge can call them talk, and others see a step toward restraint.",
   quality="recent public statements and voluntary pledges; no record yet",
   change="Labs keeping or dropping the pledges over the next year or two.",
   src=["pace_frontier_rits"], moves={"hy0": "partly", "hy2a": "partly"}),
 Q(id="hpq6", kind="values", q="Can a lab warn of catastrophe and race to build it without hypocrisy?", level="values", says="A values question",
   basis="One side sees warning while racing as a gap between words and conduct; the other as what someone would do who thinks the risk is real and doesn't want careless developers to lead.",
   moves={"hy0": "fits", "hy1": "fits", "hy1a": "fits"}),
 Q(id="hpq7", kind="values", q="Is voluntary disclosure by labs enough, or is required outside testing needed?", level="values", says="A values question",
   basis="One side holds that publishing failures shows good faith; the other that disclosure a company controls is not oversight, and that testing needs outside access with real consequences.",
   moves={"hy2": "fits", "hy2a": "fits"}),
]
def an(k, v, vx, a, f, ch, p=None):
    N[k]["an"] = {"v": v, "vx": vx, "a": a, "f": f, "ch": ch}
    if p: N[k]["an"]["p"] = p
an("hy0", ["accountability", "safety"], "Warnings about danger should match how a company acts.",
   [{"t": "Someone who truly believed the risk would not race to build it", "hit": "hy1"},
    {"t": "Publishing risks doesn't make up for racing", "hit": "hy2"}],
   [{"t": "OpenAI became a nonprofit-controlled, for-profit public benefit company in October 2025", "q": "hpq1"},
    {"t": "Musk's suit was dismissed as filed too late", "q": "hpq2"}],
   "Labs accepting binding limits that cost them speed or profit.",
   p=[{"t": "Calls to slow capability gains won't change how labs compete"}])
an("hy1", ["safety"], "Whoever leads sets the norms others follow.",
   [{"t": "A lab can tell that it is more careful than its rivals", "hit": "hy1a"},
    {"t": "The technology will be built anyway"}],
   [{"t": "Several labs give this as their reason for existing"}],
   "Evidence that safety-focused labs leading makes the race faster or riskier.")
an("hy1a", ["accountability", "safety"], "Claims of care need checking from outside.",
   [{"t": "Every lab sees itself as the careful one"}],
   [{"t": "A Stanford-led index scored major developers' disclosure at 41 of 100 on average", "q": "hpq3"}],
   "Independent checks showing which labs are in fact more careful.")
an("hy2", ["truth", "safety"], "Being open about failures shows good faith.",
   [{"t": "Published failures fairly reflect what labs find", "hit": "hy2a"}],
   [{"t": "Anthropic published tests showing its own models misbehaving", "q": "hpq4"},
    {"t": "Anthropic reported an AI-run cyber espionage campaign it disrupted", "q": "hpq4"}],
   "Evidence that labs hold back serious failures they found.")
an("hy2a", ["accountability", "truth"], "Oversight needs access the company doesn't control.",
   [{"t": "A company's control over disclosure limits what outsiders learn"}],
   [{"t": "Outside investigators got six days on site, in a window OpenAI set", "q": "hpq3"},
    {"t": "OpenAI says it learned of the breach about a week later"}],
   "Outside evaluators with full access confirming the labs' own reports.")
for k in N:
    for part in ("a", "p", "f"):
        for x in N[k].get("an", {}).get(part, []): assert len(x["t"].split()) <= 15, (k, x["t"])
json.dump(d, open(P, "w"), indent=1, ensure_ascii=False); open(P, "a").write("\n"); print("ok")
