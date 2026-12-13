# Review fixes for productivity v2 (Haiku content review + blind verdict, Dec 13).
# Applied 1, 2 (NBER out of indep: executives' self-reports), 3 (kept leans no; basis now gives both positive results),
# 4-10, 12-14. Declined: 11 (pd0's carry-over assumption is what pd1 challenges; keep it with its hit);
# BIS title (the paper's own title says "European firms").
# Blind verdict agreed on prq1-prq4. It said leans yes on prq5; kept unknown: the only evidence is one vendor's data,
# and a leans verdict needs an independent source.
import json
P = "data/threads/productivity.json"; d = json.load(open(P)); N = {n["id"]: n for n in d["nodes"]}; Q = {q["id"]: q for q in d["qs"]}
def rep(s, a, b):
    assert a in s, a; return s.replace(a, b)
q = Q["prq3"]
q["basis"] = rep(q["basis"], "firms said AI raised", "executives reported that AI raised")
q["basis"] = rep(q["basis"], "Statistics Canada found no significant link between AI adoption and productivity once firms' prior productivity and other investments were accounted for.",
  "Statistics Canada found adopters 16.8% more productive, 10.2% after accounting for prior productivity, and a gap that wasn't significant once other investments were included; it found no significant link to short-term productivity growth.")
q["indep"] = ["statcan_aiprod26", "bis_aiprod26"]
q["quality"] = "executive self-reports and firm data from 2025 to 2026; 78% of surveyed firms use AI, but the gains are recent"
Q["prq1"]["moves"].update({"pd0": "partly", "pd1": "fits"})
q = Q["prq4"]
q["basis"] = rep(q["basis"], "early statistics can understate gains while firms invest in reorganizing", "statistics can understate growth early, while firms invest in reorganizing, and overstate it later")
q["basis"] = rep(q["basis"], "and Statistics Canada and the BIS link gains to complementary investments.", "the BIS finds larger gains with complementary investments, and Statistics Canada says gains often take time to materialize.")
q = Q["prq5"]
q["basis"] = rep(q["basis"], "Faros AI's 2025 and 2026 reports find longer reviews and more bugs or incidents alongside more merged code at heavy AI users.",
  "Faros AI's 2025 report, and a 2026 follow-up known from a press summary, find longer reviews and more bugs or incidents alongside more merged code.")
q = Q["prq2"]
q["basis"] = rep(q["basis"], "METR's experienced developers were slowed in early 2025.", "METR's experienced developers were slowed in early 2025, though it had no novice group to compare.")
A = lambda k: N[k]["an"]
A("pd2a")["a"] = [{"t": "The pilot shortfall is an early dip, not a lasting ceiling"}]
A("pd2a")["p"] = [{"t": "Slow early results are consistent with later gains"}]
A("pd2")["f"][0]["t"] = "Executives report AI raised productivity growth 0.2% a year over three years"
A("pd2")["vx"] = "Judge AI by measured business results."
A("pd1")["f"][1]["t"] = "The most experienced support agents saw little change"
for k in N:
    for part in ("a", "p", "f"):
        for x in N[k].get("an", {}).get(part, []): assert len(x["t"].split()) <= 15, (k, x["t"])
json.dump(d, open(P, "w"), indent=1, ensure_ascii=False); open(P, "a").write("\n"); print("ok")
