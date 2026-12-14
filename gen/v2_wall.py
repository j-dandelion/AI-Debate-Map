# Approach v2: verdicts and anatomies for wall. Figures from the existing reviewed bodies.
# Review (Dec 14, 2026): one content reviewer and one blind-verdict reviewer (Opus; Haiku isn't offered in this environment).
# Applied: 10 content fixes (AI Index wording, whose index, Fortune report wording, Anthropic vs OpenAI figures, Gowers's condition,
#   Epoch's framing of the money question, wl1 'could', wl1b truth value and saturation assumption, wl1b's 1.9x is Anthropic's index,
#   wl5 assumption) plus two notes (Google DeepMind funding in waq1 quality; ARC-AGI-3 dropped from waq2, it's about setup, not saturation).
# Blind verdicts followed: waq3 unknown -> leans no (METR's caveat and the Fortune-covered MIT report); waq5 leans -> settled.
# Blind kept against: waq4 stays unknown (blind: leans yes) because the cause of the speed-up rests on METR staff's guess about
#   Anthropic's redacted data, and the cross-lab check shows less; waq8 stays unknown (blind: contested), a forecast with no test either way.
import json
P = "data/threads/wall.json"; d = json.load(open(P)); N = {n["id"]: n for n in d["nodes"]}
Q = lambda **k: dict(checked="2026-12", **k)
d["qs"] = [
 Q(id="waq1", kind="facts", q="Are measured AI capabilities still rising fast in 2026?", level="leans", says="Leans yes, on the measures that exist",
   basis="Two nonprofit trackers report steady, fast rises: Epoch's capability index has gained about 14 points a year since reasoning models arrived, and METR's task-length measure has doubled about every 131 days since 2023, with a November 2026 report putting it at about 3.6 months. Stanford's 2026 AI Index says capability is not plateauing. A 2026 Penn preprint found a curve that levels off fits METR's earlier data about as well, and the AI Index reports a review that found invalid questions in 2% to 42% of items, depending on the test.",
   quality="independent trackers built on benchmarks, some of them flawed or near their ceiling; Google DeepMind co-authored and funded a paper behind Epoch's index",
   change="Independent trackers showing a sustained flattening across several measures.",
   src=["epoch_eci", "epoch_accel", "metr_th", "metr_q4_26", "aiindex_2026", "ge_plateau26"], indep=["epoch_eci", "metr_th", "metr_q4_26", "aiindex_2026"],
   moves={"wl0": "fits", "wl1": "partly", "wl1a": "fits", "wl1b": "fits", "wl2": "fits"}),
 Q(id="waq2", kind="facts", q="Are the main measures of progress close to maxed out?", level="leans", says="Leans yes",
   basis="METR says its public task-length suite is nearly saturated and can't reliably measure horizons above 16 hours, and that Anthropic's most capable internal model scores above 50% on all 15 benchmarks in Anthropic's version of Epoch's capability index. Its June 2026 estimate for GPT-5.6 Sol ran from 11.3 hours to beyond 270. METR's check that dropped benchmarks above 85% still found the recent speed-up.",
   quality="the evaluators' own statements about their tests",
   change="New tests with room above today's best models that track the same trend.",
   src=["metr_risk", "metr_anthropic", "metr_sol"], indep=["metr_risk", "metr_sol"],
   moves={"wl1a1": "fits", "wl1b1": "fits", "wl1b1a": "partly", "wl1a": "partly"}),
 Q(id="waq3", kind="prediction", q="Do benchmark gains turn into real-world value at the same pace?", level="leans", says="Leans no, so far",
   basis="METR found agents weaker on open-ended, judgment-heavy tasks than on tasks with a clear right answer, and says the capability index's focus on checkable tasks may overstate real-world impact. A 2025 MIT report, as Fortune covered it, found most company AI pilots had no measurable effect on profits. No study on the map links benchmark trends to real-world value directly.",
   quality="an evaluator's caveats and one report, as covered by Fortune",
   change="Studies that track the same tasks in benchmarks and in paid work over time.",
   src=["metr_risk", "metr_anthropic", "mit95"], indep=["metr_risk", "mit95"], moves={"wl1a1": "fits", "wl1a": "partly"}),
 Q(id="waq4", kind="prediction", q="Is AI help with AI research speeding up progress?", level="unknown", says="Unknown; the main evidence is a company's own data",
   basis="METR estimated in November 2026 that Anthropic's capability index has grown about 1.9 times faster since October 2025 (range 1.5 to 2.8), and its staff put about 80% of that down to AI-assisted research, with substantial uncertainty. Anthropic supplied the scores and redacted most of the evidence METR found most informative, and METR's check across all frontier models shows less acceleration. Anthropic says Claude wrote over 80% of its merged code, and OpenAI that its agents ran about 3.1 workdays per human workday; Anthropic says its agents' best research method showed no significant gain on a production-scale model.",
   quality="an outside assessment of company-supplied data, plus company reports",
   change="Independent measurement of research speed across several labs.",
   src=["metr_anthropic", "anthropic_rsi", "openai_accel", "anthropic_aar"],
   moves={"wl1b": "partly", "wl1b1a": "partly", "wl3": "partly", "wl3a": "partly", "wl3a1": "partly"}),
 Q(id="waq5", kind="facts", q="Has AI produced new math results that experts accept?", level="settled", says="Strong consensus: yes, for some problems",
   basis="OpenAI announced, and Quanta reported, that one of its models disproved Erdős's 1946 unit distance conjecture, and Tim Gowers wrote that, had a human submitted the paper to Annals of Mathematics, he would have recommended acceptance; mathematicians improved on it within weeks. The Lean FRO and Mathlib Initiative certified a computer-checked proof of the Riemann hypothesis, written by an Anthropic mathematician with Claude, on Nov 21, 2026. DeepMind reports its agent solved 9 of 353 lesser-known open Erdős problems. Anthropic, OpenAI and Google DeepMind are each parties to their own results.",
   quality="independent reporting and independent proof checking of company-announced results",
   change="Errors found in the checked proofs, or experts rejecting the results.",
   src=["quanta_erdos", "lean_rh", "nature_rh", "dm_formal"], indep=["quanta_erdos", "lean_rh", "nature_rh"],
   moves={"wl4": "fits", "wl4a": "partly"}),
 Q(id="waq6", kind="prediction", q="Will gains in checkable fields carry into fields without a clear right answer?", level="unknown", says="Unknown",
   basis="METR found agents did best on tasks that are easy to verify and worse on open-ended work. In physics, an OpenAI visiting scientist is reported to have called a November 2026 result more an answer in principle than in practice, with key steps still open.",
   quality="one evaluator's findings and early, partly self-reported results",
   change="Accepted results in fields where software can't check the answer.",
   src=["metr_risk", "vb_nov"], moves={"wl4a": "fits", "wl4": "partly"}),
 Q(id="waq7", kind="prediction", q="Will money for bigger training runs run out before the physical limits?", level="unknown", says="Unknown; physical limits look unlikely to bind before 2030",
   basis="Epoch finds training compute has grown about 5 times a year since 2020 and costs about 3.5 times a year, and its 2024 analysis found runs about 10,000 times GPT-4's likely feasible by 2030, with power the first likely limit. The International AI Safety Report 2026 reaches a similar view. Epoch notes that those runs depend on developers' willingness to invest hundreds of billions of dollars; skeptics call that a bet on future returns.",
   quality="trend analysis and an expert report; the financing question is a forecast",
   change="Training spending flattening while compute and power remain available, or the reverse.",
   src=["epoch_trends", "epoch_scaling", "iasr"], moves={"wl5": "fits"}),
 Q(id="waq8", kind="prediction", q="Will new methods keep arriving when old ones slow down?", level="unknown", says="Unknown",
   basis="When plain scaling paid off less, reasoning models lifted Epoch's index to about 14 points a year, against about 6 without them. AI booms in the 1970s and 1980s ended in 'AI winters' when promises outran results. Neither record settles what comes next.",
   quality="one recent trend and a historical pattern",
   change="A sustained stall with no new method replacing the old one, or a further method lifting the trend.",
   src=["epoch_eci"], moves={"wl2": "partly", "wl2a": "partly"}),
]
for k, q in {"wl1a1": "waq3", "wl1b1a": "waq4", "wl2a": "waq8", "wl3a1": "waq4", "wl4a": "waq6", "wl5": "waq7"}.items(): N[k]["q"] = q
def an(k, v, vx, a, f, ch, p=None):
    N[k]["an"] = {"v": v, "vx": vx, "a": a, "f": f, "ch": ch}
    if p: N[k]["an"]["p"] = p
an("wl1", ["truth"], "Forecasts should rest on what the data supports.",
   [{"t": "The gains that matter come mainly from bigger models"},
    {"t": "Good training text is running short"}],
   [{"t": "Some big 2025 releases brought modest benchmark gains"},
    {"t": "A levelling-off curve fits METR's earlier data about as well", "q": "waq1"}],
   "Independent trackers continuing to rise for years after scaling slowed.",
   p=[{"t": "Without breakthroughs, measured progress could level off"}])
an("wl1a", ["truth", "progress"], "Trust repeated outside measurement over impressions.",
   [{"t": "Benchmark scores track the capability people care about", "hit": "wl1a1"}],
   [{"t": "Epoch's index gains about 14 points a year", "q": "waq1"},
    {"t": "METR's task length doubles about every 131 days", "q": "waq1"}],
   "Trackers flattening, or evidence that their tests stopped meaning much.")
an("wl1a1", ["truth"], "Value in use matters more than test scores.",
   [{"t": "Tests that max out or can be gamed mislead about progress"}],
   [{"t": "METR says its suite is nearly saturated", "q": "waq2"},
    {"t": "Most company AI pilots showed no measurable profit effect", "q": "waq3"}],
   "Real-world gains rising in step with benchmark scores.")
an("wl1b", ["progress", "truth"], "The newest measurements should count most.",
   [{"t": "Company-supplied scores reflect the real trend"},
    {"t": "The index's benchmarks still have room to show a slowdown", "hit": "wl1b1"}],
   [{"t": "METR: Anthropic's index grew about 1.9 times faster since October 2025", "q": "waq4"}],
   "An independent check across labs showing no acceleration.",
   p=[{"t": "AI-assisted research keeps raising the pace"}])
an("wl1b1", ["truth"], "A measure that saturates can't show a slowdown.",
   [{"t": "Saturated benchmarks bias the trend estimate", "hit": "wl1b1a"}],
   [{"t": "METR's suite can't reliably measure above 16 hours", "q": "waq2"}],
   "New tests with headroom showing the same trend.")
an("wl2", ["progress"], "Judge the field by results, not one method.",
   [{"t": "A new method will keep turning up when one slows", "hit": "wl2a"}],
   [{"t": "Reasoning models lifted the index to about 14 points a year", "q": "waq1"}],
   "A stall with no new method taking over.")
an("wl3", ["progress"], "Faster research tools speed up the whole field.",
   [{"t": "Faster coding means faster research", "hit": "wl3a"}],
   [{"t": "Anthropic says Claude wrote over 80% of its merged code", "q": "waq4"}],
   "Independent evidence that research output isn't speeding up despite AI help.")
an("wl3a", ["truth"], "Count the whole research loop, not one step.",
   [{"t": "Choosing problems and computing power stay the limits", "hit": "wl3a1"}],
   [{"t": "Anthropic's own essay says progress could flatten"}],
   "AI running whole research loops that lead to faster progress.")
an("wl4", ["progress", "truth"], "Results experts can check are hard to fake.",
   [{"t": "Math results reflect general reasoning ability", "hit": "wl4a"}],
   [{"t": "An OpenAI model disproved a 1946 Erdős conjecture", "q": "waq5"},
    {"t": "A Riemann hypothesis proof was certified as computer-checked", "q": "waq5"}],
   "Errors found in the proofs, or experts rejecting them.")
an("wl4a", ["truth"], "Easy-to-check fields flatter AI.",
   [{"t": "Fields without checkable answers resist AI more"}],
   [{"t": "METR found agents weaker on open-ended work", "q": "waq6"}],
   "Accepted AI results in fields where nothing checks the answer.")
an("wl5", ["truth"], "Spending is a choice, not a law of nature.",
   [{"t": "Returns may not justify costs rising about 3.5 times a year"}],
   [{"t": "Training costs rise about 3.5 times a year", "q": "waq7"}],
   "Spending continuing to rise with returns that justify it.",
   p=[{"t": "Financing, not chips or power, sets the limit first", "by": "2030"}])
for k in N:
    for part in ("a", "p", "f"):
        for x in N[k].get("an", {}).get(part, []): assert len(x["t"].split()) <= 15, (k, x["t"])
json.dump(d, open(P, "w"), indent=1, ensure_ascii=False); open(P, "a").write("\n"); print("ok")
