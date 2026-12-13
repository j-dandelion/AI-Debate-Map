# Accessibility text fixes flagged by the Dec 13 v2 review, checked against fetched excerpts
# (research/notes/accessibility-excerpts-2026-12-13.md).
import json
P = "data/threads/accessibility.json"; d = json.load(open(P)); N = {n["id"]: n for n in d["nodes"]}
def rep(s, a, b):
    assert a in s, a; return s.replace(a, b)
# ac0: the 22% figures are one number (false information in answers to follow-up questions), not two.
b = N["ac0"]["body"]
b[2] = rep(b[2], "In the Cornell study, 22% of answers were incorrect, and 22% of follow-up responses contained invented details;",
                 "In the Cornell study, 22.2% of the AI's answers to follow-up questions contained false information, and it declined to answer 10.8%;")
# ac1: no finding on misjudging age or gender was found in its source; use what the Be My AI study reports.
n = N["ac1"]
n["x"] = "Users report the AI sometimes adds details that aren't there and gives broad descriptions that miss what they need."
n["body"][1] = "The reply says it still gets things wrong. In a study of 14 visually impaired Be My AI users, participants reported it adding nonexistent details to scenes, such as an object said to be behind one participant. They also found it often gave broad descriptions without focusing on what they wanted, such as describing a 'wall with door' instead of reading an office number."
# ac1a: the "call a human" point is in the Be My AI study; cite it.
n = N["ac1a"]
n["body"][1] += " In the earlier Be My AI study of 14 users, participants checked suspected errors by consulting a human assistant or their own knowledge, and called human volunteers when the AI didn't serve their goal."
if "bemyai" not in n["src"]: n["src"].append("bemyai")
# ac2: the source is a 42-person survey about sign-language technology, not disability advocates in general.
n = N["ac2"]
n["x"] = rep(n["x"], "Disability advocates worry that cheap AI will be used to cut human support workers, interpreters and caregivers.",
                     "In one small survey, some deaf and hard-of-hearing people worried sign-language AI will replace interpreters.")
for k in ("ac1", "ac2"): assert "age or gender" not in n["x"]
json.dump(d, open(P, "w"), indent=1, ensure_ascii=False); open(P, "a").write("\n"); print("ok")
