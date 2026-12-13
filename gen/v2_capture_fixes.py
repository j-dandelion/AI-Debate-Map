# Review fixes for capture v2 (Haiku content review + blind verdict, Dec 13). Blind verdict agreed on all four.
# Applied 2, 3, 5-10. Declined: 1 (blind verdict also called cpq1 leans yes; the brief's point is that fixed
# requirements weigh more on small developers), 4 (capture_birhane is on the map, reviewed in the hype debate),
# 11 (cp1a's body offers no factual claim to list; `p` is in the schema).
import json
P = "data/threads/capture.json"; d = json.load(open(P)); N = {n["id"]: n for n in d["nodes"]}; Q = {q["id"]: q for q in d["qs"]}
def rep(s, a, b):
    assert a in s, a; return s.replace(a, b)
Q["cpq1"]["basis"] = rep(Q["cpq1"]["basis"], "cites a 2021 estimate", "cites, secondhand, a 2021 estimate")
q = Q["cpq2"]; q["basis"] = rep(q["basis"], "Federal lobbying filings compiled by POGO", "Federal lobbying disclosures the companies filed, compiled by POGO,")
q["quality"] = "company-filed disclosures for three companies, all issues"
Q["cpq3"]["moves"].pop("cp1")
q = Q["cpq4"]; q["q"] = "Can existing laws reach deceptive AI claims?"; q["says"] = "Leans yes; other harms not shown"
A = lambda k: N[k]["an"]
A("cp0")["f"] = [{"t": "Compliance may cost 9% to 17% of an average system's build cost (2021 estimate)", "q": "cpq1"},
                 {"t": "Anthropic, Nvidia and OpenAI lobbying rose several-fold, 2024 to 2026, all issues", "q": "cpq2"}]
A("cp2a")["f"][0]["t"] = "The FTC started over a dozen AI-claim cases in 2025, per Holland & Knight"
A("cp2a")["vx"] = "Existing law should apply to new technology."
for k in N:
    for part in ("a", "p", "f"):
        for x in N[k].get("an", {}).get(part, []): assert len(x["t"].split()) <= 15, (k, x["t"])
json.dump(d, open(P, "w"), indent=1, ensure_ascii=False); open(P, "a").write("\n")
