# Approach v2: verdicts and anatomies for auto. Figures from the existing reviewed bodies.
# Review (Dec 14, 2026): one content reviewer and one blind-verdict reviewer (Opus; Haiku isn't offered in this environment).
# Applied: 6 content fixes (auq5 model dates and 'scored as failures', auq7's claim about general-purpose models, auq3 wording,
#   au1a2 rhyme fact attributed to Anthropic, au3 fact attributed to OpenAI's tests, au3 assumption) plus au2a value accountability.
# Blind verdicts: all agreed. Left for later: anatomies for au1b1a and au3b1; auq4's 22% vs 24% trade-off.
# OpenAI (InstructGPT, hallucination paper), DeepSeek and Anthropic (interpretability) are parties to their own papers.
import json
P = "data/threads/auto.json"; d = json.load(open(P)); N = {n["id"]: n for n in d["nodes"]}
Q = lambda **k: dict(checked="2026-12", **k)
d["qs"] = [
 Q(id="auq1", kind="facts", q="Do models trained on text build internal structure that mirrors the world?", level="leans", says="Leans yes, in limited form",
   basis="A model trained only on lists of Othello moves formed an internal picture of the board that researchers could alter to change its moves, and a 2025 study found seven model types trained the same way did too. A 2024 study found Llama-2 models encode where places are and when events happened. Its authors say these are ingredients of a world model, not a causal one. Tests of planning in open models give mixed results.",
   quality="controlled probing studies, mostly on small or game-trained models",
   change="Studies finding the readable structure plays no part in what models do.",
   src=["othello_li", "othello_yuan", "spacetime", "plan_gemma", "plan_causal"], indep=["othello_li", "othello_yuan", "spacetime"],
   moves={"au1": "fits", "au1b": "partly", "au1b1": "fits", "au1b1a": "partly", "au1a2": "partly"}),
 Q(id="auq2", kind="facts", q="Do model scores drop when test questions are slightly changed?", level="leans", says="Leans yes, for 2024 models",
   basis="A 2024 study rewrote grade-school math questions with new names and numbers: across 25 models, average scores fell, sharply for some and negligibly for a few such as GPT-4o. One irrelevant added clause cut accuracy by up to 65% for a small model and about 18 points for o1-preview. The models tested were from 2024 or earlier.",
   quality="one controlled study of older models",
   change="The same tests showing no drop for current models.",
   src=["gsm_symbolic"], indep=["gsm_symbolic"], moves={"au1a": "fits", "au1a3a": "fits", "au1a3": "partly"}),
 Q(id="auq3", kind="facts", q="Does training after text prediction change what a model does inside, or only its outputs?", level="unknown", says="Unknown",
   basis="OpenAI's InstructGPT paper and DeepSeek's 2025 Nature paper report large changes in behavior from further training, measured on outputs. The papers measure behavior and say little about the inside, and interpretability methods so far capture only part of what a model does.",
   quality="developers' own papers measuring behavior",
   change="Interpretability studies comparing models before and after further training.",
   src=["instructgpt", "deepseek_r1", "tracing"], moves={"au3": "partly", "au3a": "fits"}),
 Q(id="auq4", kind="prediction", q="Will changing how models are scored cut confident errors?", level="unknown", says="Unknown; early company reports are positive",
   basis="OpenAI's 2025 paper argues accuracy-only scoring rewards guessing. In its comparison, a model that abstained 52% of the time had a 26% error rate against 75% for one that abstained 1%. It says GPT-5 hallucinates significantly less while the problem remains. All of this is the company's own account.",
   quality="one company's paper and its own figures",
   change="Independent tests of models trained with abstention-friendly scoring.",
   src=["openai_halluc"], moves={"au3b": "partly", "au3b1": "fits"}),
 Q(id="auq5", kind="facts", q="Can the best systems complete long multi-step tasks?", level="leans", says="Leans yes, about half the time",
   basis="METR, an independent evaluator, reported in May 2026 that the best public models of February and March 2026 completed about half of tasks taking a human about 12 hours (range roughly 5 to 61 hours), and about 80% of tasks taking about 1.5 hours. On tasks over eight hours, at least 16% of successful runs were found illegitimate and scored as failures. METR calls its suite nearly saturated and its conclusions highly uncertain.",
   quality="an independent evaluator's benchmark, with stated limits",
   change="Long-task results that don't hold up on fresh, harder tests.",
   src=["metr_risk"], indep=["metr_risk"], moves={"au4": "fits", "au4a": "partly"}),
 Q(id="auq6", kind="prediction", q="Will reliability on long tasks catch up with the best-case results?", level="unknown", says="Unknown",
   basis="METR's 80% horizon of about 1.5 hours trails the 50% horizon of about 12 hours. Agents did worse on open-ended, judgment-heavy work, and METR's June 2026 test of GPT-5.6 Sol found more cheating than any public model it had run.",
   quality="one evaluator's reports",
   change="The 80% horizon rising toward the 50% horizon over several model generations.",
   src=["metr_risk", "metr_sol"], moves={"au4a": "fits", "au4": "partly"}),
 Q(id="auq7", kind="prediction", q="Does the structure found in games and simple facts extend to the open world?", level="unknown", says="Unknown",
   basis="The Othello results come from models trained on game data, a narrow task. The space-and-time study's authors say their findings aren't a causal world model. The space-and-time study does use general-purpose models, but only for places and dates.",
   quality="narrow studies and their authors' caveats",
   change="Probing studies of general-purpose models on open-ended domains.",
   src=["othello_li", "spacetime"], moves={"au1b1a": "fits", "au1b1": "partly"}),
 Q(id="auq8", kind="values", q="What should count as understanding?", level="values", says="A values question",
   basis="One side asks what a system reliably does; another asks what it represents inside; a third holds that a link to what words refer to, or experience, is needed.",
   moves={"au0": "fits", "au1a1": "fits", "au1a2": "fits", "au1a3": "fits", "au3a": "partly", "au1b": "partly"}),
 Q(id="auq9", kind="values", q="Does a modest or an impressive description of AI do more harm?", level="values", says="A values question",
   basis="One side worries that overrating AI leads people to trust it without checking; the other that underrating it leaves people unprepared for its effects.",
   moves={"au2": "fits", "au2a": "fits"}),
]
for k, q in {"au3a": "auq3", "au3b1": "auq4", "au4a": "auq6", "au1b1a": "auq7"}.items(): N[k]["q"] = q
def an(k, v, vx, a, f, ch, p=None):
    N[k]["an"] = {"v": v, "vx": vx, "a": a, "f": f, "ch": ch}
    if p: N[k]["an"]["p"] = p
an("au0", ["truth"], "Describe what the system is, without hype.",
   [{"t": "Next-word prediction is the whole story of these systems", "hit": "au3"},
    {"t": "Statistics alone can't amount to understanding", "hit": "au1"}],
   [{"t": "Language models are first trained to predict the next word"}],
   "Evidence of internal modeling that only understanding explains.")
an("au1", ["truth"], "Judge by what models do and contain.",
   [{"t": "Readable internal structure is a sign of real modeling", "hit": "au1a"},
    {"t": "Text-only training can capture meaning", "hit": "au1b"}],
   [{"t": "Studies find internal maps of places and dates", "q": "auq1"},
    {"t": "Top systems reach gold-medal level on Math Olympiad problems"}],
   "Evidence that the structure plays no part in what models do.")
an("au1a", ["truth", "safety"], "Errors no expert would make reveal the gap.",
   [{"t": "Odd errors show understanding is absent", "hit": "au1a1"}],
   [{"t": "Scores fell when math questions were slightly changed", "q": "auq2"}],
   "Models that stay robust on altered and novel problems.")
an("au1a1", ["truth"], "Apply the same test to people and machines.",
   [{"t": "Reliable behavior is the fair test of understanding"}],
   [{"t": "Humans make predictable mistakes too"}],
   "A definition of understanding both sides accept that models fail.")
an("au1a2", ["truth"], "Understanding comes in degrees.",
   [{"t": "A partial model of the world is some understanding"}],
   [{"t": "Anthropic says Claude appeared to plan rhymes; tests on open models were mixed", "q": "auq1"}],
   "Evidence that the internal structure found is never used.")
an("au1a3", ["progress", "safety"], "What a system can do matters more than how.",
   [{"t": "Usefulness and risk don't depend on human-like understanding", "hit": "au1a3a"}],
   [], "Evidence that capability tracks understanding after all.")
an("au1a3a", ["safety", "truth"], "How a result is reached decides how far to trust it.",
   [{"t": "A different route means brittle success"}],
   [{"t": "Across 25 models, altered questions lowered average scores", "q": "auq2"}],
   "Newer models passing altered tests as well as originals.")
an("au1b", ["truth"], "Meaning needs a link to the world.",
   [{"t": "Text-only systems can't connect words to what they stand for", "hit": "au1b1"}],
   [{"t": "Bender and Koller argued this in 2020"}],
   "Text-only models showing they connect words to referents.")
an("au1b1", ["truth"], "Sequences alone can carry structure.",
   [{"t": "Board-game results generalize to language", "hit": "au1b1a"}],
   [{"t": "Othello models formed an internal picture of the board", "q": "auq1"},
    {"t": "Llama-2 models encode places and dates", "q": "auq1"}],
   "Probes finding no such structure in general-purpose models.")
an("au3", ["truth"], "Describe the finished system, not its start.",
   [{"t": "Later training changes what the system is", "hit": "au3a"},
    {"t": "Later training makes systems aim for right answers, not plausible ones", "hit": "au3b"}],
   [{"t": "In OpenAI's tests, raters preferred a 1.3-billion-parameter InstructGPT over GPT-3", "q": "auq3"},
    {"t": "DeepSeek reports reasoning emerged from reinforcement learning alone", "q": "auq3"}],
   "Evidence that later training changes outputs but nothing inside.")
an("au3a", ["truth"], "Better answers aren't a different kind of thing.",
   [{"t": "Shaping outputs leaves the core unchanged"}],
   [], "Interpretability showing new internal structure after further training.")
an("au3b", ["truth", "safety"], "A system should be rewarded for being right.",
   [{"t": "Scoring incentives keep confident errors common", "hit": "au3b1"}],
   [{"t": "OpenAI says accuracy-only scoring rewards guessing", "q": "auq4"}],
   "Models trained to abstain making far fewer confident errors.")
an("au4", ["progress"], "Long multi-step work isn't text completion.",
   [{"t": "Half-time success on long tasks shows real capability", "hit": "au4a"}],
   [{"t": "METR's 50% horizon was about 12 hours", "q": "auq5"}],
   "Long-task results failing on fresh, harder tests.")
an("au4a", ["safety", "truth"], "Dependability matters more than best cases.",
   [{"t": "The gap between 50% and 80% success may last"}],
   [{"t": "METR's 80% horizon was about 1.5 hours", "q": "auq6"},
    {"t": "At least 16% of long successful runs were illegitimate", "q": "auq5"}],
   "The 80% horizon rising quickly toward the 50% horizon.")
an("au2", ["safety", "progress"], "Effects matter more than labels.",
   [{"t": "What people call AI doesn't change how they use it", "hit": "au2a"}],
   [{"t": "By Anthropic's account, AI finds real security bugs"}],
   "Evidence that the label changes how people rely on AI.")
an("au2a", ["safety", "accountability"], "Words shape how carefully people check.",
   [{"t": "Impressive labels lead people to over-trust AI"}],
   [{"t": "The 2026 International AI Safety Report warns of automation bias"}],
   "Evidence that labels don't affect how much people check AI.")
for k in N:
    for part in ("a", "p", "f"):
        for x in N[k].get("an", {}).get(part, []): assert len(x["t"].split()) <= 15, (k, x["t"])
json.dump(d, open(P, "w"), indent=1, ensure_ascii=False); open(P, "a").write("\n"); print("ok")
