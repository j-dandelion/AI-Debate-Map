# Approach v2: verdicts and anatomies for privilege. Figures from the existing reviewed bodies.

# Review (Dec 14, 2026): one content reviewer and one blind-verdict reviewer (Opus; Haiku isn't offered in this environment).
# Applied 8 content fixes: pvq1 quality: the 92% figure comes from a survey LSC commissioned and, by its own account, uses in its advocacy for legal-aid funding. Quality now says the survey was run by NORC at the University of Chicago for LSC, which funds legal aid and uses it in advocacy (both stated on justicegap.lsc.gov).; pvq2 basis and quality: quality said 'no study of outcomes', but the MIT Technology Review article reports a study of 4.5 million federal civil cases finding people without lawyers still lose far more often, unchanged with AI. Basis now names that study and its limits (can't tell who used AI); quality fixed. The 11%-to-17% figures now carry their years (2022, 2025). Level stays unknown.; pvq4 quality: 'one randomized trial' left out that it ran six weeks, in one country, and was reported by the World Bank team that ran it.; pvq5 basis: said detectors 'most often wrongly accuse' non-native wri
# Declined: pvq1 indep: lsc_gap is LSC's own study and LSC, by its own account, uses it in its advocacy, so 'independent' is arguable. The survey was run by NORC on a probability panel, and the size of the US justice gap isn't seriously disputed, so leans is kept with the quality line now saying who ran it and why. An independent source (another legal-needs survey) would settle the point.; pvq2 could arguably be 'leans no' given the 4.5-million-case study, but that study can't separate AI users from others,
# Both end points (pv1a, pv2a) are values end points, so none links to a question.
# Blind pass: Blind verdicts all agreed.
import json
P = "data/threads/privilege.json"; d = json.load(open(P)); N = {n["id"]: n for n in d["nodes"]}
Q = lambda **k: dict(checked="2026-12", **k)
d["qs"] = [
 Q(id="pvq1", kind="facts", q="Do low-income Americans go without legal help for most serious civil problems?", level="leans", says="Leans yes",
   basis="The Legal Services Corporation's 2022 Justice Gap study finds that low-income Americans get no legal help, or not enough, for 92% of the civil legal problems that seriously affect them, such as evictions, custody fights and debt collection, and that about half doubt they could find a lawyer they could afford. LSC also reports that 63% to 70% of the problems brought to the programs it funds get no help or not enough, and that nearly a million people seeking help are turned away for lack of resources.",
   quality="a nationally representative survey run by NORC at the University of Chicago for the Legal Services Corporation, which funds legal aid and uses the study in its advocacy, plus LSC's own program data",
   change="Independent surveys finding that most serious civil problems of low-income people do get legal help.",
   src=["lsc_gap", "lsc_aid"], indep=["lsc_gap"],
   moves={"pv0": "fits", "pv1a": "fits", "pv2": "fits", "pv2a": "fits"}),
 Q(id="pvq2", kind="facts", q="Does AI legal help improve the results of people without lawyers?", level="unknown", says="Unknown; better filings, no measured gain in outcomes yet",
   basis="MIT Technology Review reported in June 2026 that judges see clearer, better-organized filings from people without lawyers who use AI. It also reported a study of 4.5 million federal civil cases: the share filed by people without a lawyer rose from about 11% in 2022 to 17% in 2025, and they still lose far more often than people with lawyers, with no change since AI arrived. That data can't show who used AI or how much of the rise AI caused.",
   quality="news reporting on one large study of federal court records, which can't tell who used AI, and on judges' accounts",
   change="Studies comparing court outcomes for people without lawyers who did and didn't use AI.",
   src=["prose_mittr"], moves={"pv0": "partly", "pv1": "partly", "pv1a": "partly"}),
 Q(id="pvq3", kind="facts", q="Do AI legal tools often give wrong answers?", level="leans", says="Leans yes, in a sizeable share of answers",
   basis="Stanford researchers found that leading AI legal research tools gave incorrect or misleading answers between 17% and 33% of the time, and that general-purpose chatbots did far worse on legal questions. Bloomberg Law reports that courts have sanctioned filers in hundreds of cases over citations an AI invented. The Markup found in 2024 that New York City's MyCity chatbot told business owners they could take workers' tips and refuse tenants with housing vouchers, both illegal.",
   quality="an independent benchmark study, news reporting on court sanctions and one investigation; error rates may differ for newer tools",
   change="Independent tests showing that current legal tools rarely give wrong or misleading answers.",
   src=["stanford_legal", "halluc_bl", "markup_mycity"], indep=["stanford_legal", "halluc_bl", "markup_mycity"],
   moves={"pv1": "fits", "pv1a": "partly", "pv2": "partly"}),
 Q(id="pvq4", kind="facts", q="Can AI tutoring raise learning where private tutors are out of reach?", level="leans", says="Leans yes, from one trial",
   basis="In a randomized World Bank trial in Nigeria, six weeks of after-school tutoring with GPT-4 produced learning gains equal to 1.5 to 2 years of ordinary schooling, in a country where private tutors are out of reach for most families. It is one trial in one country.",
   quality="one six-week randomized trial in one country, reported by the World Bank team that ran it",
   change="Repeated trials in other places finding small or no gains.",
   src=["nigeria_tutor"], indep=["nigeria_tutor"], moves={"pv0": "fits"}),
 Q(id="pvq5", kind="facts", q="Do AI-detection tools wrongly flag non-native English writers more often?", level="leans", says="Leans yes",
   basis="Stanford HAI reports a 2023 study by its researchers in which seven AI detectors were near-perfect on essays by US eighth-graders but labelled 61% of essays by non-native English students as AI-written. All seven flagged 19% of those essays, and at least one flagged 97%.",
   quality="one study of 2023 detectors, reported by its university; newer detectors may differ",
   change="Tests of current detectors finding no gap between native and non-native writers.",
   src=["detectors"], indep=["detectors"], moves={"pv0": "fits"}),
 Q(id="pvq6", kind="prediction", q="Will cheap AI help be used to justify cutting human services?", level="unknown", says="Unknown; no study on the map",
   basis="No study on the map tracks whether AI tools have led to cuts in legal aid or other services. When New York City's MyCity chatbot was caught giving illegal advice, the city kept it online and added disclaimers. Legal aid was already short before AI: LSC-funded programs turn away nearly a million people seeking help for lack of resources.",
   quality="one city's case and funding data; no direct study",
   change="Budget records showing human services cut, or kept, after AI tools were brought in.",
   src=["markup_mycity", "lsc_aid"], moves={"pv2": "partly", "pv2a": "partly"}),
 Q(id="pvq7", kind="values", q="Is imperfect help better than none for people with no alternative?", level="values", says="A values question",
   basis="One side holds that confident wrong advice can leave people worse off than knowing they don't know, especially those least able to check it. The other holds that the real comparison is facing the system alone, and that checking beats abstaining.",
   moves={"pv0": "fits", "pv1": "fits", "pv1a": "fits"}),
 Q(id="pvq8", kind="values", q="Should the answer to unaffordable help be more human services, AI, or both?", level="values", says="A values question",
   basis="One side holds that the direct fix is paying for lawyers and staffed services, and that AI risks becoming an excuse for cuts. The other holds that people need help now, and that AI can stretch the services that exist while the push for funding goes on.",
   moves={"pv2": "fits", "pv2a": "fits"}),
]
def an(k, v, vx, a, f, ch, p=None):
    N[k]["an"] = {"v": v, "vx": vx, "a": a, "f": f, "ch": ch}
    if p: N[k]["an"]["p"] = p
an("pv0", ["access", "fairness"], "Judge a rule by who pays its costs.",
   [{"t": "AI help is good enough to be worth having", "hit": "pv1"},
    {"t": "Human help won't become affordable soon", "hit": "pv2"}],
   [{"t": "Low-income Americans lack enough legal help for 92% of serious civil problems", "q": "pvq1"},
    {"t": "Self-represented federal filings rose from about 11% to 17%", "q": "pvq2"},
    {"t": "GPT-4 tutoring in Nigeria matched 1.5 to 2 years of schooling", "q": "pvq4"},
    {"t": "AI detectors wrongly flagged non-native English writers far more often", "q": "pvq5"}],
   "Evidence that people without alternatives end up worse off using AI than not.")
an("pv1", ["safety", "care for the vulnerable"], "Protect the people least able to catch errors.",
   [{"t": "Bad advice leaves people worse off than none", "hit": "pv1a"},
    {"t": "People without lawyers are least able to catch AI's errors", "hit": "pv1a"}],
   [{"t": "Legal AI tools gave wrong or misleading answers 17% to 33% of the time", "q": "pvq3"},
    {"t": "No measured gain yet in self-represented people's chances of winning", "q": "pvq2"},
    {"t": "New York City's MyCity chatbot gave illegal advice", "q": "pvq3"}],
   "Studies showing people who use AI legal help do better than those without it.")
an("pv1a", ["access", "fairness"], "Compare with the real alternative, not the ideal one.",
   [{"t": "People will check AI answers when warned to"},
    {"t": "AI's errors cost less than the mistakes it prevents"}],
   [{"t": "Judges report better-written filings from people without lawyers who use AI", "q": "pvq2"},
    {"t": "Low-income people lack enough help for most serious legal problems", "q": "pvq1"}],
   "Evidence that people using AI alone fare worse in court than those with no help.")
an("pv2", ["care for the vulnerable", "accountability"], "Public duties shouldn't be handed to a cheap bot.",
   [{"t": "Funding for human help can be won", "hit": "pv2a"},
    {"t": "Cheap AI will be used to justify cuts"}],
   [{"t": "New York City kept its chatbot online after it gave illegal advice", "q": "pvq6"}],
   "Evidence that AI tools came with more funding for human services, not less.",
   p=[{"t": "Budget-cutters will point to chatbots as good enough"}])
an("pv2a", ["access", "progress"], "Help people now while pushing for more.",
   [{"t": "AI can be added without being used to justify cuts"}],
   [{"t": "LSC-funded programs turn away nearly a million people for lack of resources", "q": "pvq1"}],
   "Evidence that legal aid offices using AI serve no more people.",
   p=[{"t": "AI will stretch the help legal aid offices already give"}])
for k in N:
    for part in ("a", "p", "f"):
        for x in N[k].get("an", {}).get(part, []): assert len(x["t"].split()) <= 15, (k, x["t"])
json.dump(d, open(P, "w"), indent=1, ensure_ascii=False); open(P, "a").write("\n"); print("ok")
