# Approach v2: verdicts and anatomies for meta. Figures from the existing reviewed bodies.

# Review (Dec 14, 2026): one content reviewer and one blind-verdict reviewer (Opus; Haiku isn't offered in this environment).
# Applied 15 content fixes: mtq3 question reworded to what m1 and the evidence address (does objection fade with knowledge); no move claims ignorance drives resistance.; mtq3 basis: the explanation finding came from the first of the three ETH experiments, as the body says, not all three.; mtq4 basis: removed the contradiction that no study checks self-reports against measurement (METR does); now says broad self-reports outside coding.; mtq5 quality: the support study's data came through the AI tool's vendor (checked in the NBER/QJE paper), so 'independent of AI companies' is softened to 'independent researchers'.; mtq9 basis: 'past craft losses were met with support' stated contested history as fact; now matches m3a1a (no bans; support is the right answer).; m1: replaced an assumption the move argues for with one m1a actually challenges.; m1b1: 'proved largely right' overstated the move, which says the worries are 
# Declined: mtq1 could arguably be 'settled' (repeated Pew surveys plus YouGov); left at leans since it's US only and one pollster dominates.; mtq2 'unknown': polls outside the map (e.g. Pew on whether regulation will go far enough) may speak to rules versus bans; left as is since the basis says 'no survey on the map asks'. A lead for sourcing.; m2a1 tk ('The typical skeptic wants rules') asserts more than mtq2's unknown verdict; tk is outside this gen script, but once tk folds into basis it should be recon
# Mostly a values debate. Three facts end points link to questions: m2a1 -> mtq2 (unknown), m4a1a -> mtq5 (leans), m4a2a -> mtq6 (unknown).
# Blind pass: Kept against: mtq1 stays leans (blind: settled; US only, mostly one pollster); mtq3 and mtq4 stay unknown (blind: leans no; few, small or self-reported studies); mtq6 stays unknown (blind: contested). mtq5 left at leans for newer workers, which matches the blind's 'depends on the worker'.
import json
P = "data/threads/meta.json"; d = json.load(open(P)); N = {n["id"]: n for n in d["nodes"]}
Q = lambda **k: dict(checked="2026-12", **k)
d["qs"] = [
 Q(id="mtq1", kind="facts", q="Is concern about AI widespread and growing among US adults?", level="leans", says="Leans yes, in the US",
   basis="Pew's survey of 3,488 US adults in June 2026 found 52% more concerned than excited about AI in daily life, up from 37% in 2021, and 55% of 18-to-29-year-olds, the first time a majority of that group said so. A separate Pew survey of 5,119 adults in February 2026 found 40% expected AI to harm society over the next 20 years and 16% expected it to help, and 63% said AI is advancing too quickly. TechCrunch reports an Economist/YouGov poll in which over 70% of Americans said AI is advancing too quickly. The surveys measure concern, not its reasons.",
   quality="large national surveys by an independent pollster, repeated over years; US only; one further poll as reported by TechCrunch",
   change="Later surveys showing concern falling, or other pollsters finding much lower concern.",
   src=["pew", "pew_ai_jun26", "backlash"], indep=["pew", "pew_ai_jun26"],
   moves={"m0": "partly", "m2": "partly", "m2a1": "fits", "m4": "fits", "m4a2": "fits"}),
 Q(id="mtq2", kind="facts", q="Do most people who worry about AI want rules rather than a ban?", level="unknown", says="Unknown; no survey on the map asks",
   basis="Pew's June 2026 survey found 52% more concerned than excited, 37% equally both and 9% more excited, but it asked only about concern and excitement, not what people want done. In 'The Moralization of Artificial Intelligence', most participants did not oppose using AI, while most of those who did said their views would not change even if AI proved beneficial. That most critics want rules, and that the hard line is a loud minority, is an interpretation the surveys didn't measure.",
   quality="surveys of concern and one study of attitudes; none asks about bans versus rules",
   change="A survey asking concerned people whether they want AI refused, paused or regulated.",
   src=["pew", "moral"], moves={"m2a1": "partly", "m2a": "partly", "m0": "partly"}),
 Q(id="mtq3", kind="facts", q="Does objection to AI fade as people learn how it works?", level="unknown", says="Unknown; small studies point the other way",
   basis="In the first of three ETH Zurich experiments of 100 people each, described by the researcher Ionela Bara in Scientific American, a short explanation of how image generators work made people judge making and profiting from AI art less morally acceptable; their aesthetic ratings didn't change. The study used one artist's style and one image generator, and knowledge was given, not measured. In 'The Moralization of Artificial Intelligence', most opponents said benefits wouldn't change their view, which the authors read as moral intuition rather than fear. UBC reports the strongest bias against AI art among people who see creativity as uniquely human.",
   quality="small experiments, mostly about AI art; the Scientific American piece is the researcher's own account",
   change="Larger studies comparing what people know about AI with how strongly they object, beyond art.",
   src=["sciam_art", "moral", "ubc_art"], moves={"m1": "fits", "m0": "partly", "m3a1": "partly"}),
 Q(id="mtq4", kind="facts", q="Do people judge AI's effect on their own work accurately?", level="unknown", says="Unknown; one trial found a large gap",
   basis="In METR's early-2025 controlled trial, experienced developers believed AI had made them about 20% faster; it had made them 19% slower. METR's February 2026 follow-up said newer tools probably make developers faster, but called its new measurement unreliable. In Pew's February 2026 survey, 30% of adults said chatbots help their productivity and 5% that they hurt it; no study on the map checks such broad self-reports, outside coding, against measured output.",
   quality="one small controlled trial of experienced developers, plus self-reports",
   change="Trials in several kinds of work comparing workers' own estimates with measured output.",
   src=["metr", "metr_uplift26", "pew_ai_jun26"], moves={"m4a1": "fits", "m4a": "partly", "m4a2a": "partly"}),
 Q(id="mtq5", kind="facts", q="Does AI help measurably raise output at work?", level="leans", says="Leans yes for newer workers in some jobs; unclear for experts",
   basis="A National Bureau of Economic Research study of over 5,000 customer-support agents found AI help raised issues resolved per hour by 14% on average and by 34% for newer, less-skilled workers. In METR's early-2025 trial, experienced developers working on their own code were 19% slower with AI; METR's February 2026 follow-up said newer tools probably make developers faster but called that measurement unreliable. The two results fit AI helping newer workers more than experts, but two studies in different settings can't establish that pattern.",
   quality="one large field study in one job and one small controlled trial of experts, both by independent researchers; the field study's data came through the AI tool's vendor",
   change="Field studies in other jobs finding no gain, or trials of current tools finding experts slowed again.",
   src=["genai_work", "metr", "metr_uplift26"], indep=["genai_work", "metr", "metr_uplift26"],
   moves={"m4a1a": "fits", "m4a1": "partly", "m4a": "partly"}),
 Q(id="mtq6", kind="facts", q="Does using AI make people more favorable toward it?", level="unknown", says="Unknown; use and worry go together in surveys",
   basis="Pew's February 2026 survey of 5,119 US adults found 49% use chatbots, up from 33% in 2024. Users mostly said chatbots help them: 30% of all adults said they help productivity and 5% that they hurt, and 28% against 5% for how informed they are. Yet 40% expected AI to harm society and 16% to help, and adults under 30, who use AI most, were the most wary: 48% expected harm, against 37% of those 50 and older. Pew compares age groups, not users with non-users, so it can't show whether trying the tools changes minds.",
   quality="one large independent survey; age-group comparisons and self-reports",
   change="Studies following the same people as they start using AI, or comparing users with non-users of the same age.",
   src=["pew_ai_jun26", "pew_ai_jun26_age"], moves={"m4a2": "fits", "m4a2a": "partly", "m4a": "partly"}),
 Q(id="mtq7", kind="values", q="Should alarm about AI be judged by its best arguments, its typical ones, or past panics?", level="values", says="A values question",
   basis="One side holds that many popular arguments against AI are weaker than they sound, and that most past tech panics proved overblown; the other that a fair test sorts arguments one by one, and that a track record can't settle any one case.",
   moves={"m1a": "fits", "m1a1": "fits", "m1b": "fits", "m1b1": "fits", "m2a1": "partly"}),
 Q(id="mtq8", kind="values", q="Does objecting to AI while accepting other costly technologies undercut the objection?", level="values", says="A values question",
   basis="One side holds that inconsistency shows the stated reasons aren't the real ones; the other that it says something about the person and not about AI, and that people may refuse where refusing is cheap.",
   moves={"m0": "partly", "m3": "fits", "m3a": "fits", "m3a2": "fits", "m2a": "partly"}),
 Q(id="mtq9", kind="values", q="Do meaningful work and anti-AI norms justify limiting a tool others rely on?", level="values", says="A values question",
   basis="One side holds that losing a craft, being replaced or being treated as raw material are real losses, and that refusing builds norms; the other that past craft losses led to no bans on looms or presses, and that support is the right answer, and that anti-AI norms can land on the people AI helps most.",
   moves={"m3a1": "fits", "m3a1a": "fits", "m2b1": "fits", "m2b1a": "fits", "m2b": "partly"}),
]
for k, q in {"m2a1": "mtq2", "m4a1a": "mtq5", "m4a2a": "mtq6"}.items(): N[k]["q"] = q
def an(k, v, vx, a, f, ch, p=None):
    N[k]["an"] = {"v": v, "vx": vx, "a": a, "f": f, "ch": ch}
    if p: N[k]["an"]["p"] = p
an("m0", ["truth"], "Positions should follow a weighing of costs and benefits.",
   [{"t": "Emotion and reason pull in opposite directions", "hit": "m1"},
    {"t": "A total refusal is out of proportion to what AI involves", "hit": "m2"},
    {"t": "Treating AI unlike cars or meat reveals the real motive", "hit": "m3"},
    {"t": "The emotion charge fits critics more than enthusiasts", "hit": "m4"}],
   [{"t": "Most who opposed AI said benefits wouldn't change their view", "q": "mtq3"},
    {"t": "Pew: 52% more concerned than excited, up from 37% in 2021", "q": "mtq1"}],
   "Studies showing objectors weigh AI's costs and benefits as they do elsewhere.")
an("m1", ["truth", "creativity"], "Gut reactions can carry real moral information.",
   [{"t": "An early gut reaction is often a correct signal", "hit": "m1b"},
    {"t": "Informed objections rest on arguments that hold up", "hit": "m1a"},
    {"t": "An informed reaction is worth acting on", "hit": "m2b"}],
   [{"t": "Explaining how image generators work lowered moral ratings of AI art", "q": "mtq3"},
    {"t": "Aesthetic ratings of the images did not change"}],
   "Studies finding objections fade as people learn how AI works.")
an("m1a", ["truth"], "Arguments should be tested one by one.",
   [{"t": "Weak popular arguments are typical of the case against AI", "hit": "m1a1"}],
   [{"t": "Claims like a bottle of water per prompt are weaker than they sound"}],
   "The most repeated arguments against AI holding up on the evidence.")
an("m1a1", ["truth", "fairness", "livelihood"], "Judge a movement by its best arguments.",
   [{"t": "The four named harms are well supported elsewhere on the map"},
    {"t": "The strongest arguments fairly represent the movement"}],
   [{"t": "Stanford: entry-level hiring has fallen"},
    {"t": "A judge approved Anthropic's $1.5 billion book piracy settlement"},
    {"t": "California's attorney general opened an investigation into Grok's sexual images"}],
   "Independent work showing those four harms are smaller than reported.")
an("m1b", ["progress", "truth"], "Learn from how past alarms turned out.",
   [{"t": "Past panics' track record predicts how this one will turn out", "hit": "m1b1"},
    {"t": "AI resembles novels, radio and games closely enough to compare", "hit": "m1b1"}],
   [{"t": "Novels, radio, comics, games and the internet each set off moral panics"}],
   "Clear evidence that AI's harms exceed what earlier media caused.",
   p=[{"t": "Most current fears about AI will prove overblown"}])
an("m1b1", ["truth", "care for the vulnerable"], "Judge each technology on what it does.",
   [{"t": "AI's speed, reach and ability to act make it new"},
    {"t": "Mainstream concern about social media shows those worries were right"}],
   [],
   "Evidence that AI's new features cause no more harm than older media.")
an("m2", ["fairness", "autonomy", "accountability"], "People shouldn't bear harms they didn't agree to.",
   [{"t": "People draw hard lines when these four features combine", "hit": "m2a"},
    {"t": "Few accepted technologies combined all four", "hit": "m2a"}],
   [{"t": "Economist/YouGov: over 70% of Americans say AI advances too quickly", "q": "mtq1"},
    {"t": "Axios: eight tech firms make up nearly half of the S&P 500"}],
   "Accepted technologies with all four features meeting no hard line.")
an("m2a", ["progress", "safety"], "Regulate harms instead of refusing tools.",
   [{"t": "Critics mainly ask for refusal, not rules", "hit": "m2a1"},
    {"t": "Rules can handle AI's harms as they did cars'"}],
   [{"t": "Cars spread fast, caused road deaths and were dominated by few firms"}],
   "Evidence that rules failed to control a comparable technology's harms.")
an("m2a1", ["accountability", "safety"], "Answer the typical skeptic, not the loudest.",
   [{"t": "Concern about AI mostly means wanting rules, not refusal"}],
   [{"t": "Pew: 52% more concerned than excited; 37% equally both", "q": "mtq1"},
    {"t": "Pew didn't ask what concerned people want done", "q": "mtq2"}],
   "A survey finding most concerned people want AI banned or refused.")
an("m2b", ["progress"], "Judge a stance by what it changes.",
   [{"t": "A hard line matters only if it can stop AI", "hit": "m2b1"}],
   [{"t": "AI is already built into search, email, maps and phones"}],
   "Evidence that refusals changed what schools, employers or companies do.")
an("m2b1", ["autonomy", "creativity"], "Doing one's own work oneself matters.",
   [{"t": "Anti-AI norms can be enforced without harming people who rely on AI", "hit": "m2b1a"},
    {"t": "Refusers' signals shape what schools and employers accept"}],
   [{"t": "Top reason graduating students gave for avoiding AI: doing it themselves"}],
   "Evidence that anti-AI norms change nothing, or mostly harm vulnerable people.")
an("m2b1a", ["fairness", "care for the vulnerable", "access"], "Count who bears the cost of a norm.",
   [{"t": "AI detectors are a common way 'no AI' rules get enforced"},
    {"t": "Many people who rely on AI are already disadvantaged"}],
   [{"t": "Detectors flagged over half of non-native speakers' essays as AI-written"}],
   "Ways of enforcing such norms that don't misjudge non-native writers.")
an("m3", ["truth", "fairness"], "Judge the claim, not the claimant's consistency.",
   [{"t": "Objections to AI can rest on reasons specific to AI", "hit": "m3a"}],
   [],
   "Evidence that objectors give no reasons specific to AI.")
an("m3a", ["truth"], "Behavior shows what people really care about.",
   [{"t": "Selective refusal points to a hidden motive", "hit": "m3a2"},
    {"t": "A motive other than the stated one discredits the objection", "hit": "m3a1"}],
   [],
   "Evidence that selective refusers act consistently where refusing is cheap.")
an("m3a1", ["creativity", "human dignity", "livelihood"], "Meaning in work deserves weight.",
   [{"t": "A real loss of meaning can justify limits on AI", "hit": "m3a1a"}],
   [{"t": "Bias against AI art is strongest in those who see creativity as uniquely human", "q": "mtq3"}],
   "Evidence that objectors' stated values don't predict their opposition.")
an("m3a1a", ["progress", "access", "livelihood"], "Support people through change, without a veto.",
   [{"t": "Past craft losses are a fair model for AI"},
    {"t": "Support for people losing a craft can be provided"}],
   [{"t": "Weavers, scribes and typesetters lost crafts without looms or presses being banned"}],
   "Evidence that support for displaced workers fails, or AI's losses differ in kind.")
an("m3a2", ["the environment", "fairness"], "Act where acting is possible.",
   [{"t": "Chatbots are still optional for many people"},
    {"t": "Refusers back rules for technologies they can't avoid"}],
   [],
   "Studies finding refusers skip cheap ways to cut other energy or labor harms.",
   p=[{"t": "Opting out of AI gets harder as it spreads into everyday software"}])
an("m4", ["truth", "fairness"], "Apply the same test to both sides.",
   [{"t": "Enthusiasts' views come from identity as much as critics' do", "hit": "m4a"}],
   [{"t": "Pew: concern rose to 52% of adults and 55% of under-30s", "q": "mtq1"},
    {"t": "Claimed party split in views on AI; not checked on the map"}],
   "Evidence that enthusiasts' views track use and results, not group identity.")
an("m4a", ["truth"], "Experience is better evidence than opinion.",
   [{"t": "Firsthand use gives an accurate view of AI's value", "hit": "m4a1"},
    {"t": "Critics tend not to use the tools", "hit": "m4a2"}],
   [],
   "Evidence that users misjudge AI, or that heavy users are also critics.")
an("m4a1", ["truth"], "Measure results; don't trust impressions.",
   [{"t": "A trial of experts on their own code says something general", "hit": "m4a1a"}],
   [{"t": "METR: developers felt about 20% faster but were 19% slower", "q": "mtq4"}],
   "Trials showing users' own estimates match measured speed.")
an("m4a1a", ["progress", "access"], "Judge AI's effect on work by the broadest evidence.",
   [{"t": "Customer-support results carry over to other kinds of work"}],
   [{"t": "AI help raised issues resolved per hour 14%, and 34% for newer workers", "q": "mtq5"}],
   "Field studies finding no gains, or losses, in other jobs.")
an("m4a2", ["truth"], "Look at who actually uses AI.",
   [{"t": "Expecting harm to society means being unfavorable to the tools", "hit": "m4a2a"},
    {"t": "Age-group differences show how use relates to views"}],
   [{"t": "Pew: 49% use chatbots, yet 40% expect harm to society and 16% benefit", "q": "mtq6"}],
   "Data showing users are more favorable than non-users of the same age.")
an("m4a2a", ["truth"], "Separate views of the tools from views of society.",
   [{"t": "Finding the tools useful counts as a favorable view of AI"}],
   [{"t": "Pew: 30% say chatbots help productivity, 5% say they hurt", "q": "mtq6"}],
   "Evidence that users' worry about society comes from their own experience with the tools.")
for k in N:
    for part in ("a", "p", "f"):
        for x in N[k].get("an", {}).get(part, []): assert len(x["t"].split()) <= 15, (k, x["t"])
json.dump(d, open(P, "w"), indent=1, ensure_ascii=False); open(P, "a").write("\n"); print("ok")
