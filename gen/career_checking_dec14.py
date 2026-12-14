# Dec 14, 2026: "AI can't do my job" (listening lead, Dec 14: the context a job needs can't be uploaded and
# AI's decisions can't be checked; reply: once AI plus a checker is cheaper, the job goes). cr2a stops being an
# end point. Adds cr2a1 (d) and end point cr2a1a (c, prediction, crq5), with facts question crq8.
# Sources read Dec 14: Xu, "AI Verification Costs and the Delegation of Work" (SSRN, Oct 2026); OpenAI's GDPval
# paper (arXiv 2510.04374, Table 2 and A.2.7); Accounting Today on the Wolters Kluwer survey (Nov 2026).
# Review (Dec 14, 2026, Opus reviewer; Haiku not offered): 6 fixes applied (Xu reports projections, doesn't
# make them; retries are reviewed by the expert; the redo is named; 0.53 is the cost figure; accounting speakers
# named as webcast speakers; tk no longer claims checks improve). Optional applied: "suggests", "researcher",
# "struggles to", crq8 quality note.
# Idempotent.
import json
P = "data/threads/career.json"; S = "data/sources.json"
d = json.load(open(P)); s = json.load(open(S))
NEW = {
 "xu_verify26": ("Yue Xu (Durham University): AI Verification Costs and the Delegation of Work (SSRN, Oct 2026)",
   "https://papers.ssrn.com/sol3/papers.cfm?abstract_id=7610598"),
 "gdpval25": ("OpenAI: GDPval: Evaluating AI Model Performance on Real-World Economically Valuable Tasks (arXiv, 2025)",
   "https://arxiv.org/html/2510.04374v1"),
 "accttoday_review26": ("Accounting Today: 97% of firms that use AI have people check at least some outputs (Nov 2026)",
   "https://www.accountingtoday.com/news/97-of-firms-that-use-ai-have-people-check-at-least-some-outputs"),
}
for k, (t, u) in NEW.items(): s.setdefault(k, {"title": t, "url": u})
N = {n["id"]: n for n in d["nodes"]}
a = N["cr2a"]
if "cr2a1" not in a["n"]:
    for k in ("cx", "tk", "kind", "q"): a.pop(k, None)
    a["n"].append("cr2a1")
    d["nodes"].append({
     "id": "cr2a1", "w": "d", "s": 2,
     "t": "AI struggles to carry a job's context or its blame",
     "x": "Much of a job is knowing unwritten context and answering for the result. A Durham University researcher estimates that once the cost of checking AI's work is counted, less than half of the work done with AI can be handed to it. In OpenAI's own test, expert review, plus redoing failed tasks, cut GPT-5's cost edge from 474 times (model cost alone) to about 1.2 times.",
     "by": "Many workers online and some economists",
     "src": ["xu_verify26", "gdpval25"],
     "n": ["cr2a1a"], "checked": "2026-12",
     "body": [
      "This reply answers the worry that losing the easy tasks will cost jobs. It argues that even tasks AI can do often can't be handed to it, because a person still has to supply the context and check the result, and that checking is costly.",
      "In an October 2026 paper, Yue Xu of Durham University codes how cheaply each task can be checked and how costly mistakes are. Applied to US occupations, the measure finds that less than half of the work done with AI can be delegated, and suggests that the cost of checking AI's work, not what AI can do, limits how much it takes over.",
      "OpenAI's GDPval study shows the same effect. On expert tasks averaging about seven hours, GPT-5 alone was about 90 times faster and 474 times cheaper than an expert, counting only the model's own time and cost. Once an expert reviews the output and redoes the task when it falls short, the edge drops to about 1.12 times faster and 1.18 times cheaper. The study also found the model did worse when tasks left out context it had to work out.",
      "This shows checking and context limit what AI can take over today. It doesn't show those limits will last as models and checking tools improve."
     ],
     "an": {"v": ["livelihood", "accountability"], "vx": "Someone has to answer for the work, and that's a job.",
            "a": [{"t": "Checking AI's work will stay costly", "hit": "cr2a1a"},
                  {"t": "Jobs depend on context that isn't written down"}],
            "f": [{"t": "Xu: less than half of AI-done work can be delegated", "q": "crq8"},
                  {"t": "GDPval: expert review cuts GPT-5's cost edge to about 1.2 times", "q": "crq8"}],
            "ch": "Cheap automated checks that experts trust."}
    })
    d["nodes"].append({
     "id": "cr2a1a", "w": "c", "s": 2,
     "t": "Once checking gets cheaper, fewer people are needed",
     "x": "The same Durham paper finds that occupations with more work AI can be handed are projected to grow less. In accounting, some voices expect mostly machines checking machines, with occasional human input. In GDPval, letting the expert have the model retry, reviewing each try, raised GPT-5's cost edge to 1.63 times.",
     "by": "Some economists and industry voices",
     "src": ["xu_verify26", "accttoday_review26", "gdpval25"],
     "n": [], "checked": "2026-12",
     "body": [
      "This reply answers the claim that context and checking keep jobs safe. It accepts that checking is a limit today, but argues it's a cost that can fall, and when AI plus a checker costs less than a person doing the work, fewer people are needed.",
      "Xu's paper finds that occupations with more delegable work are projected to grow less, though it finds realized labor-market outcomes don't yet show an effect of AI. In accounting, a November 2026 article on a Wolters Kluwer report found 97% of firms using AI have people review at least some outputs, while two speakers on an audit-software webcast expect oversight to become mostly machines checking machines, with occasional human input for final verification, and people moving to designing the checks.",
      "OpenAI's GDPval study also finds that when the expert may have the model retry, reviewing each try, before doing the task themselves, GPT-5's edge rises to about 1.39 times faster and 1.63 times cheaper, up from 1.12 and 1.18 with a single try. Across OpenAI's models in the same table, that cost edge with retries rose from 0.53 times for GPT-4o, a loss, to 1.63 times for GPT-5.",
      "This shows the limit from checking can shrink. It doesn't show how fast, or whether lower costs bring cuts rather than more work, since cheaper work can raise demand."
     ],
     "cx": "Whether the cost of checking AI's work will fall fast enough to shrink jobs, or stay a lasting limit.",
     "tk": "Today, checking costs cut AI's edge sharply, and studies don't yet show job losses from it. The edge has grown with newer models, so the question is how fast, and whether firms cut staff or take on more work.",
     "kind": "prediction", "q": "crq5",
     "an": {"v": ["livelihood", "truth"], "vx": "Plan for the cost curve, not today's snapshot.",
            "a": [{"t": "Checking AI's work will keep getting cheaper"}],
            "f": [{"t": "Xu: occupations with more delegable work projected to grow less"},
                  {"t": "GDPval: retries raised GPT-5's cost edge to 1.63 times", "q": "crq8"}],
            "ch": "Checking costs staying high as models improve."}
    })
Q = {q["id"]: q for q in d["qs"]}
if "crq8" not in Q:
    d["qs"].append(
     {"checked": "2026-12", "id": "crq8", "kind": "facts",
      "q": "Does the cost of checking AI's work limit how much of a job it can take over?",
      "level": "leans", "says": "Leans yes, today",
      "basis": "Xu estimates less than half of the work done with AI can be delegated once checking costs are counted. In GDPval, expert review and redoing failed tasks cut GPT-5's cost edge from 474 times (model cost alone) to 1.18 times, or 1.63 times with reviewed retries.",
      "quality": "one working paper that builds checking cost into its measure, and one AI company's own study",
      "change": "Cheaper automated checks that keep error rates low on expert work.",
      "src": ["xu_verify26", "gdpval25"],
      "indep": ["xu_verify26"],
      "moves": {"cr2a1": "fits", "cr2a1a": "partly"}})
    for q in d["qs"]:
        if q["id"] == "crq5": q["moves"].setdefault("cr2a1a", "fits"); q["moves"].setdefault("cr2a1", "partly")
json.dump(d, open(P, "w"), indent=1, ensure_ascii=False); open(P, "a").write("\n")
json.dump(s, open(S, "w"), indent=1, ensure_ascii=False); open(S, "a").write("\n")
print("ok")
