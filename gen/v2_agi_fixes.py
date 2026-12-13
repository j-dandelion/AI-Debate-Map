# Review fixes for agi v2 (Haiku content review + blind verdict, Dec 13).
# Applied 1-4, 6, 7, 9, 10, and 8 for ag2 (it cites OpenAI's own claim about its own goal). Declined: 5 (node `q`
# goes only on end points), 8 for ag2a (METR isn't a party to its own figures; its ties are already stated),
# 11 and 12 (`p` holds a move's predictions, and ag1 and ag2 make none; an f item may stand without a question).
# Blind verdict agreed on agq1-agq3. It called agq4 contested; kept unknown: the dates are forecasts with no track
# record (agq3), not good evidence pointing both ways.
import json
P = "data/threads/agi.json"; d = json.load(open(P)); N = {n["id"]: n for n in d["nodes"]}; Q = {q["id"]: q for q in d["qs"]}
def rep(s, a, b):
    assert a in s, a; return s.replace(a, b)
q = Q["agq1"]; q["indep"] = ["iasr_ip"]
q["basis"] += " METR notes few of its tasks remain beyond the newest models, and OpenAI had to approve its June 2026 post on an OpenAI model."
q["src"].append("metr_sol")
Q["agq4"]["basis"] = rep(Q["agq4"]["basis"], "capability trends are mostly measured on software tasks", "METR's trend measure covers mostly software tasks")
Q["agq2"]["basis"] = rep(Q["agq2"]["basis"], " A 2023 survey of AI researchers put 50% on high-level machine intelligence by 2047, 13 years earlier than in 2022.", "")
Q["agq3"]["moves"]["ag1a"] = "fits"
Q["agq5"]["moves"].pop("ag2")
N["ag2"]["flags"] = [{"f": "self-graded", "why": "That OpenAI reached its research-intern goal comes from OpenAI's own measurements."}]
A = lambda k: N[k]["an"]
A("ag2a")["a"][0]["t"] = "Outside evaluators count, though not wholly separate from the labs"
A("ag1a")["p"] = [{"t": "Timelines are uncertain but not necessarily distant"}]
A("ag1a")["f"][1].pop("q")
for k in N:
    for part in ("a", "p", "f"):
        for x in N[k].get("an", {}).get(part, []): assert len(x["t"].split()) <= 15, (k, x["t"])
json.dump(d, open(P, "w"), indent=1, ensure_ascii=False); open(P, "a").write("\n")
