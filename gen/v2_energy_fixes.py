# Fixes from the Haiku content review and blind verdicts of the energy v2 unit (Dec 13, 2026).
# Blind verdicts agreed on eq2, eq3, eq4, eq6 (leans). eq1: blind and reviewer both said leans (one agency, partly forecast)
# -> lowered from settled.
# Applied: 1, 2, 3, 4, 5 (kept the journal name, which is in the ewaste_nat source title), 6, 7, 8, 9, 10; dropped the second
# IEA edition from eq2's indep (same publisher).
# Declined: 11 ("unsourced" isn't a flag type; "overstated" covers a claim stated beyond its evidence).
# Left for later: e6a's "roughly 40 to 60 times" (figures imply about 40 to 100); e6's cumulative-vs-annual comparison.
import json
P = "data/threads/energy.json"; d = json.load(open(P)); N = {n["id"]: n for n in d["nodes"]}; Q = {q["id"]: q for q in d["qs"]}
def rep(obj, key, old, new):
    assert old in obj[key], (key, old); obj[key] = obj[key].replace(old, new)
Q["eq1"]["level"] = "leans"; Q["eq1"]["says"] = "Leans yes"
rep(Q["eq1"], "basis", "about 950 TWh in 2030.", "about 950 TWh in 2030. It also expects data-center use to grow more than four times faster than electricity use in every other sector.")
N["e3a"]["an"]["f"][0]["t"] = "Data-center use is expected to grow over four times faster than other sectors"
Q["eq4"]["indep"] = ["sp_netzero"]; Q["eq4"]["quality"] = "company-reported figures, repeated by the press and S&P Global"
rep(Q["eq5"], "basis", "Electricity-related emissions fell at Google while use grew, but building and hardware emissions are rising fast, and Microsoft's rose too.",
    "Google says its electricity-related emissions fell while its use grew, but its building and hardware emissions rose about 25%, and Microsoft reports its total rose too.")
rep(Q["eq8"], "basis", "A 2024 Nature Computational Science model puts generative-AI e-waste at 0.4 to 2.5 million tonnes a year.",
    "A 2024 Nature Computational Science model puts generative-AI e-waste at 0.4 to 2.5 million tonnes a year in 2030 if no waste-reduction steps are taken; its authors say reuse and recycling could cut that by 16% to 86%.")
rep(Q["eq8"], "basis", "A 2026 VU Amsterdam model puts", "A 2026 VU Amsterdam model, under earlier scenarios, puts")
Q["eq8"]["moves"]["e6"] = "partly"
a = N["e0"]["an"]["a"][0]; assert a["hit"] == "e3"; a["hit"] = "e2"
rep(N["e2a"], "x", "Most computing power today goes to chat, code and media instead of climate work.",
    "The reply adds, without a source, that most computing power today goes to chat, code and media instead of climate work.")
rep(N["e1b"], "x", "Nobody serious says one prompt is the problem.", "The concern is mostly the industry's build-out, not one prompt.")
for i, p in enumerate(N["e1b"]["body"]):
    N["e1b"]["body"][i] = p.replace("It says nobody serious says one prompt is the problem, and that the problem is", "It says the concern is mostly not one prompt but")
N["e3a"]["an"]["v"] = ["the environment", "accountability"]
Q["eq2"]["indep"] = ["iea_kq26"]
for k in N:
    for part in ("a", "p", "f"):
        for x in N[k].get("an", {}).get(part, []): assert len(x["t"].split()) <= 15, (k, x["t"])
json.dump(d, open(P, "w"), indent=1, ensure_ascii=False); open(P, "a").write("\n"); print("ok")
