# Review fixes for smallbiz v2 (Haiku content review + blind verdict, Dec 13).
# Applied 1-4, 6-8, 10, and sbq5 to unknown (blind verdict and fix 5: the 88% comes from one secondary report
# with no named primary source). Declined: 9 (Carta's solo-founder figures don't flatter Carta), 11 (sb1a's body
# doesn't cite the Management Science study; its parent does), 12 (values questions map moves without node links
# by schema), 13 (`p` is the schema's predictions field). Blind verdict otherwise agreed.
import json
P = "data/threads/smallbiz.json"; d = json.load(open(P)); N = {n["id"]: n for n in d["nodes"]}; Q = {q["id"]: q for q in d["qs"]}
def rep(s, a, b):
    assert a in s, a; return s.replace(a, b)
Q["sbq1"]["says"] = "Unknown: one company's data shows a rise"
q = Q["sbq2"]
q["basis"] = rep(q["basis"], "Carta's authors suggest AI lets one person get more done, but the report doesn't measure it.",
  "The authors of Carta's 2025 report say AI lets one person get more done, but the report doesn't measure AI's effect.")
q["basis"] = rep(q["basis"], "were 30% of new startups in 2024 but got 14.7% of money raised in priced rounds that year.",
  "were 30% of new startups founded in 2024 (31% in Carta's 2026 report) but got 14.7% of money raised that year in priced rounds, where investors set a price per share.")
q = Q["sbq5"]
q.update({"level": "unknown", "says": "Unknown: one report says about 88%"})
q["basis"] = "A World Economic Forum piece reports that three providers handle about 88% of US business use of AI through their APIs. The map has no primary source for the figure."
q.pop("indep", None); q.pop("quality", None)
q["change"] = "Independent market data on which providers businesses use."
q["moves"]["sb2"] = "partly"
Q["sbq4"]["moves"]["sb1a"] = "partly"
N["sb0"]["an"]["f"][0]["t"] = "Carta: solo-founder share rose from 23.7% (2019) to 36.3% (early 2025)"
N["sb2"]["an"]["f"][0]["t"] = "Three providers handle about 88% of US business AI use through APIs"
for k in N:
    for part in ("a", "p", "f"):
        for x in N[k].get("an", {}).get(part, []): assert len(x["t"].split()) <= 15, (k, x["t"])
json.dump(d, open(P, "w"), indent=1, ensure_ascii=False); open(P, "a").write("\n"); print("ok")
