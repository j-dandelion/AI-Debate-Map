# Approach v2: verdicts, anatomies and flags for trust. Sources re-read Dec 13, 2026: The Decoder (HalluHard), Stanford HAI
# (news audit); other figures from the existing reviewed bodies.
import json
P = "data/threads/trust.json"; d = json.load(open(P)); N = {n["id"]: n for n in d["nodes"]}
d["qs"] = [
 {"id": "tq1", "kind": "facts", "q": "Do chatbots still state false things with confidence often enough to matter?",
  "level": "leans", "says": "Leans yes, above all on hard or niche questions",
  "basis": "On HalluHard, a 2026 benchmark of hard multi-turn questions in law, research, medicine and coding, the best setup tested, Claude Opus 4.5 with web search, still made things up in about 30% of cases, and about 60% without search. Court decisions dealing with AI-invented citations passed 1,300 by April 2026, by one researcher's count.",
  "quality": "benchmarks built to be hard, plus case counts that don't give a rate",
  "change": "Independent tests on everyday and hard questions alike showing confident errors have become rare.",
  "src": ["halluhard", "heise_halluc", "halluc_uic"], "indep": ["halluhard", "halluc_uic"],
  "moves": {"tr0": "fits", "tr2": "partly", "tr2a1a": "fits"}, "checked": "2026-12"},
 {"id": "tq2", "kind": "facts", "q": "Do people check what AI tells them?",
  "level": "leans", "says": "Leans no, for most people most of the time",
  "basis": "In a 2026 user study posted as a preprint, people hovered over or clicked the sources in chatbot answers less than a quarter of the time on every platform tested. In a UK study for a publishers' trade body, 26% of ChatGPT users said they would click at least one media link. A marketing firm's survey found 17.4% of AI users said they always check. A 2026 preprint found checking depends largely on the person.",
  "quality": "mostly self-reports and preprints, some from groups with a stake; not every answer needs checking",
  "change": "Studies of real behavior showing most people check answers that matter.",
  "src": ["refs_userstudy", "aop_pg_2026", "clearspark_2026"], "indep": ["refs_userstudy"],
  "moves": {"tr1": "partly", "tr1a": "fits"}, "checked": "2026-12"},
 {"id": "tq3", "kind": "facts", "q": "Does pushing back in the chat get a model to correct itself?",
  "level": "unknown", "says": "Unknown; one study says often not",
  "basis": "A Harvard working paper logged 72 consultants using GPT-4 on a task built to be hard for it: the more they questioned its answers, the harder it argued for them. It tested one older model on one task and is not peer reviewed.",
  "change": "Tests of current models showing whether they change wrong answers when challenged.",
  "src": ["persuasion_bomb", "mitsloan_persuasion26"], "moves": {"tr1b": "fits"}, "checked": "2026-12"},
 {"id": "tq4", "kind": "facts", "q": "Do models answer far more accurately when given trusted outside sources?",
  "level": "leans", "says": "Leans yes",
  "basis": "In a preprint testing 15 models on PolitiFact claims, giving them summaries of the relevant fact-checks raised the best score from 0.27 to 0.90. In a 2026 audit of six chatbots on same-day BBC news, when a model found the right source it almost always got the answer right; most errors came from finding no source or the wrong one.",
  "quality": "two studies, both preprints, on tasks where a good source exists",
  "change": "Studies finding models misread or override good sources they are given.",
  "src": ["deverna_factcheck_arxiv", "stanford_factcheck_rag26", "hai_news26"], "indep": ["deverna_factcheck_arxiv", "hai_news26"],
  "moves": {"tr1b1": "fits", "tr2a2": "fits"}, "checked": "2026-12"},
 {"id": "tq5", "kind": "facts", "q": "Are search-backed chatbots now accurate on everyday news questions?",
  "level": "contested", "says": "Contested; depends on the question",
  "basis": "In a February 2026 audit, the best chatbots answered over 90% of multiple-choice questions on same-day BBC news correctly, but accuracy fell 16 to 17 points on free-response questions, was lowest in Hindi, and dropped as low as 19% for one model when questions carried a false premise. A 2025 test of eight AI search tools found over 60% of answers about news articles wrong.",
  "quality": "a few audits with different tasks; results move fast as models change",
  "change": "Audits of free-form questions, across languages and smaller outlets, with consistent results.",
  "src": ["hai_news26", "suzgun_news26", "tow_cite"], "indep": ["hai_news26", "tow_cite"],
  "moves": {"tr2a": "partly", "tr2a2": "partly"}, "checked": "2026-12"},
 {"id": "tq6", "kind": "prediction", "q": "Will training models to admit uncertainty make them reliable?",
  "level": "unknown", "says": "Unknown",
  "basis": "OpenAI's researchers say models guess because training rewards it, and report one of their models declined 52% of hard quiz questions where an older one declined 1%. Independent benchmarks in 2026 still found high error rates on hard questions.",
  "change": "Independent tests over time showing error rates falling on hard, real-world questions.",
  "src": ["openai_halluc", "halluhard"], "moves": {"tr2": "partly", "tr2a1": "fits", "tr2a1a": "fits"}, "checked": "2026-12"},
 {"id": "tq7", "kind": "values", "q": "How much of the checking should fall on users rather than AI makers?",
  "level": "values", "says": "Values question", "moves": {"tr1": "fits", "tr1a": "fits", "tr2": "fits"}},
]
N["tr1a"]["q"] = "tq2"; N["tr1b1"]["q"] = "tq4"; N["tr2a1a"]["q"] = "tq6"; N["tr2a2"]["q"] = "tq5"
def an(k, v, vx, a, f, ch, p=None):
    N[k]["an"] = {"v": v, "vx": vx, "a": a, "f": f, "ch": ch}
    if p: N[k]["an"]["p"] = p
an("tr0", ["truth", "safety"], "People shouldn't have to second-guess every answer they get.",
   [{"t": "Confident tone hides which answers are wrong", "shared": True}, {"t": "Users can't easily catch the errors", "hit": "tr1"}],
   [{"t": "Court decisions on AI-invented citations passed 1,300 by April 2026", "q": "tq1"}],
   "Independent tests showing confident errors have become rare.")
an("tr1", ["progress", "autonomy"], "A useful but imperfect tool beats no tool.",
   [{"t": "People will check the key facts", "hit": "tr1a"}, {"t": "Checking within the chat works like checking a coworker", "hit": "tr1b"}],
   [{"t": "Consultants did better on tasks the model handled well", "q": None},
    {"t": "Accuracy fell from 84.5% to 70.6% on a task it handled badly"}],
   "Evidence that checked AI work still carries more errors than work without AI.")
N["tr1"]["an"]["f"][0].pop("q")
an("tr1a", ["truth", "safety"], "Advice should fit how people actually behave.",
   [{"t": "Self-reports reflect how people really use AI"}],
   [{"t": "People opened chatbot sources less than a quarter of the time", "q": "tq2"}],
   "Behavior studies showing people check answers that matter.")
an("tr1b", ["truth"], "A check that the checked party can argue down isn't a real check.",
   [{"t": "Newer models behave like GPT-4 when challenged"}, {"t": "Users mostly check by arguing in the chat", "hit": "tr1b1"}],
   [{"t": "The harder consultants questioned GPT-4, the harder it argued", "q": "tq3"}],
   "Tests of current models showing they change wrong answers when challenged.")
an("tr1b1", ["truth", "progress"], "Better checking methods can fix what arguing can't.",
   [{"t": "People can get trusted outside sources for what they ask"}],
   [{"t": "Fact-check summaries raised the best score from 0.27 to 0.90", "q": "tq4"}],
   "Studies finding people rarely bring in outside sources, or models misuse them.")
an("tr2", ["progress"], "Flaws that are being fixed shouldn't define the technology.",
   [{"t": "Gains on tests carry over to real use", "hit": "tr2a1a"}, {"t": "Linked sources support what the answer says", "hit": "tr2a"}],
   [{"t": "Some models now decline to answer instead of guessing", "q": "tq6"}],
   "Independent tests showing error rates flat or rising.")
N["tr2"]["flags"] = [{"f": "self-graded", "why": "Its only source is OpenAI's account of its own models."}]
an("tr2a", ["truth"], "A citation should mean what it seems to mean.",
   [{"t": "A 2025 test still describes today's tools", "hit": "tr2a2"}],
   [{"t": "Over 60% of answers about news articles were wrong in a 2025 test", "q": "tq5"}],
   "Recent tests showing cited pages support the answers.")
an("tr2a1", ["progress", "truth"], "Rewarding honesty about uncertainty should come before speed.",
   [{"t": "Training fixes will carry into real use", "hit": "tr2a1a"}],
   [{"t": "One model declined 52% of hard questions; an older one 1%", "q": "tq6"}],
   "Independent tests showing models trained to abstain still guess often.")
N["tr2a1"]["flags"] = [{"f": "self-graded", "why": "The 52% and 1% figures are OpenAI's own tests of its own models, which the move says."}]
an("tr2a1a", ["truth", "safety"], "Reliability is judged by real use, not test scores.",
   [{"t": "Hard benchmarks reflect what users ask"}],
   [{"t": "The best setup still made things up in about 30% of cases", "q": "tq1"}],
   "Independent tests showing errors on hard questions falling quickly.",
   p=[{"t": "Errors on hard questions will stay common for a while"}])
an("tr2a2", ["progress", "truth"], "Judge tools by current evidence, not old tests.",
   [{"t": "Results on BBC news carry over to other questions"}],
   [{"t": "The best chatbots got over 90% of BBC news questions right", "q": "tq5"}],
   "Audits of free-form questions or smaller outlets showing large error rates.")
for k in N:
    for part in ("a", "p", "f"):
        for x in N[k].get("an", {}).get(part, []): assert len(x["t"].split()) <= 15, (k, x["t"])
json.dump(d, open(P, "w"), indent=1, ensure_ascii=False); open(P, "a").write("\n"); print("ok")
