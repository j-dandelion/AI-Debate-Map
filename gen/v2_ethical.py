# Approach v2: verdicts and anatomies for ethical. Figures from the existing reviewed bodies.

# Review (Dec 14, 2026): one content reviewer and one blind-verdict reviewer (Opus; Haiku isn't offered in this environment).
# Applied 4 content fixes: et2a assumption 'Company-published safety tests tell users enough' was a strawman. et2a's body says those results are self-reported and that independent testing isn't standard yet. Reworded to what the move actually needs: that company-published tests count toward the testing item.; et1a fact: added 'five-year' to the News Corp deal. The $250M+ covers five years, and the other deals are quoted per year, so leaving it out changes the meaning.; etq2 basis: the openly licensed 7B training result had no source in src. Added common_pile, which is already in sources.json. 'Found them competitive' became 'report them competitive', since the copy debate notes that 'competitive' is the authors' own word.
# Declined: etq3 'leans yes, in some places': the laws exist, so this could be argued higher. But 'becoming legal requirements' depends on enforcement and spread, so leans is fair.; et1 fact on the Anthropic $1.5B settlement isn't in et1's body. It's from et1's own listed source (bartz), so kept.; etq2 and etq3 list et1 or et2 as 'partly' though neither makes the claim directly. Harmless.
# Blind pass: Kept against: etq1 stays unknown (blind: leans yes; reported big deals are a biased sample). Others agreed.
import json
P = "data/threads/ethical.json"; d = json.load(open(P)); N = {n["id"]: n for n in d["nodes"]}
Q = lambda **k: dict(checked="2026-12", **k)
d["qs"] = [
 Q(id="etq1", kind="facts", q="Do AI training-data licensing deals mostly reach large rights-holders?", level="unknown", says="Unknown; the reported deals are with large firms",
   basis="The deals with reported prices are with large firms: OpenAI's five-year deal with News Corp was reported in 2024 at more than $250 million, Google's deal with Reddit at about $60 million a year, and Amazon's deal with The New York Times at $20 million to $25 million a year. Big deals are the ones that get reported, and the map has no full count of who licensing deals reach.",
   quality="reported prices for well-known deals, not a survey of all deals",
   change="A count of licensing deals and payments that shows who receives them.",
   src=["qz_licensing"], moves={"et1": "partly", "et1a": "partly"}),
 Q(id="etq2", kind="prediction", q="Would requiring licenses for all training data shut out smaller and open developers?", level="unknown", says="Unknown",
   basis="Reported deal prices run to tens or hundreds of millions of dollars. In a November 2025 ProMarket essay, economist Christian Peukert contends that licensing contracts raise fixed costs and lock in near-exclusive access, concentrating AI and content markets. Against that, the map's copy debate cites researchers who trained 7-billion-parameter models only on public-domain and openly licensed text and report them competitive with older models trained on unlicensed text.",
   quality="deal reports, one economist's argument, and one training result on openly licensed data",
   change="Evidence on how many smaller developers can train competitive models under licensing rules.",
   src=["qz_licensing", "peukert_promarket", "common_pile"], moves={"et1a": "partly", "et1": "partly"}),
 Q(id="etq3", kind="facts", q="Are labeling, chatbot disclosure and protections for minors becoming legal requirements?", level="leans", says="Leans yes, in some places",
   basis="Bloomberg Government reported in February 2026 that some US states have passed laws requiring chatbots to disclose they aren't human and to protect minors. The EU's AI Act requires some AI-generated content to be labeled. Some companies publish their own safety test results, which are self-reported. Nothing on the map shows independent testing or liability for harm becoming standard.",
   quality="news and law-firm reporting on new laws; how well they're enforced isn't covered",
   change="The laws being repealed, delayed or left unenforced, or spreading to most places.",
   src=["chatbot_laws", "euact"], indep=["chatbot_laws", "euact"],
   moves={"et2a": "fits", "et2": "partly"}),
 Q(id="etq4", kind="values", q="How should creators' consent and pay be weighed against open competition?", level="values", says="A values question",
   basis="One side puts creators' consent and pay first. The other worries that strict licensing rules hand the field to the biggest firms. Group or statutory licenses are one proposed middle path, though Peukert's version answers the consent question differently, by not asking each rights holder.",
   moves={"et1": "fits", "et1a": "fits"}),
 Q(id="etq5", kind="values", q="Is progress on the checklist enough to justify using AI products now?", level="values", says="A values question",
   basis="One view is to use AI now while pushing for the remaining conditions; another is to wait until more of them are met. Both can accept the same facts about which laws exist.",
   moves={"et2": "partly", "et2a": "fits"}),
]
def an(k, v, vx, a, f, ch, p=None):
    N[k]["an"] = {"v": v, "vx": vx, "a": a, "f": f, "ch": ch}
    if p: N[k]["an"]["p"] = p
an("et1", ["fairness", "livelihood"], "Creators should consent to and be paid for training use.",
   [{"t": "Licensing can be fair without closing the field to smaller developers", "hit": "et1a"},
    {"t": "Creators' consent and pay matter more than the cost of training"}],
   [{"t": "Reported licensing deals are with large firms", "q": "etq1"},
    {"t": "A judge approved Anthropic's $1.5 billion book piracy settlement in 2026"}],
   "Evidence that licensing rules mainly entrench big firms while paying few creators.")
an("et1a", ["access", "fairness"], "Keep AI development open to smaller and open developers.",
   [{"t": "Licensing costs would stay too high for smaller developers"},
    {"t": "Market concentration is a worse harm than unlicensed training"}],
   [{"t": "OpenAI's five-year News Corp deal was reported at over $250 million", "q": "etq1"},
    {"t": "Peukert argues licensing contracts concentrate AI and content markets", "q": "etq2"}],
   "Smaller developers thriving under licensing rules, through open data or group licenses.",
   p=[{"t": "Strict licensing would push out smaller labs and open-model projects"}])
an("et2", ["accountability", "care for the vulnerable", "privacy"], "Makers should answer for harm they can foresee.",
   [{"t": "These conditions are extra demands each product must meet", "hit": "et2a"},
    {"t": "Liability gives makers a reason to prevent harm"}],
   [], "Evidence that these conditions don't reduce harm to users.")
an("et2a", ["progress", "accountability"], "Credit the progress already made.",
   [{"t": "Laws on paper change how products behave"},
    {"t": "Company-published safety tests count toward the testing item"}],
   [{"t": "Some US states require chatbots to disclose they aren't human", "q": "etq3"},
    {"t": "The EU AI Act requires some AI content to be labeled", "q": "etq3"}],
   "Evidence that the new laws go unenforced or don't change products.",
   p=[{"t": "More of the checklist will become baseline through law and practice"}])
for k in N:
    for part in ("a", "p", "f"):
        for x in N[k].get("an", {}).get(part, []): assert len(x["t"].split()) <= 15, (k, x["t"])
json.dump(d, open(P, "w"), indent=1, ensure_ascii=False); open(P, "a").write("\n"); print("ok")
