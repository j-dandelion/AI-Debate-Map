# Approach v2: verdicts and anatomies for open. Figures from the existing reviewed bodies.
import json
P = "data/threads/open.json"; d = json.load(open(P)); N = {n["id"]: n for n in d["nodes"]}
Q = lambda **k: dict(checked="2026-12", **k)
d["qs"] = [
 Q(id="opq1", kind="facts", q="Can the safety training of a downloaded model be removed?", level="leans", says="Leans yes",
   basis="MIT Technology Review reports that downloaded models can be modified to remove their safety training and used by anyone, including for cyberattacks or abuse imagery.",
   quality="press reporting on research and observed misuse", change="Safety methods that survive modification.",
   src=["open_mittr"], indep=["open_mittr"], moves={"op1": "fits", "op1a": "partly"}),
 Q(id="opq2", kind="facts", q="Is business use of AI concentrated in a few providers?", level="unknown", says="Unknown; one investor's estimate",
   basis="A World Economic Forum opinion piece cites a Menlo Ventures estimate that three providers account for about 88% of US companies' production use of AI through APIs. Menlo Ventures invests in AI companies, and the method isn't described.",
   change="An independent survey of which providers businesses use.", src=["open_wef"], moves={"op1a": "partly", "op2": "partly"}),
 Q(id="opq3", kind="prediction", q="Would open weights shift power to whoever has the most chips?", level="unknown", says="Unknown",
   basis="Anthropic's chief executive argued in August 2026 that releasing weights shifts power to whoever has the most chips; Anthropic doesn't release its main models openly. No study on the map tests the claim.",
   change="Evidence on who gains most from open-weight releases.", src=["amodei_open"], moves={"op2a": "fits", "op2": "partly"}),
 Q(id="opq4", kind="values", q="Are the benefits of openness worth risks that can't be taken back?", level="values", says="A values question",
   basis="One side weighs misuse that can't be undone once weights are out; the other weighs outside testing, avoiding lock-in and not leaving the best AI to a few companies.",
   moves={"op1": "fits", "op1a": "fits", "op2": "fits", "op2a": "partly"}),
]
N["op2a"]["q"] = "opq3"
def an(k, v, vx, a, f, ch, p=None):
    N[k]["an"] = {"v": v, "vx": vx, "a": a, "f": f, "ch": ch}
    if p: N[k]["an"]["p"] = p
an("op1", ["safety"], "Some releases can't be undone, so caution comes first.",
   [{"t": "The harm from stripped models outweighs the benefits", "hit": "op1a"}],
   [{"t": "Downloaded models can have safety training removed", "q": "opq1"}],
   "Safety methods that survive modification.")
an("op1a", ["truth", "accountability"], "Claims should be checkable by outsiders.",
   [{"t": "Defenders gain more from open weights than attackers"}],
   [{"t": "Menlo Ventures estimate: three providers, about 88% of API use", "q": "opq2"}],
   "Evidence that outside testing finds little closed testing misses.")
an("op2", ["autonomy", "access"], "No few companies should control the best AI.",
   [{"t": "Open weights spread power out", "hit": "op2a"}],
   [{"t": "Geoffrey Hinton says the fight over open models is already lost"}],
   "Evidence that open releases concentrate power anyway.")
an("op2a", ["fairness"], "Look at who can actually use the power.",
   [{"t": "Chips, not weights, decide who benefits"}],
   [], "Evidence that small players gain most from open weights.",
   p=[{"t": "Open weights shift power to the biggest chip owners"}])
for k in N:
    for part in ("a", "p", "f"):
        for x in N[k].get("an", {}).get(part, []): assert len(x["t"].split()) <= 15, (k, x["t"])
json.dump(d, open(P, "w"), indent=1, ensure_ascii=False); open(P, "a").write("\n"); print("ok")
