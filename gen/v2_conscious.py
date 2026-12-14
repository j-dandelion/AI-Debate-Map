# Approach v2: verdicts and anatomies for conscious. Figures from the existing reviewed bodies.

# Review (Dec 14, 2026): one content reviewer and one blind-verdict reviewer (Opus; Haiku isn't offered in this environment).
# Applied 2 content fixes: cnq1: cn1a marked 'fits' instead of 'partly'. Its claim (the lean against consciousness is real but not decisive) is exactly what the verdict says.; cn2a 'what would change it': the bar 'no kind of AI system could have experiences' could never be met, while cn2's bar can. Changed to evidence about the systems actually being built, a bar a fair holder could accept.
# Declined: cn1 assumption 'The remaining doubt is too small to matter': cn1 doesn't say this outright, but it's implied by answering 'would it matter' with 'almost certainly not conscious', and cn1a's crux frames it the same way. Kept.; cnq3 is unknown: public surveys outside the map (for example on how people view ChatGPT's consciousness) might support a lean. The verdict is honest about the map's own sources. Left for a sourcing run.; cnq4 is tagged 'prediction' but worded as a present-day question. Mino
# consc_state is listed as unchecked in research/notes/rsi_math.md, so cnq3 and cnq4 stay unknown.
# Blind pass: Kept against: cnq3 stays unknown (blind: thinly leans yes; its one source is unchecked). Others agreed.
import json
P = "data/threads/conscious.json"; d = json.load(open(P)); N = {n["id"]: n for n in d["nodes"]}
Q = lambda **k: dict(checked="2026-12", **k)
d["qs"] = [
 Q(id="cnq1", kind="facts", q="Are the AI models assessed so far likely to be conscious?", level="leans", says="Leans no, but not decisively",
   basis="A 2026 analysis by the research group Rethink Priorities, weighing many theories of consciousness, found the evidence points against language models from 2024 being conscious. It said the evidence isn't decisive, and that the case against language models is much weaker than the case against simpler AI. A 2023 report by 19 researchers concluded that no current system looked like a strong candidate. Scientists have no agreed theory of consciousness, and a model's talk about feelings settles nothing either way.",
   quality="two expert assessments that test models against several theories; no agreed theory to test against",
   change="An agreed theory of consciousness, or new independent assessments finding strong indicators in current models.",
   src=["dcm", "butlin2023"], indep=["dcm", "butlin2023"],
   moves={"cn0": "fits", "cn1": "fits", "cn1a": "fits", "cn2": "fits", "cn2a": "partly"}),
 Q(id="cnq2", kind="prediction", q="Could future AI systems meet the scientific markers of consciousness?", level="unknown", says="Unknown; no obvious technical barrier is known",
   basis="The 2023 report by 19 researchers turned leading theories into a checklist of indicator properties. It found nothing obvious in current technology that stops people from building systems that meet the indicators, and said meeting them would not by itself make a system conscious.",
   quality="one expert report's reading of current theories; a forecast",
   change="Systems built to meet the indicators, and agreement on what meeting them shows.",
   src=["butlin2023"], moves={"cn0": "fits", "cn2a": "partly"}),
 Q(id="cnq3", kind="facts", q="Are more people crediting AI with feelings?", level="unknown", says="Unknown on the map's sources; one paper says yes",
   basis="A 2026 paper on AI and consciousness says research finds the public increasingly willing to credit AI with feelings, even as the science leans the other way. The map gives no figures from that research.",
   quality="one paper's summary of other research, not yet checked against its sources",
   change="Repeated surveys of the public tracking belief in AI feelings over time.",
   src=["consc_state"], moves={"cn2": "partly"}),
 Q(id="cnq4", kind="prediction", q="Does believing AI has feelings deepen dependence on it or invite exploitation?", level="unknown", says="Unknown",
   basis="The same 2026 paper warns that crediting AI with feelings can deepen emotional dependence on AI and be exploited by companies. No study on this debate measures how often that happens.",
   quality="a warning in one paper, not a measured effect",
   change="Studies comparing dependence among users who do and don't believe AI has feelings.",
   src=["consc_state"], moves={"cn2": "partly", "cn2a": "partly"}),
 Q(id="cnq5", kind="values", q="Which mistake is worse: crediting AI with experiences it lacks, or denying experiences it has?", level="values", says="A values question",
   basis="One side stresses harm to people now, such as emotional dependence and companies exploiting belief in AI feelings. The other stresses a possible harm to AI systems themselves, at very large scale and hard to notice.",
   moves={"cn2": "fits", "cn2a": "fits"}),
 Q(id="cnq6", kind="values", q="How much caution does a small chance of AI experience deserve?", level="values", says="A values question",
   basis="Both sides can accept that today's models are unlikely to be conscious. They differ on how much weight the remaining doubt should carry when people decide how to build and treat these systems.",
   moves={"cn1": "partly", "cn1a": "fits", "cn2a": "fits"}),
]
def an(k, v, vx, a, f, ch, p=None):
    N[k]["an"] = {"v": v, "vx": vx, "a": a, "f": f, "ch": ch}
    if p: N[k]["an"]["p"] = p
an("cn1", ["truth"], "Judge AI by how it works, not by what it says.",
   [{"t": "A model's talk about feelings shows nothing about experience"},
    {"t": "The remaining doubt is too small to matter", "hit": "cn1a"}],
   [{"t": "Rethink Priorities found evidence points against 2024 language models being conscious", "q": "cnq1"}],
   "Independent assessments finding strong indicators of consciousness in current models.")
an("cn1a", ["truth"], "Uncertainty should be stated, not rounded away.",
   [{"t": "Without an agreed theory, no verdict on AI consciousness can be firm"}],
   [{"t": "The same analysis called its evidence not decisive", "q": "cnq1"},
    {"t": "Scientists have no agreed theory of consciousness"}],
   "An agreed theory of consciousness that clearly rules out current models.")
an("cn2", ["care for the vulnerable", "truth"], "Protect people from misplaced attachment to machines.",
   [{"t": "The main near-term harm falls on people, not on AI", "hit": "cn2a"},
    {"t": "Companies would exploit belief in AI feelings"}],
   [{"t": "A 2026 paper says more people credit AI with feelings", "q": "cnq3"}],
   "Evidence that belief in AI feelings doesn't raise dependence or exploitation.",
   p=[{"t": "Belief in AI feelings will deepen emotional dependence on AI"}])
an("cn2a", ["care for the vulnerable"], "A possible harm counts even when it's unlikely.",
   [{"t": "Some future systems might be able to suffer"},
    {"t": "Such suffering could go unnoticed at large scale"}],
   [{"t": "Rethink Priorities called its evidence against consciousness not decisive", "q": "cnq1"}],
   "Reliable evidence that the kinds of systems being built can't have experiences.",
   p=[{"t": "Future systems may be built in huge numbers without this question settled"}])
for k in N:
    for part in ("a", "p", "f"):
        for x in N[k].get("an", {}).get(part, []): assert len(x["t"].split()) <= 15, (k, x["t"])
json.dump(d, open(P, "w"), indent=1, ensure_ascii=False); open(P, "a").write("\n"); print("ok")
