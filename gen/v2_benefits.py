# Approach v2: verdicts and anatomies for benefits. Figures from the existing reviewed bodies.
# Review (Dec 14, 2026): one content reviewer and one blind-verdict reviewer (Opus; Haiku isn't offered in this environment).
# Applied 10 content fixes: bnq3: 'a few dozen molecules' isn't in the body and understates how thin the mid-stage sample is (about 10 in the BCG analysis); now 'the samples are small, especially for mid-stage trials', matching bn2a.; bnq5: the question asked about driverless cars in general but the evidence is Waymo only; question now names Waymo, says adjusted to avoid repeating it.; bnq7: the Fed staff found the effect 'small', not absent; question now asks whether AI 'noticeably' raised productivity so 'Leans no' doesn't overstate.; bn0 anatomy: the assumption bn6 hits was inverted (bn6 argues benefits and harms CAN be separated); now 'Saying no to AI's harms means giving up its benefits'.; bn1 anatomy: bn1a doesn't challenge 'outside checks catch overstated results' (it confirms it); the assumption bn1a really hits is that lab-announced results count as benefits.; bn1a anatomy: 'common enough to discount new a
# Declined: bnq1 'settled' kept: AlphaFold's Nobel alone settles 'some tools'; the 2026 math results are recent but labelled with their checkers, and the self-reported weather result is flagged in quality.; bnq4 marks bn3a 'fits' and bn3 'partly' on an 'unknown' verdict; slightly favors bn3a but the says line ('strong result came with supervision') is bn3a's accurate point. Left.; bnq6 basis wording 'they traced to an attacker and judge was built with AI' is clumsy but accurate.; bn2 'ch' covers only drugs,
import json
P = "data/threads/benefits.json"; d = json.load(open(P)); N = {n["id"]: n for n in d["nodes"]}
Q = lambda **k: dict(checked="2026-12", **k)
d["qs"] = [
 Q(id="bnq1", kind="facts", q="Have some AI science tools produced results that hold up under outside checks?", level="settled", says="Strong consensus: yes, for some tools; some headline claims didn't hold up",
   basis="The work behind AlphaFold's protein structure predictions won a share of the 2024 Chemistry Nobel, and researchers worldwide use them. Mathematicians and proof checkers reviewed 2026 AI results on open math problems: Tim Gowers said he would have backed an OpenAI model's Erdős paper had a person submitted it, and the Lean FRO and Mathlib Initiative certified a computer-checked Riemann hypothesis proof written with Claude. Europe's main weather center reports that its AI forecast model, in daily use since February 2025, beats its physics-based model on most measures. Other claims fared worse: two chemists who sampled Google DeepMind's 2.2 million GNoME crystals found no strikingly novel compounds, and a robot lab's 'novel materials' claim was corrected in January 2026.",
   quality="a Nobel award, independent reporting and proof checking, and peer-reviewed critiques; the weather results come from the forecaster that built the model",
   change="Major errors found in the accepted results, or the outside critiques of overclaims being overturned.",
   src=["nobel", "uu", "quanta_erdos", "lean_rh", "nature_rh", "ecmwf_aifs", "aifs_update", "gnome_critique", "gnome_404", "alab_dispute", "alab_correction"],
   indep=["nobel", "uu", "quanta_erdos", "lean_rh", "nature_rh", "gnome_critique", "alab_correction"],
   moves={"bn1": "fits", "bn1a": "fits", "bn1a1": "fits", "bn0": "partly"}),
 Q(id="bnq2", kind="facts", q="Does AI-supported mammogram reading find more cancers without more false alarms?", level="leans", says="Leans yes",
   basis="In Sweden's MASAI trial, mammograms for more than 100,000 women were read either the usual way or with AI support. The AI-supported group found more cancers without more false alarms, had fewer cancers turn up between screenings, and needed less radiologist time. Radiologists still made the calls.",
   quality="one large randomized trial",
   change="Further trials finding no gain, or more false alarms, from AI-supported screening.",
   src=["masai"], indep=["masai"], moves={"bn2": "fits", "bn0": "partly"}),
 Q(id="bnq3", kind="prediction", q="Will AI-discovered drugs work better in patients, not just pass early safety tests?", level="unknown", says="Unknown; no approvals yet",
   basis="A peer-reviewed analysis found AI-discovered candidates passed early safety trials 80% to 90% of the time, against a historical 40% to 65%, but succeeded about 40% of the time in mid-stage trials, roughly the industry's rate; the samples are small, especially for mid-stage trials. As of October 2026 no AI-discovered drug had full FDA approval. Insilico's rentosertib began its final-stage trial in July 2026, and Takeda's zasocitinib, designed mostly with physics-based modeling, is under priority FDA review. Drug development normally takes 10 to 15 years.",
   quality="one pipeline analysis on a small sample, plus company trial announcements",
   change="Final-stage trial results and approvals for AI-discovered drugs, compared with the industry's success rates.",
   src=["bcg_drugs", "intuition_fda", "insilico", "drug_timeline", "biospace"],
   moves={"bn2": "partly", "bn2a": "fits", "bn2a1": "fits"}),
 Q(id="bnq4", kind="facts", q="Do AI tutoring gains hold up without teachers and careful design?", level="unknown", says="Unknown; the strong result came with supervision",
   basis="In a World Bank randomized trial in Nigeria, six weeks of AI-assisted tutoring raised scores by about 0.3 standard deviations, which the researchers put at 1.5 to 2 years of normal schooling; students worked in pairs with teachers guiding them, and the authors credit the whole package. An October 2026 IZA paper cites gains from trials in Ghana, Nigeria and Sierra Leone, then qualifies them. No study on the map compares the same tool with and without supervision. In a 2026 Pew survey, 59% of US teens said classmates use chatbots to cheat at least somewhat often, a measure of belief, not behavior.",
   quality="one randomized trial of a supervised program, a discussion paper and a survey of perceptions",
   change="Trials comparing supervised and unsupervised use of the same AI tutor.",
   src=["nigeria_tutor", "voxdev_nigeria", "iza_poorschools26", "pew_teens", "chatbot_trust"],
   moves={"bn3": "partly", "bn3a": "fits"}),
 Q(id="bnq5", kind="facts", q="Do Waymo's driverless cars crash less often than human drivers?", level="leans", says="Leans yes, in the cities it serves",
   basis="Waymo reports 82% fewer injury crashes than human drivers in the same cities, across hundreds of millions of driverless miles. Waymo grades its own data, but the insurer-funded IIHS also found its cars crash less often.",
   quality="a company's own data, backed by one independent study",
   change="Independent studies finding crash rates equal to or above human drivers in comparable conditions.",
   src=["waymo", "waymo_iihs"], indep=["waymo_iihs"], moves={"bn4": "fits"}),
 Q(id="bnq6", kind="prediction", q="Will defenders gain more than attackers from AI security tools?", level="unknown", says="Unknown",
   basis="Anthropic says its Project Glasswing reported more than 10,000 high- or critical-severity flaws in about a month; the figures are its own and unaudited. Google's threat researchers described in May 2026 the first zero-day exploit they traced to an attacker and judge was built with AI, and in November attackers using AI agents to automate parts of attacks. A 2022 paper warned that models that help design drugs could help design toxins.",
   quality="company reports on both sides, partly covered by security press",
   change="Independent counts of AI-found flaws fixed against flaws exploited over several years.",
   src=["glasswing", "gtig_may26", "gtig_nov26", "bleeping_gtig26", "urbina"],
   moves={"bn4a": "fits", "bn4": "partly"}),
 Q(id="bnq7", kind="facts", q="Has AI noticeably raised productivity across the whole economy so far?", level="leans", says="Leans no, not much yet",
   basis="Federal Reserve Board staff, writing in their own names in 2026, found AI's effect on overall productivity growth so far appears small, and think recent faster growth has earlier roots. A February 2026 Kansas City Fed bulletin found industries using AI more heavily grew productivity faster, though AI explained little of the economy-wide shift. Daron Acemoglu's estimate of about 0.7% over ten years is a forecast.",
   quality="central-bank staff reviews of early data; long-run figures are forecasts",
   change="Economy-wide productivity data showing a clear rise linked to AI use.",
   src=["fed_ai_econ26", "kcfed_prod26", "acemoglu"], indep=["fed_ai_econ26", "kcfed_prod26"],
   moves={"bn5": "fits", "bn5a": "partly", "bn0": "partly"}),
 Q(id="bnq8", kind="prediction", q="Will AI's economy-wide gains arrive later, as electricity's did?", level="unknown", says="Unknown",
   basis="Electric power was commercially available by the early 1880s, but US productivity didn't leap until the 1920s, after factories were redesigned. Computers' gains showed up in the late 1990s, with the cause disputed. Forecasts that nuclear power would make electricity too cheap to meter, or nearly all of it by 2000, fell short; its share peaked near 18% in 1996. The Fed staff review notes broad technologies can take years to show up in growth figures.",
   quality="historical cases pointing both ways; the outcome is a forecast",
   change="Productivity data over the next decade, as businesses reorganize around AI or fail to.",
   src=["david_dynamo", "solow_brookings", "nyfed_2001", "nrc_meter", "ieee_meter", "fed_ai_econ26"],
   moves={"bn5a": "fits", "bn5a1": "fits", "bn5": "partly"}),
 Q(id="bnq9", kind="values", q="How should AI's possible benefits be weighed against its present harms?", level="values", says="A values question",
   basis="One side holds that the upside is large enough that saying no carries costs too; the other that promised benefits are used to wave away present costs, and that science tools and consumer products can be judged separately.",
   moves={"bn0": "fits", "bn6": "fits", "bn6a": "fits", "bn5": "partly"}),
]
for k, q in {"bn1a1": "bnq1", "bn2a1": "bnq3", "bn3a": "bnq4", "bn4a": "bnq6", "bn5a1": "bnq8"}.items(): N[k]["q"] = q
def an(k, v, vx, a, f, ch, p=None):
    N[k]["an"] = {"v": v, "vx": vx, "a": a, "f": f, "ch": ch}
    if p: N[k]["an"]["p"] = p
an("bn0", ["progress", "access"], "Forgone benefits are a real cost, even if harder to see.",
   [{"t": "Today's wins will continue and spread", "hit": "bn5"},
    {"t": "Saying no to AI's harms means giving up its benefits", "hit": "bn6"}],
   [{"t": "AlphaFold's creators shared the 2024 Chemistry Nobel", "q": "bnq1"},
    {"t": "Radiologists using AI support find more breast cancers", "q": "bnq2"}],
   "Today's measured wins stalling, or proving narrower than claimed.",
   p=[{"t": "The upside could rival electricity or antibiotics"}])
an("bn1", ["progress", "truth"], "Count results already checked by outsiders.",
   [{"t": "Lab-announced results are reliable enough to count as benefits", "hit": "bn1a"}],
   [{"t": "AlphaFold's work won a share of the 2024 Chemistry Nobel", "q": "bnq1"},
    {"t": "Europe's weather center says its AI model beats the physics model", "q": "bnq1"},
    {"t": "Proof checkers certified a computer-checked Riemann hypothesis proof", "q": "bnq1"}],
   "The accepted results failing later checks.")
an("bn1a", ["truth", "accountability"], "Company headlines need the same scrutiny as any result.",
   [{"t": "Disputed cases like GNoME reflect a wider pattern in AI science claims", "hit": "bn1a1"}],
   [{"t": "Chemists found no strikingly novel compounds in a GNoME sample", "q": "bnq1"},
    {"t": "A robot lab's 'novel materials' paper was corrected in 2026", "q": "bnq1"}],
   "Most announced AI discoveries holding up when sampled.")
an("bn1a1", ["truth", "progress"], "Judge a field by results that passed tough tests.",
   [{"t": "Science reliably sorts real results from hype"}],
   [{"t": "AI weather models are scored against real weather daily", "q": "bnq1"}],
   "The tested tools failing later checks, or overclaims going uncorrected.")
an("bn2", ["care for the vulnerable", "progress"], "Earlier diagnosis and faster drugs save lives.",
   [{"t": "Passing early safety trials signals drugs that work", "hit": "bn2a"}],
   [{"t": "AI-supported screening found more cancers without more false alarms", "q": "bnq2"},
    {"t": "AI-found candidates passed early safety trials 80% to 90% of the time", "q": "bnq3"}],
   "Later trials showing AI-found drugs fail as often as others.",
   p=[{"t": "AI could bring treatments to patients years sooner"}])
an("bn2a", ["truth", "care for the vulnerable"], "A drug counts when it works, not when it's safe.",
   [{"t": "Mid-stage success rates show AI adds little where it matters", "hit": "bn2a1"}],
   [{"t": "No AI-discovered drug had full FDA approval by October 2026", "q": "bnq3"},
    {"t": "Mid-stage success was about 40%, roughly the industry rate", "q": "bnq3"}],
   "AI-discovered drugs winning approvals at higher rates than others.")
an("bn2a1", ["progress"], "Judge a slow pipeline only once it has had time.",
   [{"t": "Missing approvals reflect the short time elapsed, not weaker drugs"}],
   [{"t": "Rentosertib began its final-stage trial in July 2026", "q": "bnq3"},
    {"t": "Drug development normally takes 10 to 15 years", "q": "bnq3"}],
   "Final-stage trials of AI-found drugs failing at ordinary rates.",
   p=[{"t": "Trial results will show whether early signals hold", "by": "2030"}])
an("bn3", ["access", "fairness"], "Expertise shouldn't be rationed by money and geography.",
   [{"t": "Results from guided programs carry over to everyday use", "hit": "bn3a"}],
   [{"t": "Nigeria trial gains equaled 1.5 to 2 years of schooling", "q": "bnq4"},
    {"t": "Blind users read mail and labels with Be My AI"}],
   "Unsupervised use showing little or no learning gain.")
an("bn3a", ["care for the vulnerable", "truth"], "Help that can't be checked can hurt the least equipped.",
   [{"t": "Most people will get AI help without supervision"}],
   [{"t": "The Nigeria authors credit teacher support and prompt design", "q": "bnq4"},
    {"t": "59% of US teens said classmates cheat with chatbots", "q": "bnq4"}],
   "Unsupervised AI tutoring matching supervised gains in trials.")
an("bn4", ["safety"], "Harms prevented count as benefits.",
   [{"t": "Defensive gains aren't matched by attackers' gains", "hit": "bn4a"}],
   [{"t": "Waymo reports 82% fewer injury crashes; IIHS found fewer crashes too", "q": "bnq5"},
    {"t": "Anthropic says Glasswing reported over 10,000 serious flaws", "q": "bnq6"}],
   "Independent data showing no safety gain from driverless cars.",
   p=[{"t": "Gains hold up at larger scale"}])
an("bn4a", ["safety", "accountability"], "Count what the same tool makes easier for harm.",
   [{"t": "Attackers get capabilities as fast as defenders"}],
   [{"t": "Google traced a zero-day exploit to attackers using AI", "q": "bnq6"},
    {"t": "A 2022 paper warned drug-design models could help design toxins", "q": "bnq6"}],
   "Evidence that defenders consistently fix AI-found flaws before attackers exploit them.")
an("bn5", ["truth"], "Claims of world-changing benefit need measured results.",
   [{"t": "Measured wins so far are limited to a few specialized projects", "hit": "bn3"},
    {"t": "Early economy-wide numbers say much about the long run", "hit": "bn5a"}],
   [{"t": "Fed Board staff found AI's productivity effect so far small", "q": "bnq7"},
    {"t": "Acemoglu estimated about 0.7% over ten years", "q": "bnq7"}],
   "Economy-wide productivity rising clearly with AI use.")
an("bn5a", ["progress"], "Judge a general-purpose technology over decades.",
   [{"t": "AI is a general-purpose technology like electricity", "hit": "bn5a1"}],
   [{"t": "Electricity's productivity leap came about four decades after it arrived", "q": "bnq8"}],
   "Businesses reorganizing around AI with no productivity gain.",
   p=[{"t": "Gains come once work is reorganized around AI"}])
an("bn5a1", ["truth"], "A slow start doesn't promise a big finish.",
   [{"t": "Failed forecasts for nuclear power say something about AI"}],
   [{"t": "Nuclear's share peaked near 18% in 1996", "q": "bnq8"}],
   "AI's economy-wide gains arriving on the optimists' schedule.")
an("bn6", ["accountability", "fairness"], "Costs shouldn't land on people who never see benefits.",
   [{"t": "Science tools and consumer products can be separated", "hit": "bn6a"}],
   [{"t": "Many of the biggest gains come from specialized tools used by experts"}],
   "Evidence that the harmful products drive the beneficial science.")
an("bn6a", ["progress"], "Govern the general models rather than pick between uses.",
   [{"t": "General models will drive more of the science each year"}],
   [{"t": "Anthropic says an unreleased model scans code with about 50 partners"}],
   "Major science gains continuing to come from separate specialized tools.")
for k in N:
    for part in ("a", "p", "f"):
        for x in N[k].get("an", {}).get(part, []): assert len(x["t"].split()) <= 15, (k, x["t"])
json.dump(d, open(P, "w"), indent=1, ensure_ascii=False); open(P, "a").write("\n"); print("ok")
