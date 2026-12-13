# Review fixes for tutor v2 (Haiku content review + blind verdict, Dec 13). Blind verdict agreed on all five.
# Applied 3, 4, 5, 7, 8. Declined: 1 and 2 (Pew Feb 2026 and the 2025 MIT preprint are in the cited sources'
# titles); 6 (a hit must name a reply below the move, and tu1a and tu2a have none).
import json
P = "data/threads/tutor.json"; d = json.load(open(P)); N = {n["id"]: n for n in d["nodes"]}; Q = {q["id"]: q for q in d["qs"]}
def rep(s, a, b):
    assert a in s, a; return s.replace(a, b)
Q["tuq2"]["moves"]["tu1"] = "partly"
q = Q["tuq1"]
q["basis"] = rep(q["basis"], "an Eedi and Google DeepMind tutor performed on a par with expert human tutors at correcting errors;",
  "an Eedi and Google DeepMind tutor performed on a par with expert human tutors at correcting errors as they happened, in the developers' own study;")
q["basis"] = rep(q["basis"], "reports AI-supported programs lifting results in Ghana, Nigeria and Sierra Leone, with qualifications.",
  "reports that AI-supported programs can lift results on tests taken without AI, citing trials in Ghana, Nigeria and Sierra Leone, then qualifies that finding.")
Q["tuq4"]["basis"] = rep(Q["tuq4"]["basis"], ", and the typical student messaged it on only a third of practice days.", ".")
N["tu2"]["an"]["v"] = ["care for the vulnerable", "autonomy"]
json.dump(d, open(P, "w"), indent=1, ensure_ascii=False); open(P, "a").write("\n"); print("ok")
