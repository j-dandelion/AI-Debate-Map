# Approach v2: verdicts and anatomies for south. Figures from the existing reviewed bodies.
import json
P = "data/threads/south.json"; d = json.load(open(P)); N = {n["id"]: n for n in d["nodes"]}
Q = lambda **k: dict(checked="2026-12", **k)
d["qs"] = [
 Q(id="stq1", kind="facts", q="Is AI computing capacity concentrated in a few rich countries?", level="leans", says="Leans yes",
   basis="A 2025 Oxford study found only 32 countries host AI data centers, with US and Chinese companies running over 90% of them. Brookings puts Africa and Latin America together at about 3% of global AI computing capacity.",
   quality="an academic mapping study and a think-tank analysis", change="New capacity spreading to many more countries.",
   src=["oxford_compute", "brookings_divide"], indep=["oxford_compute", "brookings_divide"], moves={"gs0": "fits", "gs2a": "fits", "gs2": "partly"}),
 Q(id="stq2", kind="facts", q="Is the AI usage gap between richer and poorer countries widening?", level="unknown", says="Unknown; one company's data says yes",
   basis="Microsoft measured AI use at 28.8% of working-age people in the Global North and 16.2% in the South by mid-2026, and says the gap keeps widening. That rests on Microsoft's own telemetry, with no independent survey on the map.",
   change="Independent surveys of AI use by country.", src=["ms_q2_2026", "ms_h2_2025"], moves={"gs1a": "fits", "gs1": "partly"}),
 Q(id="stq3", kind="facts", q="Do people in poorer countries use AI more for learning?", level="unknown", says="Unknown; one company's data says yes",
   basis="Microsoft's consumer Copilot data shows a higher share of education and learning use in the Global South. No independent source on the map checks it.",
   change="Independent studies of what AI is used for by region.", src=["ms_q2_2026"], moves={"gs1": "fits"}),
 Q(id="stq4", kind="values", q="Is renting AI computing from abroad good enough, or do countries need their own?", level="values", says="A values question",
   basis="One side compares it to chips and airplanes few countries make; the other weighs data processed abroad under foreign companies and laws.",
   moves={"gs2": "fits", "gs2a": "fits"}),
 Q(id="stq5", kind="values", q="Should communities control whether their language and data train AI?", level="values", says="A values question",
   basis="Māori groups objected when a speech model included their language without their say; a Māori broadcaster built its own model under community control.",
   moves={"gs3": "fits", "gs3a": "fits"}),
]
N["gs1a"]["q"] = "stq2"
def an(k, v, vx, a, f, ch, p=None):
    N[k]["an"] = {"v": v, "vx": vx, "a": a, "f": f, "ch": ch}
    if p: N[k]["an"]["p"] = p
an("gs0", ["fairness", "autonomy"], "Those who supply the work should share the gains and the say.",
   [{"t": "Poorer countries gain little from AI", "hit": "gs1"}, {"t": "Owning computing matters", "hit": "gs2"},
    {"t": "Access alone isn't enough", "hit": "gs3"}],
   [{"t": "Only 32 countries host AI data centers (Oxford, 2025)", "q": "stq1"}],
   "Poorer countries gaining a fair share of AI's benefits.")
an("gs1", ["access", "progress"], "Cheap tools can let poorer places skip steps.",
   [{"t": "Use in poorer countries will catch up", "hit": "gs1a"}],
   [{"t": "Microsoft: more learning use in the Global South", "q": "stq3"}],
   "The usage gap widening in independent data.")
an("gs1a", ["fairness"], "Check whether the gap is closing.",
   [{"t": "Today's widening gap will continue"}],
   [{"t": "Microsoft: 28.8% use in the North, 16.2% in the South", "q": "stq2"}],
   "Use in the South growing faster than in the North.",
   p=[{"t": "Poorer countries will fall further behind on AI use"}])
an("gs2", ["access"], "Use matters more than ownership.",
   [{"t": "Renting carries no real dependence", "hit": "gs2a"}],
   [], "Cloud access being cut off or priced out of reach.")
an("gs2a", ["autonomy", "privacy"], "Countries should control their own data.",
   [{"t": "Foreign hosting means foreign control"}],
   [{"t": "Africa and Latin America: about 3% of global AI computing", "q": "stq1"}],
   "Local rules governing data held abroad.")
an("gs3", ["autonomy", "human dignity"], "Communities should consent to use of their data.",
   [{"t": "Refusal is the only answer to taken data", "hit": "gs3a"}],
   [{"t": "Māori groups objected to Whisper including their language"}],
   "Communities choosing to share data freely.")
an("gs3a", ["autonomy", "creativity"], "Ownership, not refusal, answers taken data.",
   [{"t": "Communities can build their own AI"}],
   [{"t": "Te Hiku Media's te reo Māori model: about 92% accuracy"}],
   "Community-run models failing for lack of resources.")
for k in N:
    for part in ("a", "p", "f"):
        for x in N[k].get("an", {}).get(part, []): assert len(x["t"].split()) <= 15, (k, x["t"])
json.dump(d, open(P, "w"), indent=1, ensure_ascii=False); open(P, "a").write("\n"); print("ok")
