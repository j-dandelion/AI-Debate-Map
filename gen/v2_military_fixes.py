# Fixes from the Haiku content review of the military v2 unit (Dec 13, 2026). The reviewer's own verdict on mq1 agreed (leans).
# Applied: 1 (x now says "Ukraine says"; flag keeps the ministry, which is the ukraine_mod source), 2, 3, 4, 5, 6 (dropped
# "autonomy", which reads as machine autonomy here), 8, and restored "about two years earlier" in mq2.
# Declined: 7 (the module price isn't used in any verdict or anatomy).
import json
P = "data/threads/military.json"; d = json.load(open(P)); N = {n["id"]: n for n in d["nodes"]}; Q = {q["id"]: q for q in d["qs"]}
def rep(obj, key, old, new):
    assert old in obj[key], (key, old); obj[key] = obj[key].replace(old, new)
rep(N["ml2"], "x", "Ukraine uses more than 70", "Ukraine says it uses more than 70")
N["ml2"]["flags"][0]["why"] = "The count is Ukraine's defense ministry's own claim about its own forces, with no outside count."
N["ml1"]["an"]["f"][0]["t"] = "Strike success is about 10-20% without autonomous navigation, 70-80% with it"
assert Q["mq1"]["moves"].pop("ml1a") == "partly"
assert Q["mq2"]["moves"].pop("ml0") == "partly"
a = N["ml0"]["an"]["a"][0]; assert a["t"].startswith("Autonomy removes"); a.pop("hit")
N["ml2"]["an"]["v"] = ["safety"]
rep(Q["mq3"], "basis", "and 76 states call for negotiations. But the treaty body works by consensus, and its November 2026 review conference only extended talks through 2028.",
    "and 76 states call for negotiations, per Human Rights Watch. But the treaty body works by consensus, and its November 2026 review conference only kept its expert group working through 2028, without opening negotiations.")
rep(Q["mq2"], "basis", "killed soldiers near Bakhmut;", "killed soldiers near Bakhmut about two years earlier;")
for k in N:
    for part in ("a", "p", "f"):
        for x in N[k].get("an", {}).get(part, []): assert len(x["t"].split()) <= 15, (k, x["t"])
json.dump(d, open(P, "w"), indent=1, ensure_ascii=False); open(P, "a").write("\n"); print("ok")
