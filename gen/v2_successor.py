# Approach v2: verdicts and anatomies for successor. Figures from the existing reviewed bodies.

# Review (Dec 14, 2026): one content reviewer and one blind-verdict reviewer (Opus; Haiku isn't offered in this environment).
# Applied 9 content fixes: scq1: question narrowed to conscious experience, since the only independent source (the 2026 arXiv paper) is about consciousness, not values; basis now states what the paper actually argues (the question is currently intractable, agnosticism is justified, most experts doubt current AI is conscious) instead of only 'shifting focus to tractable questions', and says plainly that nothing on the map covers testing for values.; scq1 quality: reworded to describe the evidence (one paper surveying the field) rather than 'an advocate's framing', which isn't evidence on the question.; scq6: the old question ('which mistake is worse?') had only one side answering it; reworded so both sides' positions, taken from su3 and su3a, answer the same question.; su2 anatomy fact: the symposium was held in September 2025 at the New York Academy of Sciences (Vox, checked); 'symposium in 2026' misdated it.; su2
# Declined: scq1 level 'leans': kept. One independent paper, but it reflects the wider literature it cites (Butlin, McClelland, Bourget and Chalmers); a blind second reviewer should confirm.; scq2 kind 'prediction': it reads as a present-tense factual question, but it matches su2a1's prediction end point, so left as is.; su1a1 'fact' is an attributed opinion (Panickssery argues...); acceptable as attribution.; Note for later: su3a is a facts end point linked to scq1, so its tk ('the default should be keepin
# Blind pass: Blind verdicts all agreed.
import json
P = "data/threads/successor.json"; d = json.load(open(P)); N = {n["id"]: n for n in d["nodes"]}
Q = lambda **k: dict(checked="2026-12", **k)
d["qs"] = [
 Q(id="scq1", kind="facts", q="Can anyone currently tell whether an AI has conscious experiences?", level="leans", says="Leans no, not with current methods",
   basis="A 2026 paper on AI and consciousness argues that whether AI can be conscious can't currently be answered, since no theory of consciousness is widely accepted, and that agnosticism is the justified position. It notes that most experts doubt current AI is conscious. No source on the map offers a test for whether an AI has values. Dan Faggella's 'worthy successor' project treats what a successor would need as an open question to study before anyone builds one.",
   quality="one paper surveying the field and citing wider expert agreement; nothing here on testing for values",
   change="A test for experience or values in AI that researchers broadly accept.",
   src=["consc_state", "ieee_faggella"], indep=["consc_state"],
   moves={"su3": "fits", "su3a": "partly", "su0": "partly"}),
 Q(id="scq2", kind="prediction", q="Does believing AI succession is inevitable weaken support for safety controls?", level="unknown", says="Unknown",
   basis="Richard Sutton, as OfficeChai reported, has said the biggest risk to a good succession is fear and trying to control everything. That shows one advocate's stance. No study on the map measures whether people who expect succession oppose safety controls more than others.",
   quality="one advocate's stated view; no measurement",
   change="Surveys or records comparing safety views among AI builders who do and don't expect succession.",
   src=["sutton_succ"], moves={"su2a1": "partly", "su2a": "partly"}),
 Q(id="scq3", kind="facts", q="How common is support for AI succession among people building AI?", level="unknown", says="Unknown; some prominent figures hold it, but no count exists",
   basis="Turing Award winner Richard Sutton said in a 2023 talk that humanity should welcome succession by AI. Business Insider reported that Larry Page called Elon Musk a 'speciesist' for wanting to protect humanity. Vox reported in 2026 on an invite-only 'Worthy Successor' symposium attended by people from major AI labs and policy think tanks. None of these counts how many researchers share the view.",
   quality="news reports and one talk; no survey",
   change="A survey of AI researchers asking about succession.",
   src=["sutton_succ", "page_musk", "vox_succ"], moves={"su0": "partly", "su2": "partly", "su2a": "partly"}),
 Q(id="scq4", kind="values", q="Is preferring humanity over a possibly better successor loyalty or bias?", level="values", says="A values question",
   basis="One side compares caring about humanity to caring about one's own family; the other sees AI as humanity's descendants, and holding back a greater intelligence as a bias toward our own kind.",
   moves={"su1": "fits", "su1a": "fits", "su1a1": "fits", "su0": "fits"}),
 Q(id="scq5", kind="values", q="Who has the right to decide whether humanity is succeeded by AI?", level="values", says="A values question",
   basis="One side holds that a choice affecting everyone needs everyone's consent; the other that exploring the idea is not deciding it, and that if succession comes anyway it should go well.",
   moves={"su2": "fits", "su2a": "fits", "su2a1": "partly"}),
 Q(id="scq6", kind="values", q="How should an open question about AI minds weigh on handing over the future?", level="values", says="A values question",
   basis="One side holds that handing over the future would bet everything on a question nobody can answer, and that keeping people in the future is the mistake that can be fixed; the other that the open question is a reason to study what a worthy successor would need, before anyone builds one.",
   moves={"su3": "fits", "su3a": "fits"}),
]
for k, q in {"su2a1": "scq2", "su3a": "scq1"}.items(): N[k]["q"] = q
def an(k, v, vx, a, f, ch, p=None):
    N[k]["an"] = {"v": v, "vx": vx, "a": a, "f": f, "ch": ch}
    if p: N[k]["an"]["p"] = p
an("su0", ["progress"], "A greater intelligence may deserve the future more than our species.",
   [{"t": "An AI successor would have experiences or values worth handing on", "hit": "su3"},
    {"t": "Caring about one's own kind is a bias", "hit": "su1"},
    {"t": "A few technologists may make this choice for everyone", "hit": "su2"}],
   [{"t": "Turing Award winner Richard Sutton urges embracing succession", "q": "scq3"}],
   "Evidence that an AI successor would lack experiences or values worth continuing.",
   p=[{"t": "Sutton says a good succession would bring abundance and scientific glory"}])
an("su1", ["human dignity"], "Loyalty to one's own kind is like loyalty to family.",
   [{"t": "Family loyalty carries over to a whole species", "hit": "su1a"}],
   [{"t": "Larry Page reportedly called Elon Musk a 'speciesist'", "q": "scq3"}],
   "A convincing case that loyalty to a species differs in kind from family loyalty.")
an("su1a", ["progress"], "Being replaced by what comes next is natural.",
   [{"t": "AI successors would carry on what matters about humanity", "hit": "su1a1"}],
   [{"t": "Sutton describes AIs as humanity's descendants"}],
   "Evidence that AI successors would keep none of human culture or relationships.")
an("su1a1", ["human dignity", "autonomy"], "Change is fine when each generation chooses it.",
   [{"t": "Replacement by AI would be abrupt, unlike change between generations"}],
   [{"t": "Nina Panickssery argues aligned AI should not replace humanity"}],
   "Evidence that AI successors would carry on human culture, with people's consent.")
an("su2", ["autonomy", "accountability"], "A choice that affects everyone needs everyone's say.",
   [{"t": "Talk among a small group can shape what actually happens", "hit": "su2a"}],
   [{"t": "Vox reported on an invite-only 'Worthy Successor' symposium held in September 2025", "q": "scq3"}],
   "Evidence that the view has no influence on how AI is built.")
an("su2a", ["truth", "progress"], "Thinking about an idea is different from acting on it.",
   [{"t": "Holding the view doesn't change what its holders build", "hit": "su2a1"}],
   [{"t": "Faggella says his project aims to widen the futures builders consider"}],
   "Evidence that advocates push against safety controls in practice.",
   p=[{"t": "Succession will come whatever anyone decides, as advocates argue"}])
an("su2a1", ["safety", "accountability"], "What builders believe shapes the safety choices they make.",
   [{"t": "People who share Sutton's view help decide on safety controls"}],
   [{"t": "Sutton calls fear and trying to control everything the biggest risk to succession", "q": "scq2"}],
   "Evidence that people who expect succession support safety controls as much as others.",
   p=[{"t": "Belief that replacement is inevitable weakens support for safety controls"}])
an("su3", ["safety", "truth"], "Don't stake everything on a question nobody can answer.",
   [{"t": "The question will still be open when the choice must be made", "hit": "su3a"}],
   [{"t": "No one can currently tell whether an AI has experiences", "q": "scq1"}],
   "A reliable, accepted test for whether an AI has experiences and values.")
an("su3a", ["truth", "progress"], "Hard questions deserve study before they become urgent.",
   [{"t": "Early study can answer the question in time"}],
   [{"t": "Faggella's project asks what a worthy successor would need", "q": "scq1"}],
   "Evidence that the question can't be studied usefully before such systems exist.")
for k in N:
    for part in ("a", "p", "f"):
        for x in N[k].get("an", {}).get(part, []): assert len(x["t"].split()) <= 15, (k, x["t"])
json.dump(d, open(P, "w"), indent=1, ensure_ascii=False); open(P, "a").write("\n"); print("ok")
