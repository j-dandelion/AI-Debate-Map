# Approach v2: verdicts and anatomies for forced. Figures from the existing reviewed bodies.
# Review (Dec 14, 2026): one content reviewer and one blind-verdict reviewer (Opus; Haiku isn't offered in this environment).
# Applied 3 content fixes: fo3 anatomy: 'Automated bans make more mistakes than people would' is a claim fo3's own body says it doesn't make. Now 'Mistaken automated bans are common enough to matter', which fo3a's accuracy figure does challenge. 'Appeals rarely reach a human' overstated the move's 'often don't'; now matches it.; fo1a1 anatomy: 'Off switches at smaller rivals give most people a real choice' was a strawman, since the body concedes most people may not have one. Now the assumption the move really needs: switching to a rival product counts as a real way out.; fdq1 label: 'most people' rests on one US survey and one survey about customer service. The label now says 'mainly US', matching the quality line.
# Declined: fo3a1 'what would change it' could name an outside audit instead of 'published error rates'; the current wording mirrors the move's body and is acceptable.; fdq4 cites Gartner's 21% figure, which appears only in the source title, not the body; the source supports it.; fo2a assumption 'What customers say in surveys reflects how they act' is unchallenged; correct, since no reply takes it up.
# Self-reported: Google's reach figure, Klarna's chat figures and Meta's accuracy figures are each company's own; the ACCC case is allegations.
import json
P = "data/threads/forced.json"; d = json.load(open(P)); N = {n["id"]: n for n in d["nodes"]}
Q = lambda **k: dict(checked="2026-12", **k)
d["qs"] = [
 Q(id="fdq1", kind="facts", q="Do most people say they want more say over how AI is used?", level="leans", says="Leans yes, in surveys, mainly US",
   basis="In a Pew Research Center survey of 5,023 US adults in June 2025, 61% said they want more control over how AI is used in their lives, up 6 points from 2024, and only 17% were comfortable with the control they have; yet 73% said they would let AI help at least a little with day-to-day tasks. In a 2024 Gartner survey, 64% of customers said they'd prefer companies didn't use AI for customer service.",
   quality="two independent surveys of stated views, mainly in the US; what people say isn't always what they do",
   change="Surveys finding most people comfortable with the say they have, or behavior showing the stated wish doesn't hold.",
   src=["pew_control", "gartner_cs"], indep=["pew_control", "gartner_cs"],
   moves={"fo0": "fits", "fo2a": "fits"}),
 Q(id="fdq2", kind="facts", q="Does wide use of AI features show that people want them?", level="unknown", says="Unknown; reach figures can't tell choice from default",
   basis="Google says AI Overviews in its search reach more than 2.5 billion people a month, its own figure. A reach number can't separate people who chose a feature from people who got it switched on in a product they already used. Pew found 73% of US adults would let AI help at least a little with daily tasks, alongside a wide wish for more control.",
   quality="a company's own reach figure and one survey",
   change="Data on how many people keep using AI features once an easy off switch is offered.",
   src=["google_io26", "pew_control"],
   moves={"fo1": "partly", "fo1a": "fits"}),
 Q(id="fdq3", kind="facts", q="Can people easily turn off AI features in the products they use?", level="unknown", says="Unknown; some can, how many is unclear",
   basis="Australia's competition regulator alleged in 2025 that Microsoft told about 2.7 million subscribers to accept its Copilot AI and a price rise of up to 45% or cancel, and showed a cheaper plan without Copilot only once they started to cancel; Microsoft later apologized and offered refunds. Firefox added a single setting in 2026 that blocks its current and future AI features, and DuckDuckGo offers search without AI answers. No source on the map measures how many products offer an off switch.",
   quality="a regulator's allegations and a few product examples",
   change="A survey of major products' AI settings, or the outcome of the Australian case.",
   src=["accc_ms", "ms_apology", "firefox_ai", "ddg_noai"],
   moves={"fo0": "partly", "fo1a": "partly", "fo1a1": "partly"}),
 Q(id="fdq4", kind="prediction", q="Will companies keep an easy route to a person as they add support bots?", level="unknown", says="Unknown; some early adopters have moved back",
   basis="Klarna said its AI assistant handled two-thirds of its customer service chats in its first month in 2024, its own figure; in 2025 it began hiring people again so customers could always reach a human, after its CEO said the AI-first approach had led to lower quality. A Gartner survey published in November 2026 reported that 21% of service leaders had reduced human agent headcount because of AI, and that some of them had already rehired or planned to.",
   quality="one company's statements and one industry survey",
   change="Surveys tracking how many firms offer an easy route to a person, and how well it works for customers.",
   src=["klarna_cx", "klarna_ceo", "gartner_rehire"],
   moves={"fo2": "partly", "fo2a": "partly", "fo2a1": "fits"}),
 Q(id="fdq5", kind="facts", q="Does Meta's AI moderation make fewer mistakes than human reviewers did?", level="unknown", says="Unknown; only Meta's own figures",
   basis="Meta says its tests show its newer AI systems make 13% fewer mistakes than human reviewers and catch 10% more violations; none of the reports give its method or error rates. Of five banned accounts The New York Times raised, Meta said two were banned by mistake, two had been hacked and one was banned for a legitimate reason, all by its older tools. Insiders told The Guardian that some moderation teams had been cut by half or two-thirds.",
   quality="a company's own figures and press reports of individual cases",
   change="An outside audit, or published error rates comparing the newer systems with human reviewers.",
   src=["tnw_meta_bans", "bdnews_meta_mod", "nyt_meta_bans"],
   moves={"fo3": "partly", "fo3a": "partly", "fo3a1": "fits"}),
 Q(id="fdq6", kind="facts", q="Can users banned by automated systems get a person to review their appeal?", level="unknown", says="Required in the EU; unclear elsewhere",
   basis="The EU's Digital Services Act requires platforms to decide appeals of bans under the supervision of qualified staff, not by automated means alone. The New York Times reported a banned business owner's appeal that came back with a notice that no further review was possible, and users described how hard it was to reach anyone at Meta; more than 60,000 people signed a petition. Meta says users can appeal.",
   quality="EU law and press reports of individual cases; no data on how often appeals reach a person",
   change="Data from platforms or regulators on how many appeals a person reviews, by region.",
   src=["dsa_art20", "nyt_meta_bans", "tnw_meta_bans"],
   moves={"fo3": "partly", "fo3a": "partly", "fo3a1": "fits"}),
 Q(id="fdq7", kind="values", q="Should AI features be opt-in, or on by default with a way out?", level="values", says="A values question",
   basis="One side holds that people should choose before AI enters products they already use; the other that defaults are fine where people can turn the feature off.",
   moves={"fo0": "fits", "fo1": "fits", "fo1a": "fits", "fo1a1": "fits"}),
 Q(id="fdq8", kind="values", q="Is faster help for most customers worth a harder route to a person for some?", level="values", says="A values question",
   basis="One side weighs quick answers to routine questions at any hour; the other weighs customers who need a person and can't reach one, and bot mistakes they have to live with.",
   moves={"fo2": "fits", "fo2a": "fits", "fo2a1": "fits"}),
]
for k, q in {"fo2a1": "fdq4", "fo3a1": "fdq5"}.items(): N[k]["q"] = q
def an(k, v, vx, a, f, ch, p=None):
    N[k]["an"] = {"v": v, "vx": vx, "a": a, "f": f, "ch": ch}
    if p: N[k]["an"]["p"] = p
an("fo0", ["autonomy"], "People should choose whether AI is in their lives.",
   [{"t": "Use of default-on features doesn't show people want them", "hit": "fo1"},
    {"t": "Support bots are imposed on customers, not wanted by them", "hit": "fo2"}],
   [{"t": "In a 2025 Pew survey, 61% wanted more control over AI", "q": "fdq1"},
    {"t": "Only 17% were comfortable with the control they have", "q": "fdq1"}],
   "Evidence that most people would choose these features if asked first.")
an("fo1", ["progress", "access"], "What people keep using shows what they value.",
   [{"t": "Reaching people means they chose the feature", "hit": "fo1a"}],
   [{"t": "Google says AI Overviews reach over 2.5 billion people a month", "q": "fdq2"}],
   "Use falling sharply where people can easily turn the feature off.")
an("fo1a", ["autonomy", "fairness"], "Consent needs a real way out.",
   [{"t": "Many people can't easily turn AI features off", "hit": "fo1a1"}],
   [{"t": "Australia's regulator alleges Microsoft showed a cheaper plan only at cancellation", "q": "fdq3"}],
   "Easy, visible off switches in the most-used products.")
an("fo1a1", ["autonomy", "access"], "Choice can come from rival products and regulators.",
   [{"t": "Switching to a rival product counts as a real way out"}],
   [{"t": "Firefox added one setting that blocks its AI features", "q": "fdq3"},
    {"t": "Microsoft apologized and offered refunds after the Australian lawsuit"}],
   "Evidence that most people still can't turn AI off in products they rely on.")
an("fo2", ["access", "progress"], "Fast answers at any hour serve customers.",
   [{"t": "Customers mainly want quick answers to routine questions", "hit": "fo2a"},
    {"t": "Bot answers are accurate enough to rely on", "hit": "fo2a"}],
   [{"t": "Klarna says its bot handled two-thirds of chats in its first month"}],
   "Customer satisfaction falling where bots replace people.")
an("fo2a", ["accountability", "autonomy"], "Companies should answer for their bots' mistakes.",
   [{"t": "What customers say in surveys reflects how they act"}],
   [{"t": "In a 2024 Gartner survey, 64% preferred companies not use AI for service", "q": "fdq1"},
    {"t": "A tribunal held Air Canada liable for its chatbot's wrong answer"}],
   "Customers staying with, or preferring, firms that use bots.")
an("fo2a1", ["access", "care for the vulnerable"], "Keep a person within reach for those who need one.",
   [{"t": "An easy route to a person answers the main complaint"}],
   [{"t": "Klarna began rehiring people after its CEO cited lower quality", "q": "fdq4"},
    {"t": "Some service leaders who cut agents for AI have rehired", "q": "fdq4"}],
   "Firms cutting human agents further despite customer complaints.",
   p=[{"t": "More firms pair bots with an easy route to a person"}])
an("fo3", ["accountability", "fairness"], "People judged by a system should be able to reach a person.",
   [{"t": "Mistaken automated bans are common enough to matter", "hit": "fo3a"},
    {"t": "Appeals often don't reach a person", "hit": "fo3a"}],
   [{"t": "A banned business owner's appeal was refused further review", "q": "fdq6"},
    {"t": "A May 2026 sweep also suspended legitimate users, especially in Taiwan"}],
   "Published error rates showing few mistaken bans, and human appeals everywhere.")
an("fo3a", ["safety", "progress"], "Moderation at this scale needs automation.",
   [{"t": "Meta's own tests reflect real-world accuracy", "hit": "fo3a1"},
    {"t": "Human review where the law requires it is enough", "hit": "fo3a1"}],
   [{"t": "Meta says its newer AI makes 13% fewer mistakes than human reviewers", "q": "fdq5"},
    {"t": "The EU requires qualified staff to supervise decisions on ban appeals", "q": "fdq6"}],
   "Outside audits finding more errors than Meta reports.")
an("fo3a1", ["accountability", "truth"], "A company's accuracy claims need outside checking.",
   [{"t": "Cuts to moderation teams weaken human review"}],
   [{"t": "Meta said two of five accounts the Times raised were banned by mistake", "q": "fdq5"},
    {"t": "Insiders said some moderation teams were cut by half or two-thirds"}],
   "Published error rates and a human appeal in every region.")
for k in N:
    for part in ("a", "p", "f"):
        for x in N[k].get("an", {}).get(part, []): assert len(x["t"].split()) <= 15, (k, x["t"])
json.dump(d, open(P, "w"), indent=1, ensure_ascii=False); open(P, "a").write("\n"); print("ok")
