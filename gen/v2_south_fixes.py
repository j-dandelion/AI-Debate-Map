# Review fixes for south (one Haiku content review, one blind-verdict Haiku).
# Applied: gs1a strong to solid (case by case, per the owner's rule: its only evidence is Microsoft's own telemetry,
#   and stq2 is unknown); gs1a retitled and its x narrowed to the Microsoft reports; gs3a's 92% attributed to NVIDIA's
#   report; gs3a values drop "creativity"; gs0's "access alone isn't enough" assumption now names gs1, which disputes it.
# Left for a body pass (in leads): gs2's uncited chips-and-airplanes comparison, gs1's uncited "cheap open models".
# Blind disagreements: followed on stq1 (leans to settled: Oxford and Brookings agree, nothing disputes it). Kept stq2
#   unknown against blind "leans": the only figures are Microsoft's own, the same call as wealth wlq9.
import json
P = "data/threads/south.json"; d = json.load(open(P)); N = {n["id"]: n for n in d["nodes"]}; Q = {q["id"]: q for q in d["qs"]}
def r(obj, key, old, new):
    assert old in obj[key], (key, old); obj[key] = obj[key].replace(old, new)
N["gs1a"]["s"] = 2; N["gs1a"].pop("why")
N["gs1a"]["t"] = "Microsoft's data shows the gap widening"
r(N["gs1a"], "x", "and the gap has grown in each period it has reported.", "and the gap has grown across the Microsoft reports cited here.")
r(N["gs3a"], "x", "built its own speech recognition for te reo Māori with about 92% accuracy", "built its own speech recognition for te reo Māori, which NVIDIA reported at about 92% accuracy")
N["gs3a"]["an"]["v"] = ["autonomy", "human dignity"]
N["gs3a"]["an"]["f"][0]["t"] = "NVIDIA: Te Hiku Media's te reo Māori model about 92% accurate"
a = N["gs0"]["an"]["a"][2]; assert "Access" in a["t"]; a["hit"] = "gs1"
a = N["gs0"]["an"]["a"][0]; assert a["hit"] == "gs1"; a.pop("hit")
Q["stq1"].update(level="settled", says="Settled yes")
for k in N:
    for part in ("a", "p", "f"):
        for x in N[k].get("an", {}).get(part, []): assert len(x["t"].split()) <= 15, (k, x["t"])
json.dump(d, open(P, "w"), indent=1, ensure_ascii=False); open(P, "a").write("\n"); print("fixed")
