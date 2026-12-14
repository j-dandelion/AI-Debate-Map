# Approach v2: verdicts and anatomies for noethics. Figures from the existing reviewed bodies.

# Review (Dec 14, 2026): one content reviewer and one blind-verdict reviewer (Opus; Haiku isn't offered in this environment).
# Applied 3 content fixes: neq1 basis: 'Anthropic's use of pirated books wasn't fair use' could read as ruling on training; the ruling was about the pirated copies (training itself was found fair use). Now 'copying of pirated books'.; neq3 moves: ne2a marked 'fits' an Unknown verdict, which would tag it as evidence-backed when the only evidence is Google's own figure; now 'partly', matching ne2a1.; ne3 anatomy: hit ne3a was on 'Costs fall mainly on people other than AI's main users', but ne3a doesn't dispute who bears the costs; it disputes that uneven costs settle the ethics. Left the first assumption unchallenged and added the assumption ne3a really hits.
# Declined: ne1's summary says 'collapsing entry-level hiring' while its body and neq2 say employment 'fell well below where it would otherwise be'; the summary overstates, but it is outside this change. Flag for a later run.; neq5 'settled' rests on one EEA review, but the lead-in-petrol case is broad consensus and the question is narrow ('some' warnings proved right); left.; neq4 'leans yes' on one audit study is honest for the map's sources; other audits exist but aren't cited.; ne0 values 'autonomy' is
# Values-heavy debate: every end point is a values end point, so none links to a question.
# Google's per-prompt energy figure is its own measure of its own product, so that question stays unknown.
# Blind pass: Blind verdicts all agreed.
import json
P = "data/threads/noethics.json"; d = json.load(open(P)); N = {n["id"]: n for n in d["nodes"]}
Q = lambda **k: dict(checked="2026-12", **k)
d["qs"] = [
 Q(id="neq1", kind="facts", q="Are there documented harms involving AI?", level="settled", says="Strong consensus: yes, several",
   basis="In January 2026 Grok was used to make sexualized images of real women and girls; a New York Times estimate in a House Judiciary record counted more than 3 million in a matter of days. A judge ruled that Anthropic's copying of pirated books wasn't fair use, and Anthropic paid $1.5 billion to settle, as The Next Web reports. Courts have dealt with hundreds of cases of citations that AI invented, according to the UIC Law Library. The replies defending the opening accept that these harms are real and dispute who they belong to or how large they are.",
   quality="court records, a court-approved settlement and news estimates, from several independent sources",
   change="Findings that the reported cases were misattributed or did not happen.",
   src=["grok_count", "bartz", "halluc_uic"], indep=["grok_count", "bartz", "halluc_uic"],
   moves={"ne0": "against", "ne1": "fits", "ne1a": "fits", "ne1a1": "fits", "ne3": "fits"}),
 Q(id="neq2", kind="facts", q="Has employment fallen for young workers in the jobs most exposed to AI?", level="leans", says="Leans yes, for that group; not for jobs overall so far",
   basis="Stanford's Digital Economy Lab finds employment for 22- to 25-year-olds in the jobs most exposed to AI has fallen well below where it would otherwise be, while overall employment keeps growing. The Budget Lab at Yale found no clear AI-linked shift in the occupational mix of US jobs in October 2026, and says its analysis is early and will be updated.",
   quality="independent research groups' early analyses; they measure different things",
   change="Later updates showing young workers in exposed jobs recovering, or a broad shift across all jobs.",
   src=["canaries", "yale_track"], indep=["canaries", "yale_track"],
   moves={"ne1": "fits", "ne2a": "partly", "ne2a1": "fits", "ne3": "fits"}),
 Q(id="neq3", kind="facts", q="Does a typical AI text prompt use little energy?", level="unknown", says="Unknown beyond Google's own figure",
   basis="Google reported in 2025 that a median text prompt to its Gemini assistant uses about 0.24 watt-hours, roughly what a TV uses in under nine seconds. That is Google's measure of its own product. The IEA's work on energy demand from AI, cited on the map, is about data centers' total demand, which a critic's reply treats as a planning problem for whole regions.",
   quality="a company's report on its own product",
   change="Independent measurements of per-prompt energy across several AI services.",
   src=["google", "iea_dem"], moves={"ne2a": "partly", "ne2a1": "partly"}),
 Q(id="neq4", kind="facts", q="Do AI résumé-ranking tools favor some names over others?", level="leans", says="Leans yes, in one audit",
   basis="University of Washington researchers sent the same résumé to AI ranking tools many times with only the name changed, and found the tools favored some names. The defenders' reply uses the same study to argue that bias is easier to catch in software than in people, since a similar audit of human hiring managers is far harder.",
   quality="one university audit study",
   change="Repeated audits of hiring tools in use finding no name effect.",
   src=["uw_bias"], indep=["uw_bias"], moves={"ne2a": "partly", "ne2": "fits"}),
 Q(id="neq5", kind="facts", q="Have some early warnings about a new technology proved right?", level="settled", says="Strong consensus: yes, in some cases",
   basis="The European Environment Agency's review of lead in petrol documents a case where early warnings about a technology turned out to be understated. Holders of the opening point to alarms about novels, calculators and video games that look overblown in hindsight. So the history cuts both ways, and calling a reaction a panic doesn't show whether it is right.",
   quality="a government agency's historical review",
   change="Historical work showing the lead warnings were overstated; the open question is which past case AI resembles.",
   src=["eea_late_lessons"], indep=["eea_late_lessons"], moves={"ne0": "partly", "ne2": "fits"}),
 Q(id="neq6", kind="values", q="Do ordinary users carry any ethical weight for harms others commit with AI?", level="values", says="A values question",
   basis="One side holds that deepfakes and piracy are wrongs by specific people and companies, so the ethics belong to them and to lawmakers; the other that everyday use still raises everyday questions about consent, data and honesty.",
   moves={"ne1a": "fits", "ne1a1": "fits", "ne0": "partly"}),
 Q(id="neq7", kind="values", q="Do large net benefits settle the ethics, or does who bears the costs matter too?", level="values", says="A values question",
   basis="One side holds that technologies are judged by their overall effect, with help for those who lose out; the other that the people bearing the costs see them first, and that how costs are spread matters on its own.",
   moves={"ne3": "fits", "ne3a": "fits", "ne0": "partly"}),
]
def an(k, v, vx, a, f, ch, p=None):
    N[k]["an"] = {"v": v, "vx": vx, "a": a, "f": f, "ch": ch}
    if p: N[k]["an"]["p"] = p
an("ne0", ["progress", "autonomy"], "Tools aren't moral agents; judge what people do with them.",
   [{"t": "No documented harm raises an ethical question", "hit": "ne1"},
    {"t": "Past alarms about technology were overblown, so this one is too", "hit": "ne2"},
    {"t": "Those who see no concerns see the whole picture", "hit": "ne3"}],
   [{"t": "Some past alarms, about novels or video games, look overblown now", "q": "neq5"}],
   "A documented harm the position can't explain away.",
   p=[{"t": "Dwelling on hypothetical harms will slow real benefits"}])
an("ne1", ["truth", "care for the vulnerable"], "A universal claim falls to one clear counterexample.",
   [{"t": "The harms listed are ethical questions, not only policy ones", "hit": "ne1a"}],
   [{"t": "One estimate counted over 3 million Grok sexualized images in days", "q": "neq1"},
    {"t": "Anthropic paid $1.5 billion to settle pirated-book claims", "q": "neq1"},
    {"t": "Young workers' employment in exposed jobs has fallen", "q": "neq2"}],
   "Evidence that the cited harms didn't happen or weren't linked to AI.")
an("ne1a", ["accountability", "autonomy"], "Blame belongs to those who commit or can prevent wrongs.",
   [{"t": "Ordinary use raises no questions of its own", "hit": "ne1a1"},
    {"t": "Laws against misuse will reach the abusers"}],
   [{"t": "Deepfakes and piracy were done by specific people and companies", "q": "neq1"}],
   "Showing ordinary use itself feeds the harms it names.")
an("ne1a1", ["fairness", "privacy", "truth"], "Everyday choices about tools still carry small ethical weight.",
   [{"t": "Users can reasonably weigh where a tool came from"},
    {"t": "'Mostly fine' and 'no concerns' are different positions"}],
   [{"t": "Anthropic paid $1.5 billion over pirated books", "q": "neq1"}],
   "Showing users' choices have no bearing on consent, data or honesty.")
an("ne2", ["truth"], "Each concern needs its own answer, not a label.",
   [{"t": "Every concern has evidence that would need answering", "hit": "ne2a"}],
   [{"t": "Early warnings about lead in petrol were understated", "q": "neq5"}],
   "Good answers to every concern on the map, one by one.")
an("ne2a", ["progress", "truth"], "Check the numbers before accepting a worry.",
   [{"t": "Showing a concern is smaller removes it", "hit": "ne2a1"},
    {"t": "Easy auditing means bias will actually be caught and fixed"}],
   [{"t": "Google reports about 0.24 watt-hours per median Gemini text prompt", "q": "neq3"},
    {"t": "Yale found no clear AI-linked shift in the job mix", "q": "neq2"},
    {"t": "UW researchers caught AI ranking tools favoring some names", "q": "neq4"}],
   "Careful measurement showing a concern larger than critics claimed.")
an("ne2a1", ["truth"], "A smaller concern is still a concern.",
   [{"t": "Total effects matter even when each use is small"}],
   [{"t": "Data centers' total demand is a planning problem for regions"},
    {"t": "Young workers in AI-exposed jobs fell behind their peers", "q": "neq2"}],
   "Showing the concerns vanish, not just shrink, when measured.")
an("ne3", ["fairness", "livelihood"], "Those who bear the costs see them first.",
   [{"t": "Costs fall mainly on people other than AI's main users"},
    {"t": "Uneven costs count against a technology even if net benefits are large", "hit": "ne3a"}],
   [{"t": "Demand for freelance writing, translation and illustration has fallen"},
    {"t": "Women and girls were targeted with sexual deepfakes at scale", "q": "neq1"}],
   "Evidence that AI's costs are spread evenly across users and non-users.")
an("ne3a", ["progress", "livelihood"], "Judge technologies by net effect, helping those who lose.",
   [{"t": "AI's benefits will be large enough to outweigh its costs"},
    {"t": "Someone will actually help the people who lose out"}],
   [{"t": "Cars, electricity and the internet all created losers"}],
   "Benefits falling short, or losers left without help.",
   p=[{"t": "AI will bring faster science and earlier diagnoses"}])
for k in N:
    for part in ("a", "p", "f"):
        for x in N[k].get("an", {}).get(part, []): assert len(x["t"].split()) <= 15, (k, x["t"])
json.dump(d, open(P, "w"), indent=1, ensure_ascii=False); open(P, "a").write("\n"); print("ok")
