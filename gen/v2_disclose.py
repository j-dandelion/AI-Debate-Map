# Approach v2: verdicts and anatomies for disclose. Figures from the existing reviewed bodies.
# Blind pass: dsq3 raised to settled (it is what the law says; only the dates have moved). dsq1, dsq2, dsq4 agreed.
# Review (Dec 14, 2026): one content reviewer and one blind-verdict reviewer (Opus; Haiku isn't offered in this environment).
# Applied 6 content fixes: dsq2: the basis gave no figures and the question ('do people notice') didn't match the study, which measured impressions when authorship wasn't disclosed, not detection. Checked the cited U-M page: two experiments, 1,300+ US adults, undisclosed AI messages judged as warmly as 'human' ones, own AI use made little difference. Reworded question, basis and quality; 'leans no' kept but now shows its gap (one team, two experiments).; dsq2 change: asks for other teams' studies, matching the gap.; dsq3: added that the Article 50 duties apply from 2 August 2026 (per the cited Gibson Dunn summary), since the question is in the present tense.; ds1a anatomy: the move says disclosure is punished, not that avoiding the penalty justifies hiding; replaced with the assumption ds1a1 actually challenges (the penalty is unfair rather than information readers are owed).; ds1a1 anatomy: 'what would change it'
# Declined: dsq1 'leans yes' rests on one team (the two indep sources are the paper and its university's release about it); acceptable as leans with 13 experiments, and quality says one team.; dsq3 'leans' on what a law says is odd (the law's text would settle it), but the map's only source is a law firm's summary; left at leans.; dsq5 basis gives 'routine work doesn't need it' to the favorable side though ds1a1 also concedes it; balanced enough, left.
# Both end points are values end points, so none takes a question link.
import json
P = "data/threads/disclose.json"; d = json.load(open(P)); N = {n["id"]: n for n in d["nodes"]}
Q = lambda **k: dict(checked="2026-12", **k)
d["qs"] = [
 Q(id="dsq1", kind="facts", q="Does saying you used AI cost you trust?", level="leans", says="Leans yes",
   basis="A 2025 paper by Oliver Schilke and Martin Reimann reported 13 experiments with more than 5,000 participants in which people who disclosed AI use were trusted less, even when the use was appropriate. The drop held however the disclosure was worded and whether it was voluntary or required, and trust fell further when someone else exposed the AI use. In an Oxford University Press survey of more than 2,600 researchers, 44% worried that disclosing AI use would hurt how others saw their work.",
   quality="one research team's experiments, consistent across 13 studies, plus a publisher's survey of researchers' worries",
   change="Studies by other teams, or in real-world settings, finding no trust penalty.",
   src=["schilke_disclosure", "disclosure_az", "oup_disclosure26"], indep=["schilke_disclosure", "disclosure_az"],
   moves={"ds0": "fits", "ds1a": "fits", "ds1a1": "fits"}),
 Q(id="dsq2", kind="facts", q="Do people suspect AI wrote a personal message when nobody tells them?", level="leans", says="Leans no",
   basis="In two experiments with more than 1,300 US adults, reported by the University of Michigan, people not told who wrote an AI-written message, such as an apology, judged the sender as warmly as people told a human wrote it. Heavy AI users were no more suspicious than nonusers.",
   quality="one research team's two experiments; they measured impressions, not whether people can spot AI when asked",
   change="Studies by other teams finding that people often suspect AI in personal messages.",
   src=["disclosure_um"], indep=["disclosure_um"],
   moves={"ds1": "fits"}),
 Q(id="dsq3", kind="facts", q="Does EU law require some AI-generated content to be labeled?", level="settled", says="Strong consensus: yes, for some content",
   basis="A law firm's May 2026 summary of the EU AI Act omnibus agreement is the map's source for the Act requiring some AI-generated content to be labeled. The summary says these duties apply from 2 August 2026, and they cover some content, not everything AI touched.",
   quality="one law firm's summary of the law, not the law's text",
   change="The law's text or official guidance showing no such labeling duty, or one applying to all AI-assisted content.",
   src=["euact"], indep=["euact"],
   moves={"ds2a": "fits"}),
 Q(id="dsq4", kind="prediction", q="Would labeling everything AI touched make labels meaningless?", level="unknown", says="Unknown",
   basis="No study on the map tests whether blanket labels stop telling readers anything. In an Oxford University Press survey of more than 2,600 researchers, 74% were unclear what they were supposed to disclose.",
   quality="one publisher's survey on a related question; no direct test",
   change="Studies of how readers use AI labels when they are common versus rare.",
   src=["oup_disclosure26"], moves={"ds2": "partly", "ds2a": "partly"}),
 Q(id="dsq5", kind="values", q="When are people owed disclosure of AI use?", level="values", says="A values question",
   basis="One side says disclose where trust rests on personal effort, as with apologies, schoolwork or creative work sold as handmade; the other stresses that honest disclosure is penalized and that routine work doesn't need it.",
   moves={"ds1": "fits", "ds1a": "partly", "ds1a1": "fits"}),
 Q(id="dsq6", kind="values", q="Where does help with writing end and authorship begin?", level="values", says="A values question",
   basis="One side treats AI like spellcheck, a writing aid that has long gone unmentioned; the other says producing the words is different from fixing them.",
   moves={"ds2": "fits", "ds2a": "fits"}),
]
def an(k, v, vx, a, f, ch, p=None):
    N[k]["an"] = {"v": v, "vx": vx, "a": a, "f": f, "ch": ch}
    if p: N[k]["an"]["p"] = p
an("ds1", ["truth"], "People deserve to know how a message was made.",
   [{"t": "Disclosure's benefit to readers outweighs its cost to the writer", "hit": "ds1a"}],
   [{"t": "Most people don't suspect a personal message was written by AI", "q": "dsq2"}],
   "Evidence that readers don't care how personal messages are made.")
an("ds1a", ["fairness", "truth"], "Honesty shouldn't be punished.",
   [{"t": "The trust penalty is unfair, not information readers are owed", "hit": "ds1a1"}],
   [{"t": "13 experiments with over 5,000 people found disclosers trusted less", "q": "dsq1"}],
   "Studies finding the trust penalty fades or vanishes in real settings.")
an("ds1a1", ["truth", "human dignity"], "Honesty's cost doesn't change what honesty requires.",
   [{"t": "Trust tied to personal effort is a fair expectation"}],
   [{"t": "People trust those who disclose AI use less", "q": "dsq1"}],
   "Evidence that people don't value the effort behind apologies, graded work or handmade art.")
an("ds2", ["truth"], "A label should carry information.",
   [{"t": "AI help is like spellcheck", "hit": "ds2a"},
    {"t": "Labels lose meaning once they are everywhere"}],
   [{"t": "Writing aids such as spellcheck have not usually been mentioned"}],
   "Evidence that readers still use blanket AI labels to judge what they read.",
   p=[{"t": "Labels on everything AI touched would become noise"}])
an("ds2a", ["truth", "creativity"], "Credit the work to whoever did it.",
   [{"t": "Readers care more about who wrote the substance than who polished it"}],
   [{"t": "The EU AI Act requires some AI-generated content to be labeled", "q": "dsq3"}],
   "A workable disclosure rule that ignores who produced the substance.")
for k in N:
    for part in ("a", "p", "f"):
        for x in N[k].get("an", {}).get(part, []): assert len(x["t"].split()) <= 15, (k, x["t"])
json.dump(d, open(P, "w"), indent=1, ensure_ascii=False); open(P, "a").write("\n"); print("ok")
