# Approach v2: verdicts and anatomies for mathai. Figures from the existing reviewed bodies.
# Review (Dec 14, 2026): one content reviewer and one blind-verdict reviewer (Opus; Haiku isn't offered in this environment).
# Applied: 11 content fixes (Gowers's condition and OpenAI's announcement, who chose the checkers, Vakil's description, the
#   comparison file's timing, Litt and Radziwill wording, 'related techniques', credit dropped from mrq7, the 333 date, mr2 to mrq6,
#   mr3's hedge, mr4 and mr5a assumptions) plus notes: mr5a value accountability; 'one of three submitted' in mrq8; anatomies added
#   for mr1a1, mr1a2, mr1b1 and mr5a1 so both sides' replies get them.
# Blind verdicts followed: mrq1 and mrq5 to settled. mrq7 reworded to 'Is the proof correct?' (blind said 'leans no' to 'confirmed').
# Blind kept against: mrq4 stays leans (blind: settled), since the certification is three weeks old and no readable proof exists to test it.
# Left as a note: mrq10 may be partly empirical (conflicts of interest can bias what is released).
# Anthropic (Riemann result), OpenAI (unit distance, Navier-Stokes) and Google DeepMind (Erdős, AlphaEvolve) are each parties to their own results.
import json
P = "data/threads/mathai.json"; d = json.load(open(P)); N = {n["id"]: n for n in d["nodes"]}
Q = lambda **k: dict(checked="2026-12", **k)
d["qs"] = [
 Q(id="mrq1", kind="facts", q="Has AI solved genuine open math problems?", level="settled", says="Strong consensus: yes, for some problems",
   basis="OpenAI announced that one of its models disproved Erdős's 1946 unit distance conjecture; Tim Gowers wrote that, had a human submitted the paper to Annals of Mathematics, he would have recommended acceptance, and human mathematicians improved on it within weeks (Quanta). DeepMind reports its agent solved 9 of 353 formalized Erdős problems with proofs checked by computer. OpenAI chose the outside mathematicians who checked and commented on the proof.",
   quality="expert review, independent reporting and machine-checked proofs",
   change="Errors found in the checked proofs, or the results turning out to be already known.",
   src=["quanta_erdos", "conv_unit", "dm_formal"], indep=["quanta_erdos"],
   moves={"mr1": "fits", "mr1a": "partly", "mr1b": "partly", "mr1b1": "fits"}),
 Q(id="mrq2", kind="facts", q="Are many AI 'solutions' rediscoveries of known results?", level="leans", says="Leans yes, often",
   basis="A widely shared 'solution' to Erdős problem 333 had been proved by Erdős and Newman in 1977. DeepMind's January 2026 sweep of 700 problems labelled open found four new solutions and old, forgotten solutions for nine more. The Erdős problems site's maintainer warns of long AI-assisted papers no human has read.",
   quality="reported cases and one lab's own sweep",
   change="A systematic count showing rediscoveries are rare among AI-claimed results.",
   src=["quanta_erdos"], indep=["quanta_erdos"], moves={"mr1a": "fits", "mr1": "partly"}),
 Q(id="mrq3", kind="prediction", q="Does AI speed up checking about as much as claiming?", level="unknown", says="Unknown",
   basis="In one case, reviewers using different AI models reported problems in a 940-page proof claim that he describes as written without AI, within about eight hours, as the president of the American Mathematical Society noted. Computer-checked proofs settle correctness but not novelty. No count compares claims made with claims checked.",
   quality="single cases",
   change="Data on how long AI-assisted claims take to be confirmed or refuted.",
   src=["vakil_masullo", "dm_formal"], moves={"mr1a2": "fits", "mr1a1": "partly", "mr1a": "partly"}),
 Q(id="mrq4", kind="facts", q="Is the Lean proof of the Riemann hypothesis a valid proof of the standard statement?", level="leans", says="Leans yes, as a formal proof",
   basis="The Lean FRO and Mathlib Initiative certified the proof on Nov 21, 2026: dozens of people rebuilt it, two independent tools matched its theorem to Mathlib's existing definition, and several separately written checkers accepted a frozen export. That definition predates the proof, though the comparison file was added after the announcement; a 2025 paper reports an early flaw at s = 1 that was caught and fixed. Some outside checks were run with Claude Code. Anthropic, which employs the announcer and makes Claude, is a party.",
   quality="independent machine checking against a pre-existing statement; no human-readable proof yet",
   change="A flaw found in a checker, the export or the statement, or a reasoned refutation.",
   src=["lean_rh", "sutherland_rh", "loeffler_stoll", "nature_rh"], indep=["lean_rh", "loeffler_stoll", "nature_rh"],
   moves={"mr5": "fits", "mr5b": "partly", "mr5b1": "fits", "mr5c": "partly"}),
 Q(id="mrq5", kind="facts", q="Does any human yet understand why the Riemann proof works?", level="settled", says="Strong consensus: not yet",
   basis="Alpöge's note says a readable version does not exist yet, though it includes a sketch of the argument. The README of a shorter version says no mathematician has read it through. Daniel Litt, quoted by The Conversation, described a proof exceedingly likely to be correct that no human yet understands; Maksym Radziwill told Quanta that Lean checks rules, not why.",
   quality="the authors' own statements and mathematicians' comments",
   change="A human-readable proof that experts say they follow.",
   src=["alpoge_note", "sernau_grh", "quanta_rh", "conv_rh"], indep=["quanta_rh", "conv_rh"],
   moves={"mr5a": "fits", "mr5a1": "partly", "mr5": "partly"}),
 Q(id="mrq6", kind="prediction", q="Will opaque AI proofs be turned into human understanding?", level="unknown", says="Unknown; one early case went fast",
   basis="After the unit distance result, mathematicians improved it within weeks and used related techniques within days to solve other problems. For the Riemann proof, shorter Lean versions appeared on Nov 25 and a public project to write a readable proof was proposed on Nov 24. The Navier-Stokes manuscript is still being digested.",
   quality="one completed case and efforts just started",
   change="A readable Riemann or Navier-Stokes proof that experts accept, or efforts stalling.",
   src=["quanta_erdos", "sernau_grh", "tao_polymath", "npr_ns"],
   moves={"mr2a": "fits", "mr5a1": "fits", "mr2": "partly", "mr5a": "partly"}),
 Q(id="mrq7", kind="facts", q="Is OpenAI's Navier-Stokes proof correct?", level="unknown", says="Unknown; believed correct, not confirmed",
   basis="Mathematicians told NPR they believe the 166-page proof is technically correct. A King's College London and Cambridge preprint, not yet peer reviewed, found its Lean version doesn't fully match the written proof, while saying this doesn't show the proof is wrong.",
   quality="expert comment and a preprint; no full independent check reported",
   change="A completed independent check of the written proof.",
   src=["npr_ns", "kcl_ns", "arxiv_ns"], moves={"mr2": "partly", "mr5b": "partly"}),
 Q(id="mrq8", kind="prediction", q="Will AI research results reach fields without automatic checking?", level="unknown", says="Unknown",
   basis="Google DeepMind says AlphaEvolve pays off most where progress can be measured systematically. The AI Scientist's paper, one of three submitted, passed a workshop that accepted about 70% of submissions, with humans choosing the topic; its tests covered machine-learning research only.",
   quality="the developers' own assessments and one workshop result",
   change="Accepted results in fields with no automatic scorer.",
   src=["alphaevolve", "nature_aiscientist26", "ubc_aiscientist26"], moves={"mr4a": "fits", "mr4": "partly"}),
 Q(id="mrq9", kind="values", q="Does a result count as discovery if no one understands it yet?", level="values", says="A values question",
   basis="One side holds that a checked proof is a result; the other that mathematics exists to explain why, so understanding is part of the result.",
   moves={"mr1a1": "fits", "mr2": "fits", "mr5a": "fits", "mr5a1": "partly"}),
 Q(id="mrq10", kind="values", q="Should who announces a result, and how, change its weight?", level="values", says="A values question",
   basis="One side says checked mathematics stands however it was announced; the other that credit, timing and corporate interest bear on trust.",
   moves={"mr3": "fits", "mr5c": "fits"}),
 Q(id="mrq11", kind="values", q="Does a low success rate matter if each success is machine-checked?", level="values", says="A values question",
   basis="Both sides accept the figures (9 of 353 Erdős problems; 44 of 492 OEIS conjectures). They differ on whether cost and failed attempts count against the results.",
   moves={"mr1b": "fits", "mr1b1": "fits"}),
]
for k, q in {"mr1a2": "mrq3", "mr2a": "mrq6", "mr5a1": "mrq6", "mr5b1": "mrq4", "mr4a": "mrq8"}.items(): N[k]["q"] = q
def an(k, v, vx, a, f, ch, p=None):
    N[k]["an"] = {"v": v, "vx": vx, "a": a, "f": f, "ch": ch}
    if p: N[k]["an"]["p"] = p
an("mr1", ["progress", "truth"], "A checked new result is the real test.",
   [{"t": "The solved problems were genuinely open", "hit": "mr1a"},
    {"t": "A few successes show real ability, despite low rates", "hit": "mr1b"}],
   [{"t": "An OpenAI model disproved a 1946 Erdős conjecture", "q": "mrq1"},
    {"t": "DeepMind's agent solved 9 of 353 formal Erdős problems", "q": "mrq1"}],
   "The results turning out wrong or already known.")
an("mr1a", ["truth", "accountability"], "Claims need checking before credit.",
   [{"t": "Checking capacity can't keep pace with AI output", "hit": "mr1a2"}],
   [{"t": "A shared Erdős 333 'solution' had been settled in 1977", "q": "mrq2"},
    {"t": "DeepMind's sweep: four new solutions, nine old ones", "q": "mrq2"}],
   "Evidence that AI claims are vetted as fast as they appear.")
an("mr1b", ["truth"], "Base rates matter when judging a tool.",
   [{"t": "Low solve rates limit what the successes mean", "hit": "mr1b1"}],
   [{"t": "The agent solved 9 of 353 attempted Erdős problems"}],
   "Higher solve rates on problems not chosen as tractable.")
an("mr2", ["truth", "access"], "Mathematics is about understanding, not only answers.",
   [{"t": "An unreadable proof adds little method to the field", "hit": "mr2a"}],
   [{"t": "Mathematicians say the 166-page proof teaches little so far", "q": "mrq6"},
    {"t": "NPR estimated $6 to $10 million in computing"}],
   "The proof yielding new methods once rewritten.")
an("mr2a", ["progress"], "Understanding can follow a result.",
   [{"t": "Other opaque proofs will be digested like the unit distance one"}],
   [{"t": "Mathematicians improved the unit distance result within weeks", "q": "mrq6"}],
   "The Navier-Stokes proof staying opaque despite serious effort.")
an("mr3", ["accountability", "fairness"], "Credit and process bear on trust.",
   [{"t": "How a result arose changes how it should be credited"}],
   [{"t": "A researcher believes OpenAI was tipped off; OpenAI's inquiry disagrees"},
    {"t": "25 Fields Medalists criticized AI companies' goals"}],
   "An independent finding that the discovery was independent.")
an("mr4", ["progress"], "Useful results outside pure math count too.",
   [{"t": "Company-reported gains reflect real research ability"},
    {"t": "Successes in automatically scored fields show general research ability", "hit": "mr4a"}],
   [{"t": "Google says AlphaEvolve recovered about 0.7% of its computing"},
    {"t": "An AI-written paper passed workshop review in 2025", "q": "mrq8"}],
   "Independent checks finding the gains smaller or not new.")
an("mr4a", ["truth"], "Automatic scoring flatters AI.",
   [{"t": "Fields without automatic scorers will resist these tools"}],
   [{"t": "The workshop accepted about 70% of submissions", "q": "mrq8"}],
   "Accepted AI results in fields with no automatic scorer.")
an("mr5", ["progress", "truth"], "Machine checking can settle correctness.",
   [{"t": "Formal checking against a vetted statement establishes the proof", "hit": "mr5b"},
    {"t": "A certified proof counts before anyone understands it", "hit": "mr5a"}],
   [{"t": "The Lean FRO and Mathlib certified the proof on Nov 21", "q": "mrq4"}],
   "A flaw found in the statement, the export or the checkers.")
an("mr5a", ["truth", "accountability"], "Mathematics should answer why, for people.",
   [{"t": "Understanding is part of what a proof is for"},
    {"t": "A proof should be understood when it is announced", "hit": "mr5a1"}],
   [{"t": "Alpöge's note says no readable version exists yet", "q": "mrq5"}],
   "A human-readable proof that experts follow.")
an("mr5b", ["truth"], "A passing check can still prove the wrong thing.",
   [{"t": "Statement errors could go unnoticed in this case", "hit": "mr5b1"}],
   [{"t": "The first Lean statement of the hypothesis had a flaw at s = 1", "q": "mrq4"},
    {"t": "A preprint found a Navier-Stokes Lean version mismatched its text", "q": "mrq7"}],
   "Evidence the statement and checkers were independently vetted.")
an("mr5c", ["accountability"], "Interested parties deserve extra scrutiny.",
   [{"t": "The announcer's stake could shape what was released, and when"}],
   [{"t": "The announcer works at Anthropic, which makes Claude"},
    {"t": "Some outside checks used Claude Code"}],
   "Checks rerun without the company's tools reaching the same result.")
an("mr5b1", ["truth"], "Fix the statement before the proof exists.",
   [{"t": "Mathlib's existing definition is the right target statement"}],
   [{"t": "Two tools matched the theorem to Mathlib's definition", "q": "mrq4"}],
   "A flaw found in Mathlib's definition or in the checkers.")
an("mr1a1", ["truth"], "A mechanical check removes the need for trust.",
   [{"t": "Correctness is the main part of the checking problem"}],
   [{"t": "Lean checks every logical step of a proof", "q": "mrq3"}],
   "Formal statements often turning out not to say what was meant.")
an("mr1a2", ["progress"], "The same tools can help the checkers.",
   [{"t": "AI-assisted review scales with AI-assisted claims"}],
   [{"t": "Reviewers flagged problems in a 940-page claim within hours", "q": "mrq3"}],
   "Unchecked AI claims piling up despite AI-assisted review.")
an("mr1b1", ["progress"], "A checked success counts whatever it cost to find.",
   [{"t": "Machine checking makes each success trustworthy"}],
   [{"t": "DeepMind reports a few hundred dollars per solved problem"}],
   "Full costs, including failures, outweighing the results.")
an("mr5a1", ["progress", "truth"], "Understanding can follow the proof.",
   [{"t": "Explaining efforts will produce a readable proof"}],
   [{"t": "Shorter Lean versions appeared on Nov 25", "q": "mrq6"}],
   "Explaining efforts stalling without a readable proof.")
for k in N:
    for part in ("a", "p", "f"):
        for x in N[k].get("an", {}).get(part, []): assert len(x["t"].split()) <= 15, (k, x["t"])
json.dump(d, open(P, "w"), indent=1, ensure_ascii=False); open(P, "a").write("\n"); print("ok")
