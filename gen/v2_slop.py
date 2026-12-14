# Approach v2: verdicts and anatomies for slop. Figures from the existing reviewed bodies.
import json
P = "data/threads/slop.json"; d = json.load(open(P)); N = {n["id"]: n for n in d["nodes"]}
Q = lambda **k: dict(checked="2026-12", **k)
d["qs"] = [
 Q(id="sopq1", kind="facts", q="Is about half of new web writing now mostly AI-made?", level="leans", says="Leans yes, by one study",
   basis="Graphite, a digital marketing agency, ran about 55,400 English-language articles from 2020 to March 2026 through three AI detectors. Mostly AI-written articles rose to 35.9% a year after ChatGPT's launch and about 49.9% by early 2026.",
   quality="one agency's study using AI detectors, which can misclassify", change="Other studies finding a much lower share.",
   src=["graphite_2026", "axios_graphite_2026", "graphite"], indep=["graphite_2026"], moves={"sp1": "partly", "sp3a": "fits", "sp0": "partly"}),
 Q(id="sopq2", kind="facts", q="Do people-written articles still dominate Google's rankings?", level="leans", says="Leans yes, by one study",
   basis="Graphite found 86% of articles that rank in Google Search were written by people.",
   quality="one agency's study", change="Ranking studies finding AI-written pages gaining.",
   src=["graphite"], indep=["graphite"], moves={"sp1": "fits", "sp2": "partly"}),
 Q(id="sopq3", kind="facts", q="Do recommendation feeds push AI slop at new users?", level="leans", says="Leans yes, by one test",
   basis="Kapwing found 104 of the first 500 Shorts on a brand-new YouTube account were AI slop, and 278 trending channels posting only slop with 63 billion views between them.",
   quality="one company's test on one platform", change="Larger audits finding little slop in feeds.",
   src=["kapwing"], indep=["kapwing"], moves={"sp1a": "fits", "sp1": "against"}),
 Q(id="sopq4", kind="prediction", q="Will YouTube's detection efforts cut slop in feeds?", level="unknown", says="Unknown",
   basis="YouTube's CEO pledged in January 2026 to build on spam and clickbait detection to fight slop. No later measurement is on the map.",
   change="A repeat feed test showing less slop.", src=["sej_slop", "kapwing"], moves={"sp1a1": "fits", "sp1a": "partly"}),
 Q(id="sopq5", kind="facts", q="Do AI summaries cut clicks to the sites that wrote the answers?", level="leans", says="Leans yes",
   basis="In Pew's tracking of real browsing, Google users clicked a result on 8% of visits with an AI summary against 15% without. Wikipedia's human pageviews fell about 8% in 2025, which it blamed on AI summaries and chatbots, and 2026 publisher data from Chartbeat points the same way.",
   quality="independent browsing data plus site and publisher reports", change="Studies finding clicks recover as users adjust.",
   src=["pew_aio", "wiki_traffic", "sej_chartbeat26", "axios_chartbeat26"], indep=["pew_aio", "axios_chartbeat26"],
   moves={"sp2": "fits", "sp2a": "partly"}),
 Q(id="sopq6", kind="facts", q="Does training on AI-made text make models worse?", level="leans", says="Leans: only when it replaces human data",
   basis="A 2024 Nature study found models trained again and again on AI-made text degrade, losing rare details first. A 2024 follow-up found the decline when AI data replaced the original each round, but not when it was added alongside the original human data.",
   quality="peer-reviewed and preprint experiments in controlled settings", change="Evidence of decline in real models trained on today's web.",
   src=["shumailov", "gerstgrasser", "strong_collapse"], indep=["shumailov", "gerstgrasser"],
   moves={"sp2a1": "partly", "sp2a1a": "fits"}),
 Q(id="sopq7", kind="facts", q="Do Google's AI summaries hold up against their sources?", level="contested", says="Contested; depends on the questions",
   basis="In a test for the New York Times in February 2026, the summaries got about 9 in 10 hard factual questions right, but for more than half of the right answers the linked pages didn't fully back them; Google disputes the test. A 2026 study of 55,393 trending searches found about 89% of claims clearly or broadly supported by cited pages and about 4% conflicting.",
   quality="one press test and one academic study, on different kinds of searches", change="A larger test across many kinds of searches.",
   src=["sel_aio_acc26", "decoder_aio_acc26", "xu_aio26", "washu_aio26"], indep=["sel_aio_acc26", "xu_aio26"],
   moves={"sp2a2": "partly", "sp2a2a": "partly", "sp2a2a1": "partly", "sp2a": "partly"}),
 Q(id="sopq8", kind="values", q="Is a faster answer worth fewer visits to the sites that wrote it?", level="values", says="A values question",
   basis="One side puts the reader's time first; the other weighs whether the people and sites who write the answers can keep going.",
   moves={"sp2": "fits", "sp2a": "fits", "sp2a1": "fits"}),
]
for k, q in {"sp1a1": "sopq4", "sp2a1a": "sopq6", "sp2a2a1": "sopq7", "sp3a": "sopq1"}.items(): N[k]["q"] = q
def an(k, v, vx, a, f, ch, p=None):
    N[k]["an"] = {"v": v, "vx": vx, "a": a, "f": f, "ch": ch}
    if p: N[k]["an"]["p"] = p
an("sp0", ["creativity", "truth"], "Human work deserves to be found.",
   [{"t": "Slop crowds out human work people would see", "hit": "sp1"},
    {"t": "This flood differs from past junk", "hit": "sp3"}],
   [{"t": "Merriam-Webster named 'slop' its 2025 word of the year"}],
   "Readers reliably finding human work despite the volume.")
an("sp1", ["truth"], "Judge harm by what people actually see.",
   [{"t": "Readers mostly meet content through search", "hit": "sp1a"},
    {"t": "Ranking well means getting read", "hit": "sp2"}],
   [{"t": "86% of ranking articles were human-written (Graphite)", "q": "sopq2"}],
   "Studies showing slop reaching people widely.")
an("sp1a", ["truth", "care for the vulnerable"], "Feeds should not push junk unasked.",
   [{"t": "Platforms won't fix their feeds", "hit": "sp1a1"}],
   [{"t": "104 of first 500 Shorts on a new account were slop", "q": "sopq3"},
    {"t": "278 slop-only channels had 63 billion views", "q": "sopq3"}],
   "Feed audits finding little slop.")
an("sp1a1", ["accountability"], "Platforms can police their own feeds.",
   [{"t": "A CEO's pledge leads to real change"}], [],
   "Feed tests after the pledge showing no change.",
   p=[{"t": "Detection will cut slop in YouTube feeds"}])
an("sp2", ["livelihood", "creativity"], "Writers and sites need readers to survive.",
   [{"t": "Fewer clicks harm the web", "hit": "sp2a"}],
   [{"t": "Clicks: 8% with AI summaries, 15% without (Pew)", "q": "sopq5"},
    {"t": "Wikipedia human pageviews fell about 8% in 2025", "q": "sopq5"}],
   "Clicks recovering as users adjust.")
an("sp2a", ["access", "progress"], "The reader's time comes first.",
   [{"t": "Summaries are reliable", "hit": "sp2a2"},
    {"t": "Sources will keep being written without visits", "hit": "sp2a1"}],
   [], "Evidence that summaries leave readers worse informed.")
an("sp2a1", ["truth"], "Answers depend on a living source base.",
   [{"t": "Models will train on their own output", "hit": "sp2a1a"}],
   [{"t": "A 2024 Nature study: repeated AI-text training degrades models", "q": "sopq6"}],
   "Answer quality holding as sites lose traffic.")
an("sp2a1a", ["progress"], "Test the realistic case.",
   [{"t": "Human data stays in training sets"}],
   [{"t": "Adding AI data beside human data avoided decline in tests", "q": "sopq6"}],
   "Decline appearing in models trained on mixed data.",
   p=[{"t": "Quality holds if new human writing keeps being made"}])
an("sp2a2", ["truth"], "A fast answer must be right.",
   [{"t": "Hard trivia tests reflect everyday searches", "hit": "sp2a2a"}],
   [{"t": "NYT test: over half of right answers not fully backed", "q": "sopq7"}],
   "Broad tests finding summaries well backed.")
an("sp2a2a", ["truth"], "Measure accuracy on real searches.",
   [{"t": "Cited support means the answer is sound", "hit": "sp2a2a1"}],
   [{"t": "About 89% of claims backed across 55,393 trending searches", "q": "sopq7"}],
   "Larger studies finding weak support.")
an("sp2a2a1", ["safety", "care for the vulnerable"], "Context matters, especially for health.",
   [{"t": "Missing context can mislead even with sources"}],
   [{"t": "Google pulled liver-test summaries after a Guardian investigation", "q": "sopq7"}],
   "Context errors proving rare in audits.")
an("sp3", ["progress"], "The web has handled junk before.",
   [{"t": "AI junk is like past content farms", "hit": "sp3a"}],
   [{"t": "Google's 2011 Panda update affected almost 12% of searches"}],
   "Search engines failing to keep up with AI volume.")
an("sp3a", ["truth", "creativity"], "Scale changes the problem.",
   [{"t": "Cheaper production means far more junk"}],
   [{"t": "Mostly AI-written share: about 36% after a year, about half since 2025", "q": "sopq1"}],
   "AI-written share leveling off or falling.",
   p=[{"t": "Volume will grow faster than filters can handle"}])
for k in N:
    for part in ("a", "p", "f"):
        for x in N[k].get("an", {}).get(part, []): assert len(x["t"].split()) <= 15, (k, x["t"])
json.dump(d, open(P, "w"), indent=1, ensure_ascii=False); open(P, "a").write("\n"); print("ok")
