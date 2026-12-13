# Fixes from the Haiku content review and blind verdicts of the privacy v2 unit (Dec 13, 2026).
# Blind verdicts: pq2 unknown (no data on AI settings) -> lowered from leans. pq1 leans -> reworded the question to ask what the
# published policies allow, which the policies themselves settle. pq3 leans -> kept settled: one court order is enough to show
# courts can do this.
# Applied: 1, 2 (as self-graded), 6, 7, 8, 9. Left for a later run: 3 (p1a's strong rating, now that pq2 is unknown) and
# 4-5 (body wording on defaults and on policies versus conduct).
import json
P = "data/threads/privacy.json"; d = json.load(open(P)); N = {n["id"]: n for n in d["nodes"]}; Q = {q["id"]: q for q in d["qs"]}
def rep(obj, key, old, new):
    assert old in obj[key], (key, old); obj[key] = obj[key].replace(old, new)
Q["pq1"]["q"] = "Do major AI chat services' policies let them keep and reuse people's chats?"
q = Q["pq2"]; q["level"] = "unknown"; q["says"] = "Unknown for AI settings"; q.pop("indep")
rep(q, "basis", "No source on the map", "That suggests defaults matter, but no source on the map")
N["p2"]["flags"] = [{"f": "narrow", "why": "Its precedent covers social media only; the FTC report doesn't cover search or AI chats."}]
N["p2a1"]["flags"] = [{"f": "self-graded", "why": "Its evidence is each company's own account of its settings, which the move says, with no independent check."}]
rep(Q["pq1"], "basis", "with no opt-out.", "with no opt-out; this verdict doesn't confirm that change took effect.")
rep(Q["pq1"], "basis", "for five years.", "for five years, and from the rest for 30 days.")
Q["pq5"]["q"] = "Should an opt-out count as consent?"
N["p2"]["an"]["f"][0]["t"] = "An FTC report found people had little or no way to opt out"
for k in N:
    for part in ("a", "p", "f"):
        for x in N[k].get("an", {}).get(part, []): assert len(x["t"].split()) <= 15, (k, x["t"])
json.dump(d, open(P, "w"), indent=1, ensure_ascii=False); open(P, "a").write("\n"); print("ok")
