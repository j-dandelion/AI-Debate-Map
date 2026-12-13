# Fixes from the Haiku content review and blind verdict of the labor v2 unit (Dec 13, 2026).
# Blind verdict on lq1 said leans yes (companies dispute the accounts; court case still running) -> lowered from settled.
# Applied: 1, 2, 3, 4, 6, 7, 8, and notes dropping l2's hit on l2a and l1 from lq2.
# Declined: 5 (l1a lists affordability as an assumption to test; it doesn't state it as fact).
import json
P = "data/threads/labor.json"; d = json.load(open(P)); N = {n["id"]: n for n in d["nodes"]}; Q = {q["id"]: q for q in d["qs"]}
def rep(obj, key, old, new):
    assert old in obj[key], (key, old); obj[key] = obj[key].replace(old, new)
q = Q["lq1"]; q["level"] = "leans"; q["says"] = "Leans yes, in documented cases"
rep(q, "basis", "and a Kenyan court ruled for 187 former moderators in a procedural step of their case.",
    "and a Kenyan court ruled in favor of 187 former Facebook moderators in their labor case against Meta and Sama, ordering a Meta executive to face cross-examination.")
rep(q, "basis", "Companies dispute parts of these accounts.",
    "Sama disputes parts of these accounts: it says take-home pay was $1.46 to $3.74 after taxes. Meta says it didn't hire or fire the moderators.")
rep(Q["lq2"], "basis", "one workers' association of about 1,100 members in Kenya", "one workers' association in Kenya, with about 1,100 workers signed up by June 2026")
Q["lq2"]["moves"].pop("l1")
rep(Q["lq3"], "basis", "Reporting says many young Kenyans seek these jobs amid high unemployment, but no source",
    "The reply on the map says many young people seek these jobs because unemployment is high, but no source")
N["l0"]["an"]["f"][0]["t"] = "Kenyan workers' take-home pay was about $1.32 to $2 an hour, per TIME"
N["l0"]["an"]["a"][0].pop("hit")
N["l2a"]["flags"][0]["why"] = "It states that fair pay would cost AI companies little; no figure on the map supports it."
N["l2"]["an"]["a"][0].pop("hit")
N["l1"]["an"]["f"][0]["t"] = "Many young people seek these jobs because unemployment is high"
for k in N:
    for part in ("a", "p", "f"):
        for x in N[k].get("an", {}).get(part, []): assert len(x["t"].split()) <= 15, (k, x["t"])
json.dump(d, open(P, "w"), indent=1, ensure_ascii=False); open(P, "a").write("\n"); print("ok")
