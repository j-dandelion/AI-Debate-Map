# Review fixes for bubble (one Haiku content review, one blind-verdict Haiku).
# Applied: MIT figure scoped to returns (bbq1); Nvidia named as a supplier and its figure as its own (bbq2, bb1a);
#   bbq8 to unknown (review and blind agree: one before-and-after figure, cause not shown); bbq10 asks about tech
#   investment, as the estimate does; bb1a1 assumption reworded; H100 fact gets scope and dates; six-year depreciation
#   linked to bbq5 with gpu_depr in its basis; fiber fact no longer points at a prediction; bbq7 bond wording narrowed.
# Declined: bbq2 to unknown (blind said leans yes; bubble_tnw is an independent outlet on how the spenders pay).
#   Adding "AI revenue rising fast" to bbq1 (no source on the map gives a revenue total).
# Blind disagreement kept: bbq10 blind said unknown because the file didn't name the source; the source is ING Think
#   (Aug 2026), an independent bank estimate, so it stays leans with "by one estimate".
import json
P = "data/threads/bubble.json"; d = json.load(open(P)); N = {n["id"]: n for n in d["nodes"]}; Q = {q["id"]: q for q in d["qs"]}
def r(obj, key, old, new):
    assert old in obj[key], (key, old); obj[key] = obj[key].replace(old, new)
r(Q["bbq1"], "basis", "MIT researchers found 95% of company AI pilots had no measurable effect on profits.",
  "A separate MIT study found 95% of company AI pilots had no measurable effect on profits, which bears on returns more than on the revenue total. The map has no measured AI revenue total to set against spending.")
r(Q["bbq2"], "basis", "Nvidia reported more than $120 billion in net income for fiscal 2026.",
  "Nvidia, a chip supplier rather than a data-center builder, reported more than $120 billion in net income for fiscal 2026 in its own results.")
Q["bbq8"].update(level="unknown", says="Unknown; one state, one before-and-after figure")
r(Q["bbq8"], "basis", "to 13.", "to 13. That is one before-and-after figure from one state; it doesn't show the tariff alone caused the fall.")
Q["bbq8"].pop("quality", None); Q["bbq8"].pop("indep", None)
Q["bbq10"]["q"] = "Is tech investment a large share of US economic growth?"
r(Q["bbq10"], "basis", "in 2026, with the biggest cloud companies set to spend about $800 billion.", "in 2026. It covers tech investment, not AI alone.")
r(Q["bbq5"], "basis", "This is during a boom", "Hyperscalers spread chip costs over about six years in their accounts. This is during a boom")
r(Q["bbq7"], "basis", "Most bonds are investment-grade, but", "The big spenders mostly carry A to AA credit ratings, but")
N["bb1a1"]["an"]["a"][0]["t"] = "Past railway and fiber booms are a fair guide to AI"
f = N["bb3a1a"]["an"]["f"][0]; assert f["t"].startswith("H100"); f["t"] = "H100 rent at smaller clouds: $2.00 to $2.88 an hour, Dec 2025 to Oct 2026"
f = N["bb1a"]["an"]["f"][0]; assert f["t"].startswith("Nvidia"); f["t"] = "Nvidia's own results: over $120 billion fiscal 2026 net income"
f = N["bb3a1"]["an"]["f"][0]; assert "six years" in f["t"]; f["q"] = "bbq5"
f = N["bb3a"]["an"]["f"][0]; assert "fiber" in f["t"]; f.pop("q")
for k in N:
    for part in ("a", "p", "f"):
        for x in N[k].get("an", {}).get(part, []): assert len(x["t"].split()) <= 15, (k, x["t"])
json.dump(d, open(P, "w"), indent=1, ensure_ascii=False); open(P, "a").write("\n"); print("fixed")
