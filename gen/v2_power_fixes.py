# Review fixes for power v2 (Haiku content review + blind verdict, Dec 13).
# Applied 1-6, 7 (in part), 8, 10, and "earlier in 2026". Declined: 7's hit on k1 (a hit must name a reply below
# the move), 9 (a facts question on national-standard strength needs sources), 11 (`p` is in the schema).
# Blind verdict agreed on pwq1, 2, 4, 5, 6. It called pwq3 contested; after fix 2 the question asks only about
# the price of a given level of capability, where the study points one way, so it stays leans.
import json
P = "data/threads/power.json"; d = json.load(open(P)); N = {n["id"]: n for n in d["nodes"]}; Q = {q["id"]: q for q in d["qs"]}
def rep(s, a, b):
    assert a in s, a; return s.replace(a, b)
q = Q["pwq1"]
q["basis"] = rep(q["basis"], "up from $413 billion in 2025.", "up from $413 billion in 2025, a rise Statista links partly to higher chip prices.")
q["basis"] = rep(q["basis"], "nearly half the S&P 500's value early in 2026.", "nearly half the S&P 500's value earlier in 2026.")
q = Q["pwq3"]; q["q"] = "Is the price of a given level of AI capability falling?"; q["says"] = "Leans yes; running frontier models is getting pricier"
q["change"] = "The price of a given level of capability rising."
q = Q["pwq4"]; q["basis"] = rep(q["basis"], "Earlier, the Senate voted", "The Senate also voted"); q["moves"]["k1a"] = "partly"
q = Q["pwq6"]; q["basis"] = rep(q["basis"], "which raises the cost of reining them in.", "which, the reply argues, raises the cost of reining them in.")
q["moves"].pop("k0")
A = lambda k: N[k]["an"]
A("k1a")["a"] = [{"t": "Frontier costs keep the field to a few players"},
                 {"t": "Lobbying against state laws is a form of capture", "hit": "k1a1"}]
A("k1a1")["v"] = ["fairness", "progress"]
A("k2a")["a"].append({"t": "Reining these firms in becomes costlier as their stock gains grow"})
for k in N:
    for part in ("a", "p", "f"):
        for x in N[k].get("an", {}).get(part, []): assert len(x["t"].split()) <= 15, (k, x["t"])
json.dump(d, open(P, "w"), indent=1, ensure_ascii=False); open(P, "a").write("\n")
