# Review fixes for slowing v2 (Haiku content review + blind verdict, Dec 13). Blind verdict agreed on all three.
# Applied 1-4, 6-8, 11-14. Declined: 5 (flag names are a fixed list; "self-graded" is the one for a party's own figures),
# 9 (Mozilla's report has no source entry on the map yet), 10 (splitting slq4 into a facts question needs sources
# on catastrophe estimates; logged in research/leads.md).
import json
P = "data/threads/slowing.json"; d = json.load(open(P)); N = {n["id"]: n for n in d["nodes"]}; Q = {q["id"]: q for q in d["qs"]}
def rep(s, a, b):
    assert a in s, a; return s.replace(a, b)
q = Q["slq1"]
q["basis"] = rep(q["basis"], "found AI-supported mammogram reading caught more cancers without more false alarms and cut radiologists' reading work; 82 cancers",
  "compared AI-supported mammogram reading with two human readers. Earlier analyses found 29% more cancers with no rise in false alarms and 44% less reading work; in the full results, 82 cancers")
q["basis"] = rep(q["basis"], "with standard reading. The AI-discovered drug rentosertib", "with standard reading, about 12% fewer. Rentosertib, a drug its developer Insilico Medicine says was found with AI,")
q["quality"] = "one large trial; drug results pending"
Q["slq2"]["moves"]["sl1"] = "partly"
Q["slq2"]["basis"] = rep(Q["slq2"]["basis"], "asked the US to help build the means", "asked the US government to back an international effort to build the means")
Q["slq3"]["says"] = "Leans yes that some flaws are real; scale rests on Anthropic's count"
N["sl0"]["flags"] = [{"f": "self-graded", "why": "That rentosertib's target and molecule were found with AI is Insilico Medicine's own claim."}]
A = lambda k: N[k]["an"]
A("sl0")["f"] = [{"t": "Cancers found between screenings: 82 with AI against 93, about 12% fewer", "q": "slq1"},
                 {"t": "A drug its developer says AI found entered Phase III in 2026", "q": "slq1"}]
A("sl1")["a"].append({"t": "The main risks lie in general-purpose systems", "hit": "sl1a"})
A("sl1")["f"][0]["t"] = "1,200+ frontier-lab staff asked for means to slow AI, not a slowdown yet"
A("sl2a")["vx"] = "Large, certain benefits shouldn't yield to risks that can't be measured."
for k in N:
    for part in ("a", "p", "f"):
        for x in N[k].get("an", {}).get(part, []): assert len(x["t"].split()) <= 15, (k, x["t"])
json.dump(d, open(P, "w"), indent=1, ensure_ascii=False); open(P, "a").write("\n"); print("ok")
