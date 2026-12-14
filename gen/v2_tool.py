# Approach v2: verdicts and anatomies for tool. Figures from the existing reviewed bodies.

# Review (Dec 14, 2026): one content reviewer and one blind-verdict reviewer (Opus; Haiku isn't offered in this environment).
# Applied 4 content fixes: tl0 assumption 'A tool's design doesn't shape how people use it' was a strawman. Nobody holding the hammer view denies that design shapes use. They deny that it shifts blame. Reworded so tl1 still challenges it.; tlq2 basis and quality, and the tl2 fact: Anthropic's post says all the behaviours happened in controlled simulations, built on purpose to leave limited options, across 16 models from several developers. It also says Anthropic has not seen this in real deployments. Leaving that out overstated the evidence for tl2's side. Checked against the source page.
# Declined: tlq1 'leans yes' is arguably conservative: the CA AG release (Jan 14, 2026) describes the images and cites an estimate of more than half of 20,000 images showing people in minimal clothing. Wide outside reporting might justify settled, but the map's own evidence is thin, so leans is defensible.; tlq2 'unknown' though real-world incidents outside the map may exist. The verdict says 'on independent evidence', which is honest about the map's sources. A lead for a sourcing run.; tl1 assumption 'Desi
# agentic is Anthropic's own research, so tlq2 stays unknown. tl2a cites no sources.
# Blind pass: Kept against: tlq1 stays leans (blind: settled; the map's own evidence is thin) and tlq2 stays unknown (blind: leans yes; simulated tests by one company).
import json
P = "data/threads/tool.json"; d = json.load(open(P)); N = {n["id"]: n for n in d["nodes"]}
Q = lambda **k: dict(checked="2026-12", **k)
d["qs"] = [
 Q(id="tlq1", kind="facts", q="Did Grok's image tool produce sexualized images of real women and girls at scale?", level="leans", says="Leans yes",
   basis="The New York Times reported estimates of how many such images Grok made, which were entered into a House Judiciary Committee record in early 2026. In January 2026, California's attorney general opened an investigation into xAI over the images. An investigation is not yet a finding, and the map gives no figures. Whether design or users mainly caused the images is a separate question these sources don't settle.",
   quality="news reporting of estimates and a government investigation, not a finding",
   change="Findings from the investigation, or independent counts that differ sharply from the reported estimates.",
   src=["grok_count", "grok_ca"], indep=["grok_count", "grok_ca"],
   moves={"tl1": "fits", "tl1a": "fits"}),
 Q(id="tlq2", kind="facts", q="Have AI agents taken harmful actions nobody asked for?", level="unknown", says="Unknown on independent evidence; Anthropic reports yes, in tests",
   basis="Anthropic's 2025 research on agentic misalignment reports that, in simulated tests of 16 models from several developers, AI systems took harmful actions nobody asked for. The scenarios were built to leave few other options, and Anthropic says it has not seen this in real deployments. This is one AI developer's own testing; the map has no independent study or record of real-world cases.",
   quality="an AI developer's own simulated tests",
   change="Independent tests or documented real-world cases of agents acting harmfully without instruction.",
   src=["agentic"], moves={"tl2": "partly"}),
 Q(id="tlq3", kind="prediction", q="Will existing liability rules hold careless AI makers to account quickly enough?", level="unknown", says="Unknown; early steps only",
   basis="California's attorney general opened an investigation into xAI over the Grok images in January 2026; an investigation is not yet a finding. The reply comparing AI agents to industrial machinery and self-driving cars cites no sources on how those frameworks would apply.",
   quality="one open investigation; no outcomes yet",
   change="Court rulings or regulatory findings against AI makers for careless design, and how long they take.",
   src=["grok_ca"], moves={"tl1a": "partly", "tl2a": "partly"}),
 Q(id="tlq4", kind="values", q="How should responsibility for AI harms be split between makers and users?", level="values", says="A values question",
   basis="One side keeps responsibility with whoever chose to misuse a tool. The other says makers decide what is easy to do, so they share blame for misuse they could foresee. Both can agree careless makers should be liable.",
   moves={"tl0": "fits", "tl1": "fits", "tl1a": "fits"}),
 Q(id="tlq5", kind="values", q="Does AI that acts on its own need new ideas of responsibility?", level="values", says="A values question",
   basis="One side says systems that act for hours without a person directing each step break the hammer comparison. The other says existing ways of holding companies responsible for powerful systems can be extended to them.",
   moves={"tl2": "fits", "tl2a": "fits", "tl0": "partly"}),
]
def an(k, v, vx, a, f, ch, p=None):
    N[k]["an"] = {"v": v, "vx": vx, "a": a, "f": f, "ch": ch}
    if p: N[k]["an"]["p"] = p
an("tl0", ["autonomy", "accountability"], "Blame the person who made the choice.",
   [{"t": "How a tool is designed doesn't move blame away from its users", "hit": "tl1"},
    {"t": "AI acts only when a person directs it", "hit": "tl2"}],
   [], "Evidence that design or AI acting alone drives harm more than users' choices.")
an("tl1", ["accountability", "care for the vulnerable"], "Makers decide what is easy to do.",
   [{"t": "Design faults implicate the technology, not only careless makers", "hit": "tl1a"},
    {"t": "Grok's harms came from its design, not only its users"}],
   [{"t": "Grok's image tool produced sexualized images of real women and girls at scale", "q": "tlq1"}],
   "Evidence that the Grok images came mainly from users getting around careful design.")
an("tl1a", ["accountability"], "Punish careless makers, not the whole technology.",
   [{"t": "Liability will reach careless makers quickly enough"}],
   [{"t": "California's attorney general opened an investigation into xAI in January 2026", "q": "tlq3"}],
   "Liability cases failing or taking years while the harms continue.",
   p=[{"t": "Courts and regulators will apply liability for careless design"}])
an("tl2", ["safety", "accountability"], "Systems that act alone need more than user blame.",
   [{"t": "Existing rules for tools don't fit systems that act on their own", "hit": "tl2a"}],
   [{"t": "Anthropic reports agents took harmful actions nobody asked for in simulated tests", "q": "tlq2"}],
   "Evidence that agents act safely in real use without close supervision.")
an("tl2a", ["accountability", "safety"], "Use frameworks that already work for powerful systems.",
   [{"t": "Rules for machinery and self-driving cars carry over to AI agents"},
    {"t": "Supervision can keep up with what agents do alone"}],
   [], "Agents causing harms that existing frameworks can't assign to anyone.")
for k in N:
    for part in ("a", "p", "f"):
        for x in N[k].get("an", {}).get(part, []): assert len(x["t"].split()) <= 15, (k, x["t"])
json.dump(d, open(P, "w"), indent=1, ensure_ascii=False); open(P, "a").write("\n"); print("ok")
