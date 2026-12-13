# Approach v2: verdicts and anatomies for tutor. Figures from the existing reviewed bodies.
import json
P = "data/threads/tutor.json"; d = json.load(open(P)); N = {n["id"]: n for n in d["nodes"]}
d["qs"] = [
 {"id": "tuq1", "kind": "facts", "q": "In trials so far, do AI tutors beat good existing alternatives?",
  "level": "leans", "says": "Leans no: they roughly match them",
  "basis": "In a two-year trial in 18 Tennessee middle schools, Khanmigo set to coach gave gains like practice on the same platform without AI. In a 10-week UK trial of 1,179 students, an Eedi and Google DeepMind tutor performed on a par with expert human tutors at correcting errors; Google's own report says broader maths gains were about the same as 10 weeks of standard remediation. An October 2026 IZA paper reports AI-supported programs lifting results in Ghana, Nigeria and Sierra Leone, with qualifications.",
  "quality": "a handful of recent trials, some run or reported by the developers",
  "change": "Large independent trials where AI tutors clearly outperform good existing teaching.",
  "src": ["nber_khanmigo26", "eedi_74_26", "learnlm_oct26", "iza_poorschools26"], "indep": ["nber_khanmigo26"],
  "moves": {"tu0": "partly"}, "checked": "2026-12"},
 {"id": "tuq2", "kind": "facts", "q": "How many US teens do most of their schoolwork with AI?",
  "level": "leans", "says": "About 1 in 10, in one survey",
  "basis": "A February 2026 Pew survey found about 54% of US teens use chatbots for schoolwork, and about 1 in 10 say they do all or most of it with AI's help. The survey doesn't show whether they use it to learn or to skip the work.",
  "quality": "one national survey; self-reported",
  "change": "Other surveys or usage data with very different shares.",
  "src": ["pew_teens"], "indep": ["pew_teens"], "moves": {"tu1": "fits", "tu0": "partly"}, "checked": "2026-12"},
 {"id": "tuq3", "kind": "facts", "q": "Does practicing with a plain chatbot hurt later performance without AI?",
  "level": "leans", "says": "Leans yes, in one trial",
  "basis": "In a randomized trial with nearly 1,000 students at one Turkish high school, those who practiced with a plain chatbot scored 17% below no-AI peers on a later exam without AI, though their practice results rose 48%. A 2025 MIT preprint found students who wrote with ChatGPT remembered less of their own work.",
  "quality": "one randomized trial at one school and a small preprint",
  "change": "Other trials finding no later harm from plain chatbot practice.",
  "src": ["bastani_pnas25", "iza_poorschools26", "mit_brain"], "indep": ["bastani_pnas25"],
  "moves": {"tu2": "fits", "tu2a": "partly"}, "checked": "2026-12"},
 {"id": "tuq4", "kind": "facts", "q": "Do tutors that give hints instead of answers avoid that harm?",
  "level": "leans", "says": "Leans yes, but without clear extra gains",
  "basis": "In the same trial, students given a hints-only version scored statistically the same as the no-AI group on the later exam. In Tennessee, Khanmigo set to coach gave small gains similar to practice without AI, and the typical student messaged it on only a third of practice days.",
  "quality": "two trials; neither shows hint-based tutors beating no-AI practice",
  "change": "Trials where hint-based tutors still leave students worse off without AI.",
  "src": ["bastani_pnas25", "nber_khanmigo26"], "indep": ["bastani_pnas25", "nber_khanmigo26"],
  "moves": {"tu1a": "fits", "tu2a": "fits", "tu2": "partly"}, "checked": "2026-12"},
 {"id": "tuq5", "kind": "prediction", "q": "Will students choose well-designed tutors over general chatbots?",
  "level": "unknown", "says": "Unknown",
  "basis": "Students can open a general chatbot instead of a tutor built to hold back answers, and in Tennessee the typical student used Khanmigo on only a third of practice days. No study on the map tracks which tools students pick when both are available.",
  "change": "Usage data showing students sticking with hint-based tutors.",
  "src": ["nber_khanmigo26"], "moves": {"tu1a": "partly", "tu1": "partly"}, "checked": "2026-12"},
]
N["tu1a"]["q"] = "tuq4"; N["tu2a"]["q"] = "tuq4"
def an(k, v, vx, a, f, ch, p=None):
    N[k]["an"] = {"v": v, "vx": vx, "a": a, "f": f, "ch": ch}
    if p: N[k]["an"]["p"] = p
an("tu0", ["access", "progress"], "Every student deserves patient, one-on-one help.",
   [{"t": "Students will use AI as a tutor, not a shortcut", "hit": "tu1"},
    {"t": "AI help builds learning rather than replacing effort", "hit": "tu2"}],
   [{"t": "Eedi's tutor was on a par with expert human tutors at correcting errors", "q": "tuq1"},
    {"t": "Khanmigo gave gains like practice without AI", "q": "tuq1"}],
   "Large trials finding AI tutors no better than existing practice.",
   p=[{"t": "Cheap AI tutoring can reach students who never had a tutor"}])
an("tu1", ["truth", "care for the vulnerable"], "Judge tools by how they're actually used.",
   [{"t": "Doing most schoolwork with AI means skipping the learning", "hit": "tu1a"}],
   [{"t": "About 1 in 10 teens do all or most schoolwork with AI's help", "q": "tuq2"}],
   "Evidence that heavy AI users learn as much as others.")
an("tu1a", ["progress", "autonomy"], "Fix the design rather than reject the tool.",
   [{"t": "Students will use the well-designed tools"}],
   [{"t": "Hints-only practice matched no-AI students on a later exam", "q": "tuq4"},
    {"t": "Typical students messaged Khanmigo on a third of practice days", "q": "tuq5"}],
   "Evidence that students mostly bypass tutors for general chatbots.",
   p=[{"t": "Better-designed tools can steer students toward learning"}])
an("tu2", ["care for the vulnerable", "human dignity"], "Real learning takes effort that shouldn't be skipped.",
   [{"t": "AI tools remove the useful kind of struggle", "hit": "tu2a"}],
   [{"t": "Plain-chatbot students scored 17% lower on a later exam without AI", "q": "tuq3"}],
   "Trials where AI practice leaves later unassisted results unharmed.")
an("tu2a", ["progress", "care for the vulnerable"], "Struggle should be useful, not hopeless.",
   [{"t": "Tutors can tell useful struggle from the hopeless kind"}],
   [{"t": "Hints-only students scored the same as no-AI students", "q": "tuq4"}],
   "Evidence that hint-based tutors still weaken unassisted performance.")
for k in N:
    for part in ("a", "p", "f"):
        for x in N[k].get("an", {}).get(part, []): assert len(x["t"].split()) <= 15, (k, x["t"])
json.dump(d, open(P, "w"), indent=1, ensure_ascii=False); open(P, "a").write("\n"); print("ok")
