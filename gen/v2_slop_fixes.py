# Review fixes for slop (one Haiku content review, one blind-verdict Haiku).
# Applied: sopq1 scoped to English-language articles; Similarweb counter-figure added to sopq5; sopq7 gets the 42%
#   fully-grounded figure, the Decoder caveat and the liver-test case (so sp2a2a1's link fits); sopq6 adds the ICLR
#   2025 stall finding; sp2a1 removed from the values question; sp2a1a value line and sp1a values tightened.
# Declined: rewording the other value lines (sp1, sp2a2a, sp3, sp3a state what the holder cares about).
# Blind disagreements followed: sopq6 leans to contested; sopq7 contested to leans no (both measures show many
#   answers not fully backed by their links).
import json
P = "data/threads/slop.json"; d = json.load(open(P)); N = {n["id"]: n for n in d["nodes"]}; Q = {q["id"]: q for q in d["qs"]}
def r(obj, key, old, new):
    assert old in obj[key], (key, old); obj[key] = obj[key].replace(old, new)
Q["sopq1"]["q"] = "Are about half of new English-language web articles now mostly AI-made?"
r(Q["sopq5"], "basis", "points the same way.", "points the same way. Against that, Similarweb found Google's organic traffic to the top 40,000 US sites fell only 2.5% in 2025.")
r(Q["sopq7"], "basis", "and about 4% conflicting.", "and about 4% conflicting, though only about 42% of overviews were fully grounded. The Times questions were picked because at least one AI model had failed them. In January 2026 Google pulled summaries for two liver-test searches after a Guardian investigation found they ignored age, sex and ethnicity.")
Q["sopq7"]["src"].append("tc_aio_health26")
Q["sopq7"].update(level="leans", says="Leans no: many answers aren't fully backed by their links")
r(Q["sopq6"], "basis", "but not when it was added alongside the original human data.", "and no decline in the tests run when it was added alongside the original human data. A 2025 ICLR study found, in a simplified setting, that a small share of AI-made data can stop larger training sets from improving.")
Q["sopq6"].update(level="contested", says="Contested; depends on how the data is mixed")
Q["sopq6"].pop("quality"); Q["sopq6"].pop("indep")
del Q["sopq8"]["moves"]["sp2a1"]
N["sp2a1a"]["an"]["vx"] = "Worries should match how models are really trained."
N["sp1a"]["an"]["v"] = ["truth", "autonomy"]
for k in N:
    for part in ("a", "p", "f"):
        for x in N[k].get("an", {}).get(part, []): assert len(x["t"].split()) <= 15, (k, x["t"])
json.dump(d, open(P, "w"), indent=1, ensure_ascii=False); open(P, "a").write("\n"); print("fixed")
