# Fixes from the Haiku content review of the accessibility v2 unit (Dec 13, 2026). The reviewer's own verdicts agreed
# (aq1 leans yes, aq2 leans no), though it saw the diff's levels first.
# Applied: 1 (fact reworded to what the Maryland body reports), 3, 5, 6. Left for a later run: 2, 4, 7, 8 (existing x and body
# wording on ac0, ac1, ac1a, ac2; see research/leads.md).
import json
P = "data/threads/accessibility.json"; d = json.load(open(P)); N = {n["id"]: n for n in d["nodes"]}; Q = {q["id"]: q for q in d["qs"]}
def rep(obj, key, old, new):
    assert old in obj[key], (key, old); obj[key] = obj[key].replace(old, new)
N["ac1a"]["an"]["f"][0]["t"] = "Users tried ways to shorten wordy answers and focus the AI"
Q["aq1"]["moves"]["ac0"] = "partly"
rep(Q["aq2"], "basis", "but 22% of answers were incorrect and 22% of follow-up responses contained invented details",
    "but 22.2% of follow-up questions got wrong answers and 22% of follow-up responses contained invented details")
Q["aq5"]["q"] = "Should cheaper AI help ever justify less human support for disabled people?"
for k in N:
    for part in ("a", "p", "f"):
        for x in N[k].get("an", {}).get(part, []): assert len(x["t"].split()) <= 15, (k, x["t"])
json.dump(d, open(P, "w"), indent=1, ensure_ascii=False); open(P, "a").write("\n"); print("ok")
