# Review fixes for wealth (one Haiku content review, one blind-verdict Haiku).
# Applied: first-person line removed from wr4 body (group-effort rule); wr1b retitled and x reworded to what its
#   source shows (new jobs, not wages); wr1a x drops the unsourced "funds hold the biggest AI companies";
#   "mostly through funds" to "much of it through funds"; Microsoft's widening claim marked as unchecked (wlq9, wr5);
#   mobile-phone history marked as the defender's analogy (wlq10); Kenya split described by the median, with no
#   average gain (wlq4, wr2a); wr4b assumption changed to the free-market objection; uncited Alaska line dropped.
# Declined: "about four months" to "a few months" (epoch_open's own title says about four months).
# Blind disagreement followed: wlq4 contested to leans yes, scoped to support and consulting tasks.
import json
P = "data/threads/wealth.json"; d = json.load(open(P)); N = {n["id"]: n for n in d["nodes"]}; Q = {q["id"]: q for q in d["qs"]}
def r(obj, key, old, new):
    assert old in obj[key], (key, old); obj[key] = obj[key].replace(old, new)
b = N["wr4"]["body"]; i = [j for j, p in enumerate(b) if "my presentation" in p]; assert len(i) == 1
b[i[0]] = b[i[0]].replace(" a sovereign wealth fund to spread AI-derived wealth, so take my presentation of that point with that in mind.", " a sovereign wealth fund to spread AI-derived wealth. Anthropic is itself an AI company.")
assert "my presentation" not in b[i[0]]
N["wr1b"]["t"] = "We've heard this before, and new jobs kept appearing"
r(N["wr1b"], "x", "Over the long run, wages rose with productivity, and most work today is in jobs that didn't exist in 1940.", "Over the long run, roughly 60% of today's jobs didn't exist as occupations in 1940.")
r(N["wr1a"], "x", "62% of Americans own stock, mostly through retirement accounts and index funds, and those funds hold the biggest AI companies.", "62% of Americans own stock, much of it through retirement accounts and funds.")
N["wr1a"]["an"]["f"][0]["t"] = "62% of US adults own stock, much of it through funds"
r(Q["wlq9"], "basis", "and says the gap widened each period.", "and says the gap keeps widening, though its article gives no earlier figures to check that.")
r(N["wr5"], "x", "and the gap has widened each period.", "and Microsoft says the gap keeps widening.")
r(Q["wlq10"], "basis", "Mobile phones and mobile money spread across poorer regions faster than landlines or bank branches. Whether AI follows depends on costs, connections and skills no source on the map measures.",
  "The defender's analogy is that mobile phones and mobile money spread across poorer regions faster than landlines or bank branches; no cited source checks that history. Microsoft's report notes infrastructure, connectivity and skills barriers.")
r(Q["wlq4"], "basis", "an AI mentor helped strong performers by about 15% while weaker ones did about 8% worse.", "an AI mentor helped those who started above the median by about 15%, while those below lost about 8%, with no average gain.")
Q["wlq4"].update(level="leans", says="Leans yes in support and consulting tasks, not everywhere")
N["wr2a"]["an"]["f"][0]["t"] = "Kenyan trial: above-median entrepreneurs gained about 15%, those below lost about 8%"
N["wr4b"]["an"]["a"] = [{"t": "Taxes on AI would slow the gains they aim to share"}]
N["wr4"]["an"]["f"] = [f for f in N["wr4"]["an"]["f"] if "Alaska" not in f["t"]]
for k in N:
    for part in ("a", "p", "f"):
        for x in N[k].get("an", {}).get(part, []): assert len(x["t"].split()) <= 15, (k, x["t"])
json.dump(d, open(P, "w"), indent=1, ensure_ascii=False); open(P, "a").write("\n"); print("fixed")
