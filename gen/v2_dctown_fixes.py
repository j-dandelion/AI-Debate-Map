# Review fixes for dctown v2 (Haiku content review + blind verdict, Dec 13). Blind verdict agreed on all three.
# Applied 2-5, 7-9; for 1, reworded dc1's assumption instead of retitling dc1a. Declined 6: Loudoun's forecast that
# revenue will level off cuts against the county's own interest, so it isn't self-graded.
import json
P = "data/threads/dctown.json"; d = json.load(open(P)); N = {n["id"]: n for n in d["nodes"]}; Q = {q["id"]: q for q in d["qs"]}
def rep(s, a, b):
    assert a in s, a; return s.replace(a, b)
Q["dcq2"]["moves"]["dc1a"] = "partly"
Q["dcq3"]["basis"] += " Virginia's legislative watchdog estimates data centers support 74,000 jobs statewide, an estimate for the whole state."
Q["dcq4"]["moves"]["dc1"] = "partly"
Q["dcq1"]["basis"] = rep(Q["dcq1"]["basis"], "Data Center Watch counted", "Data Center Watch, a project of the firm 10a Labs, tracks actions rather than opinion; it counted")
A = lambda k: N[k]["an"]
A("dc1")["a"][0]["t"] = "Little of the revenue is given back in tax breaks"
A("dc1")["vx"] = "Lower property taxes serve residents."
A("dc1")["ch"] = "Figures showing tax breaks cost more than the revenue they bring."
A("dc2")["a"][0]["t"] = "Direct job counts are a fair test of local benefit"
for k in N:
    for part in ("a", "p", "f"):
        for x in N[k].get("an", {}).get(part, []): assert len(x["t"].split()) <= 15, (k, x["t"])
json.dump(d, open(P, "w"), indent=1, ensure_ascii=False); open(P, "a").write("\n")
