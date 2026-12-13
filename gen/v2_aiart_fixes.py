# Review fixes for aiart v2 (Haiku content review + blind verdict, Dec 13).
# Applied 1, 2, 4-11. Declined 3: Adobe's FAQ terms cut against Adobe, so they aren't self-graded.
# Blind verdict: aaq1 settled no (courts, the Supreme Court's refusal to hear the appeal and the Copyright Office
# agree); followed. It called aaq3 contested; kept unknown: one UK ruling and one undecided US case aren't good
# evidence pointing both ways. Agreed on aaq2, aaq4, aaq5.
import json
P = "data/threads/aiart.json"; d = json.load(open(P)); N = {n["id"]: n for n in d["nodes"]}; Q = {q["id"]: q for q in d["qs"]}
def rep(s, a, b):
    assert a in s, a; return s.replace(a, b)
Q["aaq1"].update({"level": "settled", "says": "No"})
q = Q["aaq3"]
q["basis"] = rep(q["basis"], "In the US, Stability failed in April 2026 to get most of Getty's suit, alleging copying of more than 12 million photos, dismissed at an early stage.",
  "In the US, Stability's April 2026 bid to dismiss most of Getty's suit, alleging copying of more than 12 million photos, failed; the case is at an early stage. Courts haven't settled whether the training was lawful.")
Q["aaq5"]["basis"] = rep(Q["aaq5"]["basis"], "Adobe pays Stock contributors", "Adobe pays eligible Stock contributors")
q = Q["aaq4"]; q["q"] = "Can text models trained only on licensed or open material match unlicensed ones at small scale?"
q["basis"] = rep(q["basis"], "competitive with older models of similar computing budgets, such as Llama 1 and 2 7B", "competitive with models trained on unlicensed text with similar computing budgets, such as Meta's Llama 1 and 2 7B")
q["moves"]["ar2a"] = "partly"
q = Q["aaq2"]; q["indep"] = ["usco_part2"]; q["src"].remove("copyrightalliance")
Q["aaq6"]["q"] = "Should directing an AI make someone the author of the result?"
A = lambda k: N[k]["an"]
A("ar0")["v"] = ["creativity", "progress"]
A("ar1")["v"] = ["truth"]
A("ar1a")["v"] = ["creativity"]
A("ar2")["f"][0]["t"] = "A UK court rejected Getty's copyright claims; Getty won a narrow trademark point"
A("ar2a1a")["ch"] = "Evidence that Getty's revenue share isn't actually paid to contributors."
for k in N:
    for part in ("a", "p", "f"):
        for x in N[k].get("an", {}).get(part, []): assert len(x["t"].split()) <= 15, (k, x["t"])
json.dump(d, open(P, "w"), indent=1, ensure_ascii=False); open(P, "a").write("\n")
