# Review fixes for safer v2 (Haiku content review + blind verdict, Dec 13).
# Applied 1-8, 10. Declined 9: node `q` goes only on end points by schema; qs.moves maps every move.
# Blind verdict: agreed on sfq1 (leans yes) and sfq3 (unknown). It called sfq2 settled no; kept leans: the
# "Waymo alone releases mileage" point rests on one Axios report.
import json
P = "data/threads/safer.json"; d = json.load(open(P)); N = {n["id"]: n for n in d["nodes"]}; Q = {q["id"]: q for q in d["qs"]}
def rep(s, a, b):
    assert a in s, a; return s.replace(a, b)
N["sf0"]["x"] = rep(N["sf0"]["x"], "82% fewer injury crashes than human drivers in the same cities.", "82% fewer injury crashes than human drivers in the same cities would be expected to have.")
q = Q["sfq1"]; q["indep"] = ["waymo_iihs"]
q["basis"] = rep(q["basis"], "reports 82% fewer injury crashes than expected for human drivers", "reports 82% fewer injury crashes than human drivers would be expected to have")
q["basis"] = rep(q["basis"], "and about 50 million Waymo miles,", "and about 50 million miles reported by Waymo itself,")
Q["sfq2"]["basis"] = rep(Q["sfq2"]["basis"], "Companies must file crash reports with federal regulators but aren't required", "Every company files the same federal crash reports; the gap is mileage, which they aren't required")
Q["sfq2"]["basis"] = rep(Q["sfq2"]["basis"], "to report driverless mileage, which turns", "to report and which turns")
Q["sfq3"]["basis"] = rep(Q["sfq3"]["basis"], "Other companies' safety hasn't been measured the same way.", "Other companies don't publish driverless mileage, so their crash rates can't be compared the same way.")
A = lambda k: N[k]["an"]
A("sf0")["f"][0]["t"] = "Waymo reports 82% fewer injury crashes than expected, across 271 million miles"
A("sf1a")["a"] = [{"t": "Waymo's mileage can be taken on trust"}]  # no hit: sf1 is its parent, not a reply below
A("sf1a")["vx"] = "A result an outside study reproduces deserves weight."
A("sf1")["ch"] = "Required, common reporting that lets outsiders check the company's figures."
A("sf1b")["f"][1]["t"] = "NHTSA wrote to companies about cars getting in first responders' way"
A("sf2a")["v"] = ["safety", "accountability"]
print(Q["sfq2"]["basis"])
for k in N:
    for part in ("a", "p", "f"):
        for x in N[k].get("an", {}).get(part, []): assert len(x["t"].split()) <= 15, (k, x["t"])
json.dump(d, open(P, "w"), indent=1, ensure_ascii=False); open(P, "a").write("\n"); print("ok")
