# Approach v2: verdicts and anatomies for sameness. Figures from the existing reviewed bodies.

# Review (Dec 14, 2026): one content reviewer and one blind-verdict reviewer (Opus; Haiku isn't offered in this environment).
# Applied 5 content fixes: smq1 basis: the Doshi and Hauser paper (checked: abstract and UCL/Exeter releases) finds the largest gains among less creative writers, measured by a creativity test (DAT), not less experienced ones. Corrected.; smq3 moves: sm0 marked 'fits' an Unknown prediction; nothing backs it yet, so 'partly', like sm1 and sm1a.; smq4 basis: awkward 'is cited on the map for', and it credited AfroBench with findings on 'other less-documented languages' it doesn't test. Now states what AfroBench finds, African languages only.; smq6 says-line: 'which say little' was editorial and wrong (the figures do say something: 1% to 3% of plays). Now 'which show few plays'.; smq6 moves: sm3a marked 'fits' an Unknown verdict resting on Deezer's own data; now 'partly'.
# Declined: Bodies of sm0, sm1, sm1a, sm2 and sm3 also say 'less experienced writers'; same error, outside this change. A later run should change them to 'less creative writers' (by a creativity test).; sm3a is rated strong while the only verdict on its question is Unknown, resting on Deezer's own figures; worth a ratings look later (not covered by the fit test, which applies only to leans or settled).; smq5 basis wording 'or only every language is improving' is slightly awkward but clear enough.; smq1 and
# Deezer's figures are the platform's own data with no outside check on the map, so smq6 stays unknown.
# Blind pass: Blind verdicts all agreed.
import json
P = "data/threads/sameness.json"; d = json.load(open(P)); N = {n["id"]: n for n in d["nodes"]}
Q = lambda **k: dict(checked="2026-12", **k)
d["qs"] = [
 Q(id="smq1", kind="facts", q="Do AI ideas make individual writers' stories more creative?", level="leans", says="Leans yes, in one experiment",
   basis="In an experiment by Anil Doshi and Oliver Hauser, published in Science Advances, writers given story ideas from AI produced stories rated more creative and better written, with the largest gains for writers who scored lower on a creativity test.",
   quality="one controlled experiment on short stories",
   change="Repeated experiments, or studies of real writing work, finding no gain.",
   src=["doshi"], indep=["doshi"], moves={"sm1": "fits", "sm1a": "fits", "sm3": "fits"}),
 Q(id="smq2", kind="facts", q="Does AI help make a group's creative work more alike?", level="leans", says="Leans yes, in one experiment",
   basis="The same Science Advances experiment compared the stories with one another and found the AI-assisted stories were more similar to each other. Its title states both findings: generative AI enhances individual creativity but reduces collective diversity. How large the effect is outside one experiment isn't known.",
   quality="one controlled experiment on short stories",
   change="Studies of larger bodies of work, or of writers using AI in other ways, finding no loss of variety.",
   src=["doshi"], indep=["doshi"], moves={"sm1a": "fits", "sm0": "fits", "sm1": "partly"}),
 Q(id="smq3", kind="prediction", q="Will AI make culture as a whole less varied?", level="unknown", says="Unknown",
   basis="The one experiment on the map found AI-assisted stories more alike within that experiment. No study on the map measures variety across a whole culture or field over time.",
   quality="one experiment, extended by forecast",
   change="Long-run measures of variety in published writing, music or design as AI use grows.",
   src=["doshi"], moves={"sm0": "partly", "sm1": "partly", "sm1a": "partly"}),
 Q(id="smq4", kind="facts", q="Do AI models perform much worse in many African languages?", level="leans", says="Leans yes",
   basis="AfroBench, an academic benchmark that tests models on dozens of African languages, finds they perform much worse in many of them than in English. Newer models do better, but are still well behind their English performance.",
   quality="an academic benchmark study",
   change="Benchmarks showing models at or near their English performance in these languages.",
   src=["afrobench"], indep=["afrobench"], moves={"sm2": "fits", "sm2a": "fits"}),
 Q(id="smq5", kind="prediction", q="Will AI narrow the gap between big and small languages?", level="unknown", says="Unknown",
   basis="AfroBench found newer models doing better in African languages, and researchers are building test sets and data for dozens of them. The models are still well behind English. Nothing on the map shows whether the gap is closing or only every language is improving.",
   quality="one benchmark study at a point in time",
   change="Repeated benchmarks over several model generations showing the gap with English shrinking or growing.",
   src=["afrobench"], moves={"sm2": "partly", "sm2a": "partly"}),
 Q(id="smq6", kind="facts", q="Do listeners play AI-made music much?", level="unknown", says="Unknown beyond Deezer's own figures, which show few plays",
   basis="Deezer says fully AI-generated tracks made up more than half of its daily uploads in July 2026, about 90,000 a day. Its April 2026 figures put AI tracks at 1% to 3% of plays, with up to 85% of their plays found to be fake and removed from royalty payments. These are one platform's own figures, with no outside check on the map.",
   quality="one platform's own data",
   change="Independent data on AI tracks' share of listening, on Deezer or across platforms.",
   src=["deezer", "deezer_apr"], moves={"sm3": "partly", "sm3a": "partly"}),
 Q(id="smq7", kind="values", q="Does a loss of variety across a group outweigh gains for each person?", level="values", says="A values question",
   basis="One side holds that better work for each writer, especially beginners, is what counts; the other that a culture where everyone's work converges loses something no single piece shows.",
   moves={"sm0": "fits", "sm1": "fits", "sm1a": "fits"}),
 Q(id="smq8", kind="values", q="Does a flood of AI-made work matter if audiences don't choose it?", level="values", says="A values question",
   basis="One side holds that uploads measure supply, and attention still goes to human-made work; the other that the flood still costs platforms, artists who share the royalty pool and anyone searching for music.",
   moves={"sm3": "fits", "sm3a": "fits"}),
]
for k, q in {"sm2a": "smq5", "sm3a": "smq6"}.items(): N[k]["q"] = q
def an(k, v, vx, a, f, ch, p=None):
    N[k]["an"] = {"v": v, "vx": vx, "a": a, "f": f, "ch": ch}
    if p: N[k]["an"]["p"] = p
an("sm0", ["creativity"], "A culture's variety matters, not only each piece's quality.",
   [{"t": "Many people will lean on the same few models"},
    {"t": "Tools that favor common patterns pull work toward the typical"}],
   [{"t": "AI-assisted stories were more alike in one experiment", "q": "smq2"}],
   "Long-run measures showing variety holding up as AI use grows.",
   p=[{"t": "Work made with the same models will converge in style"}])
an("sm1", ["creativity", "access"], "Help for beginners widens who can create.",
   [{"t": "Individual gains mean culture as a whole won't narrow", "hit": "sm1a"},
    {"t": "The gains reach everyone who uses the tools", "hit": "sm2"}],
   [{"t": "Writers given AI ideas wrote stories rated more creative", "q": "smq1"}],
   "Evidence that the gains vanish outside the experiment.")
an("sm1a", ["creativity"], "Collective variety counts alongside individual quality.",
   [{"t": "The loss of variety in one study extends to wider culture"}],
   [{"t": "The same study found AI-assisted stories more alike", "q": "smq2"}],
   "Studies of wider bodies of work finding no loss of variety.")
an("sm2", ["fairness", "access"], "AI's gains should reach speakers of every language.",
   [{"t": "Weaker tools leave speakers of smaller languages behind", "hit": "sm2a"}],
   [{"t": "Models perform much worse in many African languages", "q": "smq4"}],
   "Models matching their English performance in smaller languages.",
   p=[{"t": "Online content will tilt further toward English"}])
an("sm2a", ["progress", "access"], "Measuring a gap is the first step to closing it.",
   [{"t": "Better measurement will lead to closing the gap"},
    {"t": "Investment in smaller languages will keep coming"}],
   [{"t": "Newer models do better on AfroBench but trail English", "q": "smq4"}],
   "Repeated benchmarks showing the gap with English not shrinking.",
   p=[{"t": "Performance in African languages will keep improving"}])
an("sm3", ["livelihood", "creativity"], "Human work needs room to be found.",
   [{"t": "Uploads of AI-made work take attention from human work", "hit": "sm3a"}],
   [{"t": "Deezer says over half its daily uploads are fully AI-generated", "q": "smq6"}],
   "Listening data showing AI uploads draw almost no attention.")
an("sm3a", ["truth"], "Judge a flood by what people choose, not what's uploaded.",
   [{"t": "Deezer's figures reflect what listeners actually choose"},
    {"t": "Fake plays will keep being caught"}],
   [{"t": "Deezer says AI tracks draw 1% to 3% of plays", "q": "smq6"}],
   "Independent data showing AI tracks' share of listening rising.")
for k in N:
    for part in ("a", "p", "f"):
        for x in N[k].get("an", {}).get(part, []): assert len(x["t"].split()) <= 15, (k, x["t"])
json.dump(d, open(P, "w"), indent=1, ensure_ascii=False); open(P, "a").write("\n"); print("ok")
