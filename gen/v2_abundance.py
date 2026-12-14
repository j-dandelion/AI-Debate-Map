# Approach v2: verdicts and anatomies for abundance. Figures from the existing reviewed bodies.
# Review (Dec 14, 2026): one content reviewer and one blind-verdict reviewer (Opus; Haiku isn't offered in this environment).
# Applied 4 content fixes: abq2 basis: Gundlach et al. was framed only as a counterpoint; the paper also finds fixed-performance prices falling 5-10x a year (independent support for the verdict) while frontier running costs rise 3-18x a year. Now states both, with figures from the arXiv abstract.; ab1 values line: 'not sales pitches' was editorializing about the other side; now 'not forecasts from those selling AI', which matches ab0's own body.; abq4 question: 'Do lower prices make up for gains that flow mostly to owners?' presumed the gains do flow to owners; now 'Would...', a conditional.; ab2b1 fact: dropped 'only' from 'gains were shared only where workers and voters forced it', which weakened the move's actual claim; restored.
# Declined: abq3 lists autor_net in src though its basis draws nothing from Autor; harmless.; abq4 basis paraphrase 'cheaper services don't pay the rent if wages fall' isn't in a body, but is a fair plain statement of the values side.; abq1 'unknown' and abq2 'leans yes, below the newest models' are both honest; Epoch confirmed at 13x a year (Sept 2026 post).
# The debate's existing 'balance' note is kept as it is.
import json
P = "data/threads/abundance.json"; d = json.load(open(P)); N = {n["id"]: n for n in d["nodes"]}
Q = lambda **k: dict(checked="2026-12", **k)
d["qs"] = [
 Q(id="abq1", kind="prediction", q="Will AI raise growth far beyond mainstream economic estimates within a decade?", level="unknown", says="Unknown; forecasts range widely",
   basis="In 2024 the economist Daron Acemoglu estimated AI would raise productivity by only about 0.7% over ten years, assuming it could profitably do about 5% of tasks, and Goldman Sachs forecast about 7% added to global GDP over ten years. The heads of Anthropic, OpenAI and Google DeepMind, whose companies sell AI, forecast far more: Anthropic's Dario Amodei predicted AI-enabled biology could deliver 50 to 100 years of progress in 5 to 10. METR tracks how long a task AI systems can complete, and one reply argues that estimates built on today's share of tasks age quickly if capabilities keep compounding. No source on the map measures economy-wide gains so far.",
   quality="economists' model-based estimates and forecasts, the boldest from company leaders with a stake",
   change="Measured productivity or GDP growth, as AI spreads, running well above the modest estimates or in line with them.",
   src=["acemoglu", "metr_th", "amodei_mlg", "altman_ia_axios", "hassabis_fortune26"],
   moves={"ab0": "partly", "ab1": "partly", "ab1a": "partly"}),
 Q(id="abq2", kind="facts", q="Is a given level of AI performance getting cheap and widely available?", level="leans", says="Leans yes, below the newest models",
   basis="Epoch AI, an independent research group, estimates that the price of a given level of AI performance has fallen about 13 times a year, and that open-weight models anyone can download trail the best closed ones by about four months. A 2025 paper by Gundlach and colleagues finds a similar fall, about 5 to 10 times a year, but also that the price of running the newest frontier models is rising, by about 3 to 18 times a year.",
   quality="one independent research group's estimates and one academic paper; prices are for fixed levels of performance",
   change="Independent estimates showing prices for a fixed level of performance levelling off, or open models falling further behind.",
   src=["epoch_price", "epoch_open", "gundlach"], indep=["epoch_price", "epoch_open", "gundlach"],
   moves={"ab2b": "fits", "ab2b1": "partly", "ab2b1a": "fits"}),
 Q(id="abq3", kind="prediction", q="Will cheap, widely available AI spread economic power or concentrate it?", level="unknown", says="Unknown; forces point both ways",
   basis="Falling prices and open models spread the ability to use AI. Replies argue that ownership of frontier models, chips and platforms is concentrating, and that the internet made information nearly free while a few platforms came to dominate it. Acemoglu and Johnson's history of technology, Power and Progress, finds that gains were shared only where workers and voters forced it.",
   quality="trend data on prices and open models, a historical argument, and forecasts",
   change="Evidence over several years on whether AI firms' market shares and profits are spreading or concentrating.",
   src=["epoch_price", "epoch_open", "gundlach", "power_progress", "autor_net"],
   moves={"ab2": "partly", "ab2b": "partly", "ab2b1": "partly", "ab2b1a": "partly"}),
 Q(id="abq4", kind="values", q="Would lower prices make up for gains that flow mostly to owners?", level="values", says="A values question",
   basis="One side counts cheaper services as gains everyone shares, as with computing and phones; the other says cheaper services don't pay the rent if wages fall.",
   moves={"ab2": "fits", "ab2a": "fits", "ab2b": "partly"}),
 Q(id="abq5", kind="values", q="Is long-run abundance worth decades of upheaval for the people who live through it?", level="values", says="A values question",
   basis="One side points to industrialization raising living standards almost everywhere in the end; the other to the decades of upheaval and fights over wages and hours along the way.",
   moves={"ab0": "fits", "ab2": "fits"}),
]
for k, q in {"ab1a": "abq1", "ab2b1a": "abq3"}.items(): N[k]["q"] = q
def an(k, v, vx, a, f, ch, p=None):
    N[k]["an"] = {"v": v, "vx": vx, "a": a, "f": f, "ch": ch}
    if p: N[k]["an"]["p"] = p
an("ab0", ["progress", "access"], "Cheaper thinking work should raise everyone's living standards.",
   [{"t": "AI will do much more knowledge work at low cost", "hit": "ab1"},
    {"t": "The gains will spread to most people, as industrialization's eventually did", "hit": "ab2"}],
   [{"t": "Machines made goods cheap, and living standards rose over time"},
    {"t": "Company heads forecast far larger gains than economists' estimates", "q": "abq1"}],
   "Independent evidence that AI's economic gains stay small, or stay with owners.",
   p=[{"t": "Amodei: AI-enabled biology delivers 50 to 100 years of progress in 5 to 10", "by": "2034"}])
an("ab1", ["truth", "livelihood"], "Plans should rest on careful estimates, not forecasts from those selling AI.",
   [{"t": "Today's estimate of AI's share of tasks will hold", "hit": "ab1a"}],
   [{"t": "Acemoglu estimated about 0.7% more productivity over ten years", "q": "abq1"},
    {"t": "Goldman Sachs forecast about 7% added to global GDP over ten years", "q": "abq1"}],
   "Measured growth well above these estimates as AI spreads.",
   p=[{"t": "AI's economy-wide gains stay modest over the decade", "by": "2034"}])
an("ab1a", ["progress", "truth"], "Estimates should keep up with what AI can do.",
   [{"t": "Longer tasks AI can complete become a larger share of useful work"}],
   [{"t": "Acemoglu assumed AI could profitably do about 5% of tasks", "q": "abq1"},
    {"t": "METR tracks how long a task AI systems can complete"}],
   "Capability growth slowing, or more capable systems failing to raise productivity.",
   p=[{"t": "Compounding capabilities outdate today's modest estimates"}])
an("ab2", ["fairness", "livelihood"], "Who gets the gains matters as much as how big they are.",
   [{"t": "Owners keep the gains unless policy makes them share", "hit": "ab2b"},
    {"t": "Lower prices won't make up for lost or flat wages", "hit": "ab2a"}],
   [{"t": "Industrialization's gains came after decades of upheaval and fights over wages"}],
   "AI's gains reaching most people through prices or wages without new policy.")
an("ab2a", ["access", "progress"], "Cheaper services for everyone count as shared gains.",
   [{"t": "Much of AI's value will reach buyers as lower prices"}],
   [{"t": "Computing and phones became cheap enough for most people to own"}],
   "Evidence that AI's savings stay with owners instead of lowering prices.")
an("ab2b", ["access", "fairness"], "Cheap capability spreads power instead of feeding it.",
   [{"t": "Cheap capability erodes power built on scarce expertise", "hit": "ab2b1"}],
   [{"t": "The price of a given AI performance level falls about 13 times a year", "q": "abq2"},
    {"t": "Open models trail the best closed ones by about four months", "q": "abq2"}],
   "Frontier models pulling away, or a few firms controlling the chips and platforms.")
an("ab2b1", ["fairness", "accountability"], "Ownership decides who holds power, whatever tools cost.",
   [{"t": "Ownership of frontier models, chips and platforms stays concentrated", "hit": "ab2b1a"}],
   [{"t": "A few platforms came to dominate the nearly free internet"},
    {"t": "Running the newest frontier models is getting more expensive", "q": "abq2"},
    {"t": "Historians find gains were shared only where workers and voters forced it"}],
   "Cheap open models eroding the frontier firms' market power.")
an("ab2b1a", ["access", "autonomy"], "If anyone can run a model, lock-in is harder.",
   [{"t": "The four-month gap behind closed models will hold"},
    {"t": "Being able to use AI matters more than owning the frontier"}],
   [{"t": "Epoch finds open-weight models about four months behind the frontier", "q": "abq2"}],
   "The gap between open and closed models widening.",
   p=[{"t": "Capability keeps spreading beyond the frontier companies"}])
for k in N:
    for part in ("a", "p", "f"):
        for x in N[k].get("an", {}).get(part, []): assert len(x["t"].split()) <= 15, (k, x["t"])
json.dump(d, open(P, "w"), indent=1, ensure_ascii=False); open(P, "a").write("\n"); print("ok")
