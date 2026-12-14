# Approach v2: verdicts and anatomies for inevit. Figures from the existing reviewed bodies.
# Review (Dec 14, 2026): one content reviewer and one blind-verdict reviewer (Opus; Haiku isn't offered in this environment).
# Applied 12 content fixes: inq1: the 'leans yes' rested on Microsoft's own usage figure for the 'use is spreading' half (only Epoch, on cost and the open-model gap, was independent). Narrowed the question to cost and access, kept Microsoft's figure attributed as context, dropped in3a1 (it makes no claim about cost), and relinked in0's Microsoft fact to inq2.; inq4: the body says Nvidia has over 60% 'among chip designers'; the basis dropped that and read as if Nvidia owns the capacity. Restored the qualifier.; inq5: 'no sign of talks so far' is unsupported (the CFR source is framed around a Trump-Xi summit); changed to 'no agreement so far'.; inq6: the Hollywood writers example is a union route, listed under a question about people without a union; now says so.; in0 anatomy: the first assumption restated what in0 argues for; replaced with the unargued one that in2 actually challenges (that coordinated restraint isn
# Declined: inq6 contested vs unknown: evidence is anecdotal both ways (the quality line says no study exists), which arguably fits 'unknown', but the in1a2a end point's take calls it contested and contested is defensible; left it.; inq3 'settled' on the Montreal Protocol: broad independent consensus; fine. Excluding unep_montreal from indep is reasonable.; in0 values 'fairness' is a loose fit (the move is about where effort pays off); minor, left.; in2a 'what would change it' is partly met already by in2a1
# Microsoft (usage, data-center capacity) is a party to claims about AI's spread; its figures stay attributed and out of indep.
import json
P = "data/threads/inevit.json"; d = json.load(open(P)); N = {n["id"]: n for n in d["nodes"]}
Q = lambda **k: dict(checked="2026-12", **k)
d["qs"] = [
 Q(id="inq1", kind="facts", q="Is capable AI getting cheaper and easier to reach?", level="leans", says="Leans yes",
   basis="Epoch AI finds the cost of reaching a given level of capability keeps falling, and that models anyone can download trail the best closed ones by about four months. How many people use AI is a separate matter: the map's only figure, about one in six people in the second half of 2025, is an estimate by Microsoft, which sells AI products.",
   quality="independent trend analysis of prices and of the gap between downloadable and closed models, from one research group",
   change="Independent analysis showing costs no longer falling, or downloadable models falling further behind closed ones.",
   src=["epoch_price", "epoch_open", "ms_h2_2025"], indep=["epoch_price", "epoch_open"],
   moves={"in0": "fits", "in2a": "fits"}),
 Q(id="inq2", kind="prediction", q="Will AI use keep spreading beyond the places it started?", level="unknown", says="Unknown; it's early",
   basis="Microsoft estimates about one in six people used generative AI in the second half of 2025, up 1.2 percentage points on the first half, and calls that continued growth. Fisher and Severini argue that long-run forecasts about technology have a poor record. The internet spread unevenly and still reached about three-quarters of the world by 2025, according to the ITU, with 94% use in high-income countries against 23% in low-income ones.",
   quality="one company's usage estimates, a historical argument and an analogy with the internet",
   change="Several years of independent usage data showing use climbing, or stalling, outside the places it started.",
   src=["ms_h2_2025", "fisher_arxiv", "itu_2025"],
   moves={"in0": "partly", "in1": "partly", "in3a1": "partly", "in3a1a": "partly"}),
 Q(id="inq3", kind="facts", q="Has a widely used technology been phased out by global agreement before?", level="settled", says="Strong consensus: yes, ozone-depleting chemicals",
   basis="The Montreal Protocol, signed in 1987, regulates nearly 100 man-made chemicals. A UN-backed scientific panel reported in 2023 that nearly 99% of the banned ozone-depleting substances had been phased out, and that the ozone layer is on track to recover to 1980 levels by about 2040 over most of the world if current policies hold. Whether that case transfers to AI is a separate question the debate takes up.",
   quality="a UN-backed scientific assessment and the UN environment agency's account of the treaty",
   change="Evidence that the phase-out figures are wrong or that the banned chemicals are back in wide use.",
   src=["wmo_ozone", "unep_montreal"], indep=["wmo_ozone"],
   moves={"in2": "fits", "in2a": "partly"}),
 Q(id="inq4", kind="facts", q="Is the computing behind the most capable AI concentrated in a few places?", level="leans", says="Leans yes",
   basis="Epoch AI, working from customs and production data, estimates the US accounted for 72% of the AI computing power added worldwide since 2022 and 78% in the first half of 2026, against about 10% for China since 2022, as reported by OfficeChai. Stanford's 2026 AI Index, as cited by Al Jazeera, says that among chip designers, Nvidia accounts for over 60% of global AI computing capacity. Microsoft reported that the US and China host 86% of the world's data-center capacity, without saying how it measured that. Epoch notes its China figures leave out smuggled chips, and data centers in general aren't the same as frontier AI.",
   quality="estimates from independent trackers, reported second-hand, plus one company's unexplained figure",
   change="Data showing frontier training spread across many countries, or large hidden stocks of chips.",
   src=["epoch_us_share_oc", "aj_ai_race_charts", "epoch_chip_owners", "ms_diffusion_nov2025"], indep=["epoch_us_share_oc", "aj_ai_race_charts", "epoch_chip_owners"],
   moves={"in2a1": "fits", "in2a1a": "fits"}),
 Q(id="inq5", kind="prediction", q="Will the US and China agree to limit frontier AI?", level="unknown", says="Unknown; no agreement so far",
   basis="In September 2026, 22 leaders from 20 countries and the EU signed a call for control of the most advanced AI; neither the US nor China signed, and Al Jazeera reported both had rejected calls to slow AI development. President Trump told reporters that whoever wins AI wins. A CNAS analysis says limits on AI computing could be checked with satellite images of data centers, records of chip purchases, sensors on power use and operator reports, though checks can't rule out cheating. A former US official writing for CFR called a deal exceedingly unlikely under current conditions.",
   quality="official statements, expert analysis and one former official's forecast",
   change="Formal US-China talks on frontier limits, or a signed agreement with checks.",
   src=["control_call_aj", "control_call_2026", "pace_frontier_rits", "cnas_verify26", "cfr_aideal26"],
   moves={"in2a1a": "partly", "in2a1a1": "partly"}),
 Q(id="inq6", kind="facts", q="Can people without a union or big money still shape AI rules?", level="contested", says="Contested",
   basis="Rules have come through several routes: Hollywood writers, through their union, won AI terms in the contract that ended a 148-day strike in 2023; a judge approved a $1.5 billion settlement over pirated books in Anthropic's training data in July 2026; the EU has banned a defined list of AI uses since February 2025; and California's SB 53 and New York's RAISE Act became law in 2025. Against that, 10.0% of US wage and salary workers were union members in 2025 (5.9% in the private sector); AI super PACs spent about $79 million on 68 congressional races in 2026; more than $8 million was spent against a RAISE Act co-author, who lost his primary; and Route Fifty called the signed RAISE Act watered down. TechCrunch called the super PACs' results mixed.",
   quality="official statistics, legal records and news reports; no study of who can use which route",
   change="Studies of who brings and wins AI lawsuits and policy fights, and whether groups without money or unions succeed.",
   src=["wga_harvard", "wga_authors", "bartz", "eu_ai_first_rules", "ca_sb53", "tc_raise_signed", "rf_raise_watered", "bls_union", "tc_aipacs26", "tnw_aipacs26"],
   moves={"in1a": "partly", "in1a1": "partly", "in1a1a": "partly", "in1a1a1": "partly", "in1a2": "partly", "in1a2a": "partly"}),
 Q(id="inq7", kind="prediction", q="Can rules that adapt as evidence arrives work for AI?", level="unknown", says="Unknown; untested in practice",
   basis="David Collingridge described a double bind in 1980: early on, a technology's harms aren't known well enough to control it; once they are, it is entrenched and change is costly. A 2025 position paper notes he did not call the dilemma insurmountable and advocated governance that adapts as evidence arrives. No source on the map tests whether such rules have worked for AI.",
   quality="a classic argument and one position paper; no test in practice",
   change="Cases where AI rules were revised as evidence came in and held up, or where they failed or locked in early mistakes.",
   src=["ucla_collingridge", "collingridge_wiki", "arxiv_innov_rights"],
   moves={"in1b": "partly", "in1b1": "partly"}),
 Q(id="inq8", kind="values", q="Is effort better spent shaping AI's rules than refusing AI?", level="values", says="A values question",
   basis="One side says refusal rarely stops anything and costs influence over how AI is used; the other says refusal is a legitimate choice and that calling AI inevitable shuts out the question of whether to use it at all.",
   moves={"in0": "fits", "in1a": "fits", "in1": "partly", "in3": "partly"}),
 Q(id="inq9", kind="values", q="How much should a claim's usefulness to its makers count against it?", level="values", says="A values question",
   basis="One side says a claim that serves the people making it deserves closer scrutiny; the other says it still has to be judged on the evidence, whoever makes it.",
   moves={"in3": "fits", "in3a": "fits", "in3a1": "partly"}),
]
for k, q in {"in3a1a": "inq2", "in2a1a1": "inq5", "in1a1a1": "inq6", "in1a2a": "inq6", "in1b1": "inq7"}.items(): N[k]["q"] = q
def an(k, v, vx, a, f, ch, p=None):
    N[k]["an"] = {"v": v, "vx": vx, "a": a, "f": f, "ch": ch}
    if p: N[k]["an"]["p"] = p
an("in0", ["progress", "fairness"], "Spend effort where it can change outcomes.",
   [{"t": "Coordinated restraint by many countries isn't a realistic option", "hit": "in2"},
    {"t": "Spreading is all that 'inevitable' needs to mean", "hit": "in1"},
    {"t": "The spread forecast is neutral, not a sales message", "hit": "in3"}],
   [{"t": "About one in six people used generative AI in late 2025, per Microsoft", "q": "inq2"},
    {"t": "Downloadable models trail the best closed ones by about four months", "q": "inq1"}],
   "Evidence that a group of countries or firms halted AI's spread.",
   p=[{"t": "AI keeps spreading whatever any one party does"}])
an("in1", ["accountability", "autonomy"], "People should own decisions about how technology is used.",
   [{"t": "Laws, contracts and purchases can still steer a spreading technology", "hit": "in1b"}],
   [{"t": "Cars, drugs and chemicals spread widely yet were shaped by rules"}],
   "Evidence that liability, bans and contracts leave AI's uses unchanged.")
an("in1a", ["progress", "autonomy"], "Influence goes to those who take part.",
   [{"t": "Individual know-how, more than organized pressure, wins influence over rules", "hit": "in1a1"},
    {"t": "The rules route is open on fair terms", "hit": "in1a2"}],
   [],
   "Evidence that people who opt out have as much say over AI rules.")
an("in1a1", ["livelihood", "fairness"], "Workers should have a say in tools that affect them.",
   [{"t": "Other groups can take the writers' route", "hit": "in1a1a"}],
   [{"t": "The writers' 2023 contract bars studios from requiring AI use", "q": "inq6"},
    {"t": "The strike lasted 148 days, with AI one of the issues"}],
   "Evidence that the AI terms came without the strike's bargaining power.")
an("in1a1a", ["fairness"], "Judge a route by who can actually use it.",
   [{"t": "Unions are the main route to collective leverage", "hit": "in1a1a1"}],
   [{"t": "10.0% of US wage and salary workers were union members in 2025", "q": "inq6"},
    {"t": "5.9% of private-sector workers belonged to a union"}],
   "Union membership rising, or groups without unions winning AI terms.")
an("in1a1a1", ["accountability", "fairness"], "Courts and votes are open to everyone.",
   [{"t": "Lawsuits and elections are within reach of ordinary people"}],
   [{"t": "A judge approved a $1.5 billion settlement over pirated training books", "q": "inq6"},
    {"t": "The EU has banned a defined list of AI uses since February 2025", "q": "inq6"}],
   "Evidence that AI lawsuits and laws come only from the well-funded.")
an("in1a2", ["fairness", "accountability"], "Rules shouldn't go to the highest spender.",
   [{"t": "Industry spending strongly shapes how AI rules turn out", "hit": "in1a2a"}],
   [{"t": "AI super PACs spent about $79 million on 68 races in 2026", "q": "inq6"},
    {"t": "More than $8 million was spent against a RAISE Act co-author, who lost", "q": "inq6"}],
   "AI rules passing regularly against heavy industry spending.")
an("in1a2a", ["safety", "accountability"], "Laws that pass count more than money spent.",
   [{"t": "A narrowed law still counts as a win for the rules route"}],
   [{"t": "California's SB 53 became law in September 2025", "q": "inq6"},
    {"t": "New York's law requires safety-incident reports within 72 hours", "q": "inq6"}],
   "Evidence that the laws were narrowed until they changed nothing.")
an("in1b", ["truth"], "Admit how little is known early on.",
   [{"t": "The dilemma makes early control hard enough to feel inevitable", "hit": "in1b1"}],
   [{"t": "Collingridge described the double bind in his 1980 book", "q": "inq7"}],
   "Cases where AI's harms were understood and controlled early.")
an("in1b1", ["safety", "accountability"], "Act early, and keep rules open to change.",
   [{"t": "Rules can be revised fast enough as evidence arrives"}],
   [{"t": "A 2025 paper notes Collingridge called for governance that adapts", "q": "inq7"}],
   "Adaptive AI rules failing in practice, or locking in early mistakes.")
an("in2", ["safety", "accountability"], "Shared harms can justify shared limits.",
   [{"t": "Nothing about AI itself blocks the kind of control used for ozone", "hit": "in2a"}],
   [{"t": "Nearly 99% of banned ozone-depleting substances were phased out by 2023", "q": "inq3"},
    {"t": "The Montreal Protocol regulates nearly 100 man-made chemicals", "q": "inq3"}],
   "Evidence that AI differs from those chemicals in ways that block control.")
an("in2a", ["truth"], "How to enforce depends on what is controlled.",
   [{"t": "Controlling AI means controlling every copy of a model", "hit": "in2a1"}],
   [{"t": "Downloadable models trail the best closed ones by about four months", "q": "inq1"}],
   "A way to restrict AI that doesn't depend on recalling files.")
an("in2a1", ["safety"], "Aim rules where they can bite.",
   [{"t": "Control by a few governments is enough to make frontier rules work", "hit": "in2a1a"}],
   [{"t": "Epoch estimates the US added 72% of new AI computing since 2022", "q": "inq4"},
    {"t": "Microsoft says the US and China host 86% of data-center capacity", "q": "inq4"}],
   "Frontier training spreading widely, or hidden chip stocks large enough to evade rules.")
an("in2a1a", ["safety"], "A limit only one rival keeps is a loss.",
   [{"t": "Racing rivals can't trust each other to keep a shared limit", "hit": "in2a1a1"}],
   [{"t": "Neither the US nor China signed the September 2026 call for control", "q": "inq5"}],
   "The US and China opening talks on frontier limits.")
an("in2a1a1", ["safety"], "Checks can stand in for trust between rivals.",
   [{"t": "Cold War arms control is a fair model for AI limits"}],
   [{"t": "In 1972 the US and Soviet Union capped missiles while still competing"},
    {"t": "CNAS says satellites, purchase records and power sensors could check compute limits", "q": "inq5"}],
   "Verification failing in practice, or hidden computing too large to check.")
an("in3", ["accountability", "fairness"], "The public should decide what AI it wants.",
   [{"t": "Who benefits from a claim matters when judging it", "hit": "in3a"}],
   [{"t": "An IE Insights opinion piece says the framing shuts the public out"}],
   "Evidence that the framing hasn't shaped AI policy or public debate.")
an("in3a", ["truth"], "Judge claims on evidence, not motives.",
   [{"t": "There is evidence that can check the spread forecast", "hit": "in3a1"}],
   [],
   "Evidence that self-serving forecasts about technology are usually wrong.")
an("in3a1", ["truth"], "Big forecasts need strong evidence.",
   [{"t": "Today's usage says little about long-run spread", "hit": "in3a1a"}],
   [{"t": "Fisher and Severini say long-run technology forecasts have a poor record", "q": "inq2"},
    {"t": "Microsoft estimates use rose 1.2 points from the first half of 2025", "q": "inq2"}],
   "Several years of steady growth in AI use across regions.")
an("in3a1a", ["access", "progress"], "Uneven spread is still spread.",
   [{"t": "The internet is a fair comparison for how AI will spread"}],
   [{"t": "About three-quarters of the world was online in 2025, per the ITU", "q": "inq2"},
    {"t": "Internet use was 94% in high-income and 23% in low-income countries", "q": "inq2"}],
   "AI use stalling outside the places it started.")
for k in N:
    for part in ("a", "p", "f"):
        for x in N[k].get("an", {}).get(part, []): assert len(x["t"].split()) <= 15, (k, x["t"])
json.dump(d, open(P, "w"), indent=1, ensure_ascii=False); open(P, "a").write("\n"); print("ok")
