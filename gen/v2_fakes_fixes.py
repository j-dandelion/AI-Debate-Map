# Fixes from the Haiku content review and blind verdicts of the fakes v2 unit (Dec 13, 2026).
# Blind verdicts agreed on fq1, fq3, fq6 (leans). fq2: blind said unknown (no study measures effects on votes) -> lowered from
# leans no to unknown. fq4: blind said contested because of the small German video study; kept "leans yes for written reports,
# mostly not for video", since the question's main evidence is five pre-planned experiments with 15,000 people.
# Applied: 1 (via the fq2 change), 3, 4, 7, 9, and the note on d3's fact wording.
# Declined: 2 (the 78-deepfake review is the fakes78 source, cited on d1); 5 and 10 (d1c rests on the 15,000-person study and
# d2a2 on 483 million estimated downloads, unlike d1b1's single race); 6 (a hit must be a reply below the move; d2a1 is above);
# 8 (deepfakes_demand is d2a1's cited source).
import json
P = "data/threads/fakes.json"; d = json.load(open(P)); N = {n["id"]: n for n in d["nodes"]}; Q = {q["id"]: q for q in d["qs"]}
def rep(obj, key, old, new):
    assert old in obj[key], (key, old); obj[key] = obj[key].replace(old, new)
q = Q["fq2"]; q["level"] = "unknown"; q["says"] = "Unknown; no measured effect found"; q.pop("indep")
rep(q, "basis", "and NPR reported they didn't sway voters in a memorable way; one of the most deepfaked candidates won. Effects on close races are hard to measure.",
    "and NPR reported they didn't move the needle in a memorable way; one of the most deepfaked candidates won. No study on the map measures their effect on votes.")
Q["fq1"]["says"] = "Leans yes, on reported cases"
rep(Q["fq1"], "basis", "its first such count. Both count only reported cases.", "its first such count, so it can't show a trend yet. Both count only reported cases.")
N["d1a"]["flags"][0]["why"] = "It cites about $3.7 billion; Surfshark's November 2026 update put losses since 2020 at $3.91 billion."
a = N["d2a"]["an"]["a"][0]; assert a["t"].startswith("Most major labs"); a["hit"] = "d2a2"
rep(Q["fq4"], "basis", "A smaller 2026 German experiment found a deepfake claim helped against video too.",
    "A smaller 2026 German experiment, with no silent group, found leadership ratings rose after a deepfake denial of a video, compared with an apology.")
N["d3"]["an"]["f"][0]["t"] = "Given curated fact-checks, the best setup's score rose from 0.27 to 0.90"
for k in N:
    for part in ("a", "p", "f"):
        for x in N[k].get("an", {}).get(part, []): assert len(x["t"].split()) <= 15, (k, x["t"])
json.dump(d, open(P, "w"), indent=1, ensure_ascii=False); open(P, "a").write("\n"); print("ok")
