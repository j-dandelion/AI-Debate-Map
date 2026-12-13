# Fixes from the Haiku content review and blind verdicts of the surveil v2 unit (Dec 13, 2026).
# Blind verdicts agreed on svq1 (settled), svq2 and svq3 (leans). Reviewer fix 1 lowered svq3 to unknown anyway: its only
# figures are police and government counts, so it has no independent source, which a leans verdict needs.
# Applied: 1, 2 (x and body now say the figure is the police's), 4, 6, 7.
# Declined: 3 (sv1a cites police figures only to concede the point, not as its evidence); 5 (a hit must be a reply below).
import json
P = "data/threads/surveil.json"; d = json.load(open(P)); N = {n["id"]: n for n in d["nodes"]}; Q = {q["id"]: q for q in d["qs"]}
q = Q["svq3"]; q["level"] = "unknown"; q["says"] = "Police figures say yes; no independent check"; q.pop("indep")
old = "Live facial recognition used by West Yorkshire Police in England led to 82 arrests"
new = "West Yorkshire Police say their live facial recognition led to 82 arrests"
assert old in N["sv1"]["x"]; N["sv1"]["x"] = N["sv1"]["x"].replace(old, new)
b = N["sv1"]["body"]; hits = [i for i, p in enumerate(b) if old in p]; assert hits
for i in hits: b[i] = b[i].replace(old, new)
a = N["sv1"]["an"]["a"][0]; assert a["t"] == "Arrest counts show the tool works"; a["t"] = "Catching wanted people settles whether the tool is worth using"
f = N["sv2"]["an"]["f"][0]; assert f["t"].startswith("Detroit"); f["q"] = "svq2"
N["sv1"]["an"]["v"] = ["safety"]
for k in N:
    for part in ("a", "p", "f"):
        for x in N[k].get("an", {}).get(part, []): assert len(x["t"].split()) <= 15, (k, x["t"])
json.dump(d, open(P, "w"), indent=1, ensure_ascii=False); open(P, "a").write("\n"); print("ok")
