# Fixes from the Haiku content review of the skills v2 unit (Dec 13, 2026). Blind verdicts agreed on all four (sq1, sq2, sq5 leans; sq4 contested).
# Applied: 1, 3, 4 (s1b flagged narrow, same standard as s1a and s1a1), 5, 6, 7, 9, 10, 11.
# Declined: 2 (the PNAS paper says the tutors were GPT-4 based; the excerpt file cut that line);
# 8 (NBER authors Oreopoulos and Low are university economists, not Khan Academy staff).
import json
P = "data/threads/skills.json"; d = json.load(open(P)); N = {n["id"]: n for n in d["nodes"]}; Q = {q["id"]: q for q in d["qs"]}
def rep(obj, key, old, new):
    assert old in obj[key], (key, old); obj[key] = obj[key].replace(old, new)
rep(Q["sq1"], "basis", "A trial with 120 undergraduates found a similar pattern on a surprise test 45 days later.",
    "A trial with 120 undergraduates, tested by surprise 45 days later, reported that AI help may ease early learning yet weaken the effort lasting learning needs.")
N["s1"]["an"]["f"][0]["t"] = "A 2000 meta-analysis of 53 studies found calculators improved school math problem solving"
N["s1b"]["flags"] = [{"f": "narrow", "why": "The 2020 study had 50 drivers, and only 13 were retested three years later, which the move says."}]
rep(Q["sq5"], "basis", "flagged 61% of 91 essays", "flagged on average 61% of 91 essays")
rep(Q["sq5"], "quality", "on detectors that have since changed", "on detectors tested in 2023")
rep(Q["sq2"], "basis", "and most students used it lightly.", "and the typical student messaged it on only a third of practice days.")
assert Q["sq1"]["moves"]["s1a"] == "fits"; Q["sq1"]["moves"]["s1a"] = "partly"
rep(d, "balance", "but the evidence verdicts above say the main worry is real: answer-giving chatbots left students worse off once removed, and coaching designs avoided the loss without beating teaching without AI.",
    "while the evidence verdicts above lean toward the worry about answer-giving chatbots, and coaching designs avoided the loss without showing a gain.")
a = N["s1a"]["an"]["a"][1]; assert a["t"] == "Effects seen in one session last"; a["t"] = "The harm is the same however people use AI"
for k in N:
    for part in ("a", "p", "f"):
        for x in N[k].get("an", {}).get(part, []): assert len(x["t"].split()) <= 15, (k, x["t"])
json.dump(d, open(P, "w"), indent=1, ensure_ascii=False); open(P, "a").write("\n"); print("ok")
