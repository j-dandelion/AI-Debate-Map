# Approach v2: verdicts and anatomies for use. Figures from the existing reviewed bodies.

# Review (Dec 14, 2026): one content reviewer and one blind-verdict reviewer (Opus; Haiku isn't offered in this environment).
# Applied 4 content fixes: usq2 basis listed only points against the consumer-funding link on an 'unknown' question; added that both examples come from companies that also sell consumer products, so a holder of o1a1 would call it fair.; usq2: o1a1 marked 'fits' and o1a 'partly' on an 'unknown' verdict tilted toward o1a1, though both make definite opposite claims; both now 'partly'.; usq4 basis said science and consumer AI 'share money and models'; o1a1 only claims a money link and concedes it is loose; now 'linked by money ... a little support', matching the body.; o1 anatomy: o1a doesn't dispute that blanket refusal forgoes benefits; it disputes that the complicity claim requires refusing science uses. Assumption reworded to what o1a actually hits.
# Declined: usq1 'settled' basis mentions the self-reported Glasswing figure under a question about outside recognition; it is labelled as Anthropic's own and not in indep, so left.; o2 value 'autonomy' could arguably be 'fairness' (responsibility proportional to impact); defensible either way.; o2a assumption 'Abstaining is the right response' is implied by context rather than stated; o2a1 does hit it.
# Blind kept against: usq1 stays settled (blind: leans), matching bnq1 and nvq1, which both reviewers rated settled on the same Nobel evidence.
import json
P = "data/threads/use.json"; d = json.load(open(P)); N = {n["id"]: n for n in d["nodes"]}
Q = lambda **k: dict(checked="2026-12", **k)
d["qs"] = [
 Q(id="usq1", kind="facts", q="Has AI produced large benefits that outside bodies recognize?", level="settled", says="Strong consensus: yes, for some tools",
   basis="The work behind AlphaFold won a share of the 2024 Chemistry Nobel, and its protein predictions are used by researchers worldwide. Anthropic says an AI security project it runs reported more than 10,000 serious software vulnerabilities in about a month; that figure is Anthropic's own.",
   quality="a Nobel award and university reporting; the security figure is a company's own",
   change="The recognized results failing later checks.",
   src=["nobel", "uu", "glasswing"], indep=["nobel", "uu"],
   moves={"o1": "fits", "o1a": "partly"}),
 Q(id="usq2", kind="facts", q="Does everyday consumer use fund the research behind AI's biggest benefits?", level="unknown", says="Unknown; no figures on the map",
   basis="No figures in this debate show how much consumer revenue reaches research labs. AlphaFold is a specialized science tool, and Anthropic says its security project uses an unreleased model shared with about 50 partners, not a public chatbot, though both come from companies that also sell consumer products. A lab could fund science in other ways, and the link runs through company choices users don't control.",
   quality="no direct evidence either way; one company's description of its own project",
   change="Company accounts or independent analysis showing how consumer revenue is spent on research.",
   src=["glasswing", "uu"],
   moves={"o1a1": "partly", "o1a": "partly"}),
 Q(id="usq3", kind="values", q="Does using a product built on harms make the user share in them?", level="values", says="A values question",
   basis="One side holds that each use adds to demand and so to the harms, and that 'my part is too small' excuses every shared harm; the other that one person's use makes almost no difference to how much harm occurs. Philosophers disagree about whether responsibility comes from the difference one makes or from taking part with others.",
   moves={"o0": "fits", "o2": "fits", "o2a": "fits"}),
 Q(id="usq4", kind="values", q="Can someone back AI for science and still refuse consumer AI consistently?", level="values", says="A values question",
   basis="One side says science uses and consumer uses can be judged separately; the other that they are linked by money, so refusing one withdraws a little support from the other.",
   moves={"o1": "fits", "o1a": "fits", "o1a1": "fits"}),
 Q(id="usq5", kind="values", q="Should people who object to AI's harms abstain, or use it and push for rules?", level="values", says="A values question",
   basis="One side treats abstaining as a way to avoid taking part, or as a signal or protest; the other holds that laws, company decisions and large spending shape outcomes more, so using AI while pressing for rules does more. The two can be combined.",
   moves={"o2a1": "fits", "o2a": "partly", "o0": "partly"}),
]
def an(k, v, vx, a, f, ch, p=None):
    N[k]["an"] = {"v": v, "vx": vx, "a": a, "f": f, "ch": ch}
    if p: N[k]["an"]["p"] = p
an("o0", ["accountability"], "Taking part in a harmful system carries some responsibility.",
   [{"t": "The harms are real and tied to the product"},
    {"t": "Refusing AI costs little that matters", "hit": "o1"},
    {"t": "One person's use adds meaningfully to the harms", "hit": "o2"}],
   [],
   "Evidence that the harms aren't tied to use, or a convincing case that users bear none.")
an("o1", ["progress", "care for the vulnerable"], "Refusing a technology means refusing its good too.",
   [{"t": "The complicity argument covers all AI use, science included", "hit": "o1a"}],
   [{"t": "AlphaFold's work won a share of the 2024 Chemistry Nobel", "q": "usq1"},
    {"t": "Anthropic says its project reported over 10,000 serious vulnerabilities", "q": "usq1"}],
   "Showing the big benefits come without the uses critics object to.")
an("o1a", ["accountability"], "Judge each use by its own costs and payoffs.",
   [{"t": "Science uses and consumer uses can be separated", "hit": "o1a1"}],
   [{"t": "AlphaFold doesn't depend on anyone generating images", "q": "usq2"}],
   "Evidence that consumer use is what pays for the breakthroughs.")
an("o1a1", ["progress"], "Everyday use and breakthroughs are linked by money.",
   [{"t": "Consumer revenue reaches research labs"},
    {"t": "Labs wouldn't fund the science some other way"}],
   [{"t": "No figures on the map show where consumer revenue goes", "q": "usq2"}],
   "Labs funding the research fully from sources other than consumer products.")
an("o2", ["autonomy"], "Responsibility should match the difference one makes.",
   [{"t": "Responsibility comes only from the difference one person's choice makes", "hit": "o2a"}],
   [{"t": "One person's prompts are a tiny share of energy and revenue"}],
   "A convincing case that taking part in a shared harm carries responsibility regardless.")
an("o2a", ["accountability"], "Shared harms are made of individual choices.",
   [{"t": "Taking part in a practice carries responsibility, not just impact"},
    {"t": "Abstaining is the right response to a shared harm", "hit": "o2a1"}],
   [],
   "A view of responsibility that excuses small contributions without excusing everyone.")
an("o2a1", ["accountability", "progress"], "Pick the choices that change outcomes most.",
   [{"t": "Laws and company decisions shape AI more than abstaining"},
    {"t": "Using AI and pushing for rules don't pull against each other"}],
   [],
   "Evidence that consumer boycotts changed how AI is built more than rules did.")
for k in N:
    for part in ("a", "p", "f"):
        for x in N[k].get("an", {}).get(part, []): assert len(x["t"].split()) <= 15, (k, x["t"])
json.dump(d, open(P, "w"), indent=1, ensure_ascii=False); open(P, "a").write("\n"); print("ok")
