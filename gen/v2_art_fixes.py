# Review fixes for art v2 (Haiku content review + blind verdict, Dec 13). Blind verdict agreed on all five.
# Applied 1, 3, 5-14, 16. Declined: 2 (lobbying isn't in the record; the quality line labels the surveys),
# 4 ("freelance" is Brookings, not the platform), 15 (a question on offsetting new work needs sources first; in leads).
import json
P = "data/threads/art.json"; d = json.load(open(P)); N = {n["id"]: n for n in d["nodes"]}; Q = {q["id"]: q for q in d["qs"]}
def rep(s, a, b):
    assert a in s, a; return s.replace(a, b)
q = Q["atq1"]
q["basis"] = rep(q["basis"], "It counts posts, not earnings.", "It counts posts, not earnings, and found the posts left in exposed fields tended to be harder and better paid.")
q["basis"] = rep(q["basis"], "said AI had already cost them work;", "said AI had already cost them work, and by Literary Hub's report 37% and 43% said their income had fallen;")
q = Q["atq3"]; q["q"] = "When photography arrived, did miniature painters lose that trade?"
q["says"] = "Leans yes; most later worked in other fields"
q["basis"] += " The Gilder Lehrman Institute puts US daguerreotype output at about three million in 1853."
q["src"].append("gilder_photo19")
q = Q["atq4"]; q["indep"] = ["ubc_art"]; q["quality"] = "one set of experiments, with a related 2024 study"
for k in ("atq5",):
    Q[k]["basis"] = rep(Q[k]["basis"], "about 19% below its counterfactual", "about 19% below where it would have been had it kept pace with less-exposed peers")
A = lambda k: N[k]["an"]
A("a1a1a")["f"][0]["t"] = "Young workers in exposed jobs: about 19% below less-exposed peers' pace"
A("a1a1a")["p"] = [{"t": "Fewer people may reach the high end"}]
A("a1")["p"] = [{"t": "New creative forms and work may appear"}]
A("a3a")["p"] = [{"t": "AI may reach programmers, analysts and most office work"}]
A("a3")["ch"] = "Evidence that losing work to a cheaper method causes lasting harm markets don't correct."
A("a1a")["a"][0]["t"] = "Losses fall across paid creative work, not only cheap jobs"
A("a1b")["v"] = ["livelihood", "fairness"]
A("a2a")["ch"] = "Random-label experiments showing no preference for human-made work."
for k in N:
    for part in ("a", "p", "f"):
        for x in N[k].get("an", {}).get(part, []): assert len(x["t"].split()) <= 15, (k, x["t"])
json.dump(d, open(P, "w"), indent=1, ensure_ascii=False); open(P, "a").write("\n")
