# Fixes from the Haiku content review and blind verdicts of the water v2 unit (Dec 13, 2026).
# Blind verdicts agreed on wq1, wq2, wq3 (leans); wq5: blind and reviewer said leans (one law-firm summary, mostly
# executive actions) -> lowered from settled.
# Applied: 1, 3, 4, 5, 6, 7; added wq4 quality.
# Declined: 2 ("self-graded" marks a company's figures that flatter itself; Meta's figure cuts against it, and the move says
# it's counted differently).
import json
P = "data/threads/water.json"; d = json.load(open(P)); N = {n["id"]: n for n in d["nodes"]}; Q = {q["id"]: q for q in d["qs"]}
def rep(obj, key, old, new):
    assert old in obj[key], (key, old); obj[key] = obj[key].replace(old, new)
Q["wq5"]["level"] = "leans"; Q["wq5"]["says"] = "Leans yes, in some states"
rep(Q["wq1"], "basis", "EPA puts residential outdoor use at 8 to 9 billion gallons a day, and the golf industry puts course irrigation at about 531 billion a year.",
    "A 2021 EPA fact sheet puts residential outdoor use at 8 to 9 billion gallons a day, and the golf industry's own 2024 survey puts course irrigation at about 531 billion a year. Even with power-plant water, data centers' total of about 228 billion a year is under half the golf figure.")
N["w0"]["an"]["a"][0]["t"] = "Data centers use enough water nationally to matter"
a = N["w2"]["an"]["a"][0]; assert a["t"].startswith("Communities can block"); a["t"] = "Local opposition is enough to protect communities"
a = N["w3a1"]["an"]["a"][0]; assert a["t"].startswith("The industry will adopt"); a["t"] = "Water-saving designs cut total water use, not just on-site use"
f = N["w3a"]["an"]["f"][0]; assert f["t"].startswith("Golf got"); f["t"] = "Golf got 7 to 9% of its irrigation water from municipal supplies, 2005-2024"
Q["wq4"]["quality"] = "company statements and trade-press reporting; no industry-wide data"
for k in N:
    for part in ("a", "p", "f"):
        for x in N[k].get("an", {}).get(part, []): assert len(x["t"].split()) <= 15, (k, x["t"])
json.dump(d, open(P, "w"), indent=1, ensure_ascii=False); open(P, "a").write("\n"); print("ok")
