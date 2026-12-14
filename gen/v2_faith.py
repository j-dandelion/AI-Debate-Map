# Approach v2: verdicts and anatomies for faith. Figures from the existing reviewed bodies.

# Review (Dec 14, 2026): one content reviewer and one blind-verdict reviewer (Opus; Haiku isn't offered in this environment).
# Applied 3 content fixes: fa0 assumption: 'Most people get meaning from their jobs' pinned a stronger claim on fa0 than it makes (its text says 'many people'); now 'Jobs are a main source of meaning for many people', still hit by fa3.; fa0 assumption: 'The encyclical backs a case against AI itself' was a strawman; fa0 cites the encyclical's warning about cutting jobs to save money, not opposition to AI. Now 'The encyclical backs this case, not only limits on AI's use', which is what fa1 actually disputes.; fa3a1 'what would change it': 'large trials in which income support fails to keep wellbeing up' is already met by the OpenResearch fade-out its own reply cites, so it couldn't change anything. fa3a1 concedes cash covers only part and says structure must be rebuilt elsewhere; the test is now whether programs giving structure and status outside paid work fail.
# Declined: ftq4 'leans no' (care tech doesn't replace carers or add burden) is borderline: the main support is the Stanford nursing-home study known only from Stanford's own account, plus a before-and-after burnout survey of clinicians with no comparison group. Kept, since the quality line says both plainly and the evidence that exists points that way, but a blind reviewer could fairly call it unknown.; ftq1 uses the OpenResearch fade-out as support for 'income alone doesn't replace work', though its recip
# Values-heavy debate: two values questions; facts end points fa3a1a, fa4a and the prediction end point fa5a link to questions.
# Blind pass: Blind verdicts all agreed.
import json
P = "data/threads/faith.json"; d = json.load(open(P)); N = {n["id"]: n for n in d["nodes"]}
Q = lambda **k: dict(checked="2026-12", **k)
d["qs"] = [
 Q(id="ftq1", kind="facts", q="Does work give people wellbeing that income alone doesn't replace?", level="leans", says="Leans yes",
   basis="Rainer Winkelmann's 2014 review for IZA World of Labor finds that losing a job lowers life satisfaction even after accounting for lost income, that the non-financial cost is larger than the financial one, and that the unemployed show no sign of growing less unhappy over time; an NBER study of 3.3 million Americans measures the same gap. In the largest US cash study, run by OpenResearch, $1,000 a month raised recipients' wellbeing in the first year, but it then fell back to the comparison group's level. In Finland's basic-income trial, recipients were more satisfied with their lives and felt less mental strain than the control group. The review also finds that nearly half of people who lost a job reported no drop in satisfaction, and it is about unemployment, not automation.",
   quality="a research review, a very large study and two cash trials; none studies job loss to AI",
   change="Long-running studies in which income support alone keeps people who lost work as well off as those still employed.",
   src=["unemp_iza", "unemp_nber", "orus", "finland_bi"], indep=["unemp_iza", "unemp_nber", "orus"],
   moves={"fa0": "partly", "fa3": "partly", "fa3a": "fits", "fa3a1": "partly", "fa3a1a": "fits"}),
 Q(id="ftq2", kind="facts", q="Do most workers get meaning from their jobs?", level="contested", says="Contested; it depends on the measure",
   basis="Gallup's 2026 report finds only about one in five employees worldwide engaged at work. A 2023 Pew survey of 5,188 US workers found 47% found their job fulfilling all or most of the time, 65% had at least one close friend at work, and 39% called their job or career extremely or very important to who they are, with another 34% saying somewhat important and 27% not important. Engagement and meaning are different measures, and the Pew figures cover US workers only.",
   quality="two large independent surveys that measure different things",
   change="Surveys across countries that ask directly what people would lose without their job.",
   src=["gallup_2026", "pew_jobs23"], indep=["gallup_2026", "pew_jobs23"],
   moves={"fa0": "partly", "fa3": "partly", "fa3b": "partly"}),
 Q(id="ftq3", kind="prediction", q="Will people keep up skills that AI takes over day to day?", level="unknown", says="Unknown; one early study",
   basis="A 2025 study in Lancet Gastroenterology & Hepatology looked back at records from four Polish clinics. After an AI polyp detector came into use, experienced doctors found precancerous growths in about 22% of exams done without it, down from 28%. It wasn't a trial, so other changes in the same period could explain the drop. Fields that depend on automation can require regular practice without it; nothing on the map shows whether institutions will do so once AI makes that practice look inefficient.",
   quality="one retrospective study at four clinics",
   change="Controlled studies tracking the skills of regular AI users over time, with and without required practice.",
   src=["lancet_deskill"], moves={"fa5": "partly", "fa5a": "fits"}),
 Q(id="ftq4", kind="facts", q="Do robots and AI tools in care replace carers or add to their burden?", level="leans", says="Leans no, in the larger studies so far",
   basis="A Stanford study of about 860 Japanese nursing homes found that adopting robots came with more care workers and nurses rather than fewer, according to Stanford's account of the research. A JAMA Network Open study found that the share of US clinicians reporting burnout fell from about 52% to 39% within a month of adopting AI note-taking tools. An ethnography of one Japanese care home, reported by MIT Technology Review, found that robots added work for staff and cut into hands-on contact. None of these measures time spent with residents directly.",
   quality="one large study known from its university's account, one study of burnout before and after adoption, and one field study of a single home",
   change="Large studies finding that care robots or AI tools lead to fewer staff or less time with the people cared for.",
   src=["stanford_robots", "jama_scribe", "mittr_japan"], indep=["stanford_robots", "jama_scribe", "mittr_japan"],
   moves={"fa2": "partly", "fa4": "partly", "fa4a": "fits"}),
 Q(id="ftq5", kind="values", q="Can gains in efficiency justify replacing human work and care?", level="values", says="A values question",
   basis="One side holds that work, care and relationships have worth beyond efficiency, as Pope Leo XIV's 2026 encyclical argues. The other holds that ending drudgery is itself humane, and notes that the encyclical asks for guardrails, not rejection.",
   moves={"fa0": "fits", "fa1": "fits", "fa1a": "fits", "fa2": "partly"}),
 Q(id="ftq6", kind="values", q="Does automation free people only if its gains are shared?", level="values", says="A values question",
   basis="One side sees time freed from tedious work as a gain in itself. The other holds that free time is a blessing with an income and a curse without one, so who gets the gains decides whether people are freed or discarded.",
   moves={"fa2": "fits", "fa2a": "fits"}),
]
for k, q in {"fa3a1a": "ftq1", "fa4a": "ftq4", "fa5a": "ftq3"}.items(): N[k]["q"] = q
def an(k, v, vx, a, f, ch, p=None):
    N[k]["an"] = {"v": v, "vx": vx, "a": a, "f": f, "ch": ch}
    if p: N[k]["an"]["p"] = p
an("fa0", ["human dignity", "livelihood"], "Work and care are more than costs to cut.",
   [{"t": "Jobs are a main source of meaning for many people", "hit": "fa3"},
    {"t": "Freeing people from tasks won't give them better lives", "hit": "fa2"},
    {"t": "The encyclical backs this case, not only limits on AI's use", "hit": "fa1"}],
   [{"t": "Losing a job lowers life satisfaction beyond the lost income", "q": "ftq1"},
    {"t": "Pope Leo XIV's 2026 encyclical warns against cutting jobs to save money"}],
   "Evidence that people who lose work to AI keep their wellbeing and sense of purpose.",
   p=[{"t": "Using AI mainly to cut costs will make life less human"}])
an("fa3", ["autonomy"], "Let people find meaning where they actually find it.",
   [{"t": "Low engagement means a job gives little beyond pay", "hit": "fa3b"},
    {"t": "Losing a job costs people mainly their income", "hit": "fa3a"}],
   [{"t": "Gallup: about one in five employees worldwide is engaged at work", "q": "ftq2"}],
   "Evidence that disengaged workers still lose much more than pay when jobs go.")
an("fa3a", ["livelihood", "human dignity"], "Wellbeing, not just income, is at stake.",
   [{"t": "What work provides can't easily be rebuilt elsewhere", "hit": "fa3a1"}],
   [{"t": "Unemployment lowers life satisfaction several times more than lost income explains", "q": "ftq1"},
    {"t": "A study of 3.3 million Americans measured the gap", "q": "ftq1"}],
   "Studies finding that job loss costs wellbeing mainly through lost income.")
an("fa3a1", ["livelihood", "progress"], "Protect people, not particular jobs.",
   [{"t": "Cash support keeps wellbeing up over time", "hit": "fa3a1a"},
    {"t": "Structure and status can be rebuilt outside paid work"}],
   [{"t": "In Finland's trial, basic-income recipients were more satisfied with life", "q": "ftq1"}],
   "Evidence that programs giving structure and status outside paid work fail to restore wellbeing.",
   p=[{"t": "Income support plus new sources of structure can cover the loss"}])
an("fa3a1a", ["livelihood", "truth"], "Test remedies against what people actually report.",
   [{"t": "One US study's fade-out holds for other cash programs"}],
   [{"t": "$1,000 a month raised wellbeing only in the first year", "q": "ftq1"}],
   "Cash programs showing wellbeing gains that last for several years.")
an("fa3b", ["human dignity", "truth"], "Count the social goods jobs give, not just enthusiasm.",
   [{"t": "Workplace friendships and respect would be hard to find elsewhere"}],
   [{"t": "Pew 2023: 65% of US workers had a close friend at work", "q": "ftq2"},
    {"t": "39% called their job extremely or very important to who they are", "q": "ftq2"}],
   "Evidence that people find those goods as easily outside paid work.")
an("fa2", ["progress", "human dignity"], "Ending drudgery is a gain for people.",
   [{"t": "The gains from automation reach the people it frees", "hit": "fa2a"},
    {"t": "Automating tasks frees time for people", "hit": "fa4"},
    {"t": "Tedious tasks don't hold skills worth keeping", "hit": "fa5"}],
   [{"t": "Machines took over backbreaking and repetitive labor before"}],
   "Evidence that freed time mostly comes as lost income rather than better lives.",
   p=[{"t": "AI will free time for relationships and meaningful work"}])
an("fa2a", ["fairness", "livelihood"], "Who gets the gains decides whether freedom is real.",
   [{"t": "Without deliberate choices, the gains won't be widely shared"}],
   [{"t": "The encyclical says technology mustn't cost jobs just to raise profits"}],
   "Automation's gains reaching displaced workers without any change in policy.")
an("fa4", ["care for the vulnerable", "human dignity"], "Care is hands-on contact, not tasks done.",
   [{"t": "One care home's experience reflects how robots are used widely", "hit": "fa4a"}],
   [{"t": "In one Japanese care home, robots added work for staff", "q": "ftq4"}],
   "Wide studies showing that robots free carers' time for residents.")
an("fa4a", ["care for the vulnerable", "progress"], "Judge tools by what they do across many settings.",
   [{"t": "More staff and less burnout mean more time with people"}],
   [{"t": "Robots in about 860 Japanese homes came with more care staff", "q": "ftq4"},
    {"t": "AI note-taking cut clinician burnout from about 52% to 39%", "q": "ftq4"}],
   "Studies finding that robots or AI tools cut staffing or time with residents.")
an("fa5", ["safety"], "Skills kept through practice protect people when tools fall short.",
   [{"t": "AI use caused the drop in detection", "hit": "fa5a"}],
   [{"t": "Detection without AI fell from about 28% to 22%", "q": "ftq3"}],
   "Controlled studies finding no skill loss after regular AI use.",
   p=[{"t": "Skills that aren't practiced will be lost"}])
an("fa5a", ["truth", "safety"], "Weigh evidence by how the study was designed.",
   [{"t": "Institutions will require practice without AI"}],
   [{"t": "The study looked back at records from four clinics", "q": "ftq3"}],
   "A controlled trial confirming skill loss after AI use.")
an("fa1", ["progress", "truth"], "Represent the encyclical's ask accurately.",
   [{"t": "Guardrails, not rejection, leave room for most uses", "hit": "fa1a"}],
   [{"t": "The encyclical calls for regulation and the common good, not a ban"},
    {"t": "The Vatican hosted an Anthropic co-founder at its launch"}],
   "Church teaching that rules out the uses at issue.")
an("fa1a", ["human dignity"], "Some things matter beyond efficiency.",
   [{"t": "A legal tool can still cross a moral line"}],
   [{"t": "The encyclical says dignity does not have to be earned"}],
   "A clear case where replacing human work for profit serves the people affected.")
for k in N:
    for part in ("a", "p", "f"):
        for x in N[k].get("an", {}).get(part, []): assert len(x["t"].split()) <= 15, (k, x["t"])
json.dump(d, open(P, "w"), indent=1, ensure_ascii=False); open(P, "a").write("\n"); print("ok")
