# Approach v2: verdicts, anatomies and flags for skills. Sources re-read Dec 13, 2026: PNAS (Bastani et al.), Stanford HAI
# (detectors); other figures from the existing reviewed bodies.
import json
P = "data/threads/skills.json"; d = json.load(open(P)); N = {n["id"]: n for n in d["nodes"]}
d["qs"] = [
 {"id": "sq1", "kind": "facts", "q": "Does practicing with an answer-giving chatbot leave students worse off once it's taken away?",
  "level": "leans", "says": "Leans yes",
  "basis": "In a randomized trial with nearly 1,000 Turkish high school students, published in PNAS in 2025, those who practiced math with a plain GPT-4 chat scored 17% lower on a later exam without AI than students who used books and notes; most of them used it to get answers. A trial with 120 undergraduates found a similar pattern on a surprise test 45 days later.",
  "quality": "one large field trial in one school and subject, plus smaller studies; outcomes are short-term tests",
  "change": "Trials finding no drop in unaided performance after open chatbot use, in other subjects and schools.",
  "src": ["bastani_pnas25", "crutch_rct"], "indep": ["bastani_pnas25"],
  "moves": {"s0": "fits", "s0b": "fits", "s1": "partly", "s1a": "fits"}, "checked": "2026-12"},
 {"id": "sq2", "kind": "facts", "q": "Do tutors built to give hints instead of answers avoid that loss?",
  "level": "leans", "says": "Leans yes, but without a gain",
  "basis": "In the same PNAS trial, students using a hint-only tutor scored the same as the no-AI group on the later exam: the loss was gone, but there was no gain. A two-year trial in Tennessee middle schools found Khan Academy's coaching tutor gave small gains similar to practice without AI, and most students used it lightly.",
  "quality": "two trials, one a working paper; neither finds the coaching design beats teaching without AI",
  "change": "Trials finding coaching tutors also cause losses, or clear gains over teaching without AI.",
  "src": ["bastani_pnas25", "nber_khanmigo26"], "indep": ["bastani_pnas25", "nber_khanmigo26"],
  "moves": {"s0b": "fits", "s1a1": "partly"}, "checked": "2026-12"},
 {"id": "sq3", "kind": "prediction", "q": "Will students mostly use AI tools built to coach rather than answer?",
  "level": "unknown", "says": "Unknown",
  "basis": "In the Tennessee trial, the typical student messaged the coaching tutor on only a third of practice days. In Pew's 2025 survey, one in ten US teens said they do all or most of their schoolwork with chatbots' help. No study on the map tracks which kinds of tools students choose outside class.",
  "change": "Data on which AI tools students use for schoolwork, and how.",
  "src": ["nber_khanmigo26", "pew_teens"], "moves": {"s0b": "partly", "s2": "partly"}, "checked": "2026-12"},
 {"id": "sq4", "kind": "facts", "q": "Does relying on GPS weaken people's spatial memory?",
  "level": "contested", "says": "Contested",
  "basis": "A 2020 Montreal study of 50 drivers linked more GPS use to worse spatial memory, with a steeper decline over three years in the 13 retested. 2024 studies found heavier GPS dependence went with worse scores on an objective navigation test. A 2025 study of 895 older drivers found no difference on objective cognitive tests, and a small 2026 study found a link only for people who navigate by map. All are correlations.",
  "quality": "small or correlational studies with different measures",
  "change": "A larger long-term study that measures navigation skill before and after people take up GPS.",
  "src": ["gps_spatial20", "topete_gps24", "plos_gps25", "cosit_gps26"], "indep": ["gps_spatial20", "plos_gps25"],
  "moves": {"s1": "partly", "s1b": "fits", "s1b1": "fits"}, "checked": "2026-12"},
 {"id": "sq5", "kind": "facts", "q": "Do AI-writing detectors wrongly flag some groups of students?",
  "level": "leans", "says": "Leans yes, in tests from 2023",
  "basis": "A Stanford study found seven detectors flagged 61% of 91 essays by non-native English speakers as AI-written, while being near-perfect on essays by US eighth-graders; 97% were flagged by at least one detector. The study tested detectors available in 2023.",
  "quality": "one study with a small essay set, on detectors that have since changed",
  "change": "Independent tests of current detectors showing low false-flag rates for non-native writers.",
  "src": ["detectors"], "indep": ["detectors"], "moves": {"s2": "partly", "s2a2": "fits"}, "checked": "2026-12"},
 {"id": "sq6", "kind": "values", "q": "Is a skill lost to a tool a real loss, or a fair trade?",
  "level": "values", "says": "Values question", "moves": {"s0": "fits", "s1": "fits", "s1b": "fits", "s1b1": "fits"}},
 {"id": "sq7", "kind": "values", "q": "Should teachers and students be held to the same rules on AI?",
  "level": "values", "says": "Values question", "moves": {"s2a1": "fits", "s2a1a": "fits"}},
]
N["s0b"]["q"] = "sq3"
d["balance"] = "The favorable side has the last word in three branches, but the evidence verdicts above say the main worry is real: answer-giving chatbots left students worse off once removed, and coaching designs avoided the loss without beating teaching without AI. The detector branch ends on the critics' side and follows its verdict."
N["s2a2"]["q"] = "sq5"
def an(k, v, vx, a, f, ch, p=None):
    N[k]["an"] = {"v": v, "vx": vx, "a": a, "f": f, "ch": ch}
    if p: N[k]["an"]["p"] = p
an("s0", ["autonomy", "progress"], "People should keep the ability to think for themselves.",
   [{"t": "Skills that aren't practiced fade", "shared": True}, {"t": "Writing and problem-solving are skills worth keeping", "hit": "s1"}],
   [{"t": "Plain-chatbot students scored 17% lower once AI was removed", "q": "sq1"}],
   "Long-term studies showing heavy AI users think as well without it as others.")
an("s0b", ["progress", "access"], "Tools can be built to support learning instead of replacing it.",
   [{"t": "Design decides whether a tool helps or harms learning"}, {"t": "Students will use the coaching tools when offered"}],
   [{"t": "Hint-only students matched the no-AI group on the later exam", "q": "sq2"}],
   "Evidence that students mostly bypass coaching tools for answer-giving ones.")
an("s1", ["progress", "autonomy"], "Handing work to tools frees attention for other things.",
   [{"t": "Offloading writing is like offloading arithmetic", "hit": "s1a"}, {"t": "Calculators and GPS left the skills they replaced intact", "hit": "s1b"}],
   [{"t": "A 2000 meta-analysis of 53 studies found calculators helped school math"}],
   "Evidence that AI offloading costs more than calculators did.")
N["s1"]["flags"] = [{"f": "overstated", "why": "The cited research covers calculators in school math; the GPS evidence is mixed, as the replies show."}]
an("s1a", ["truth", "autonomy"], "Working out what you think is part of thinking.",
   [{"t": "Writing is how people figure out what they think"}, {"t": "Effects seen in one session last", "hit": "s1a1"}],
   [{"t": "ChatGPT users showed the weakest engagement in a 54-person preprint"}],
   "Larger studies showing no lasting effect of AI writing help on recall or reasoning.")
N["s1a"]["flags"] = [{"f": "narrow", "why": "Its main study had 54 participants and was a preprint, which the move says."}]
an("s1a1", ["autonomy", "progress"], "How people use a tool matters more than whether they use it.",
   [{"t": "People will write first and use AI to revise", "hit": "s2"}],
   [{"t": "Write-first participants showed strong engagement in the same study"}],
   "Evidence that write-first use doesn't protect recall or reasoning.")
N["s1a1"]["flags"] = [{"f": "narrow", "why": "The write-first comparison rests on the 18 people who returned for the fourth session."}]
an("s1b", ["autonomy"], "A tool that wears down a skill deserves caution.",
   [{"t": "The GPS finding generalizes beyond one small sample", "hit": "s1b1"}],
   [{"t": "More GPS use went with a steeper memory decline in 13 retested", "q": "sq4"}],
   "A larger study finding no link between GPS use and spatial memory.")
an("s1b1", ["autonomy", "access"], "Losing a skill you no longer need can be a fair trade.",
   [{"t": "Driving more is a benefit that offsets weaker navigation"}],
   [{"t": "895 older drivers using GPS more did no worse on objective tests", "q": "sq4"}],
   "Long-term studies showing GPS users lose navigation skill they later need.")
an("s2", ["fairness", "truth"], "Grades should reflect what students actually know.",
   [{"t": "Teens' reports of cheating reflect real behavior"}, {"t": "Current testing can't adapt fast enough", "hit": "s2a"}],
   [{"t": "One in ten US teens do all or most schoolwork with chatbot help", "q": "sq3"},
    {"t": "59% of teens say AI cheating is regular at their school"}],
   "Evidence that AI use for schoolwork is mostly light help.")
an("s2a", ["fairness", "progress"], "Assessment should fit the world students live in.",
   [{"t": "Schools have time and staff for oral and in-class tests"}],
   [{"t": "Oral exams and in-class writing take more teacher time"}],
   "Evidence that redesigned tests don't measure learning better.")
an("s2a1", ["fairness", "accountability"], "Rules should apply to the adults who make them.",
   [{"t": "Teachers' and students' uses are comparable", "hit": "s2a1a"}],
   [{"t": "59% of K-12 educators used AI in 2025-26"}, {"t": "18% of teachers had any formal AI guidance in early 2026"}],
   "Evidence that students accept different rules for teachers.")
an("s2a1a", ["truth", "progress"], "Learning a skill and using it are different jobs.",
   [{"t": "Students learn less when AI does the work", "shared": True}],
   [{"t": "75% of teachers said they never used AI to grade, in 2025"}],
   "Evidence that teachers' AI use reaches students, as in grading, in ways that matter.")
an("s2a2", ["fairness", "care for the vulnerable"], "No student should be accused on an unreliable score.",
   [{"t": "Schools rely on detector scores to accuse students"}],
   [{"t": "Detectors flagged 61% of non-native speakers' essays as AI-written", "q": "sq5"}],
   "Tests of current detectors showing low false-flag rates for all groups.")
N["s2a2"]["flags"] = [{"f": "outdated", "why": "The study tested detectors available in 2023."}]
for k in N:
    for part in ("a", "p", "f"):
        for x in N[k].get("an", {}).get(part, []): assert len(x["t"].split()) <= 15, (k, x["t"])
json.dump(d, open(P, "w"), indent=1, ensure_ascii=False); open(P, "a").write("\n"); print("ok")
