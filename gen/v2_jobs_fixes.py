# Review fixes for jobs v2 (Haiku content review + blind verdict, Dec 13).
# Applied: 1-6, 8-15 (some reworded). Declined:
#  7 (facts question for j2a1's study): an f item may stand without a question; one study, no verdict to give.
#  16 (`p` field): it is part of the schema (predictions) and check.js validates it.
#  10b (Challenger 54,836 vs about 55,000): both come from the existing bodies; logged in research/leads.md for a check.
# Blind verdict: agreed on jq1, jq2, jq4, jq6, jq7. Kept jq3 unknown (blind: contested): the only evidence for
# an AI cause is a pattern its own authors say isn't causal, which isn't good evidence pointing both ways.
# Kept jq5 unknown (blind: leans no): no study matches AI-cited cuts to firms' AI use; Yale's null is aggregate,
# Oxford's is a suspicion, and Gartner records real AI-driven cuts.
import json
P = "data/threads/jobs.json"; d = json.load(open(P)); N = {n["id"]: n for n in d["nodes"]}; Q = {q["id"]: q for q in d["qs"]}
def rep(s, a, b):
    assert a in s, a; return s.replace(a, b)
Q["jq1"]["basis"] += " The exception is young workers: Stanford finds declines where AI mostly automates tasks, concentrated among 22- to 25-year-olds (see the next question)."
Q["jq2"]["basis"] = rep(Q["jq2"]["basis"], "up from 15% a year earlier, mostly through fewer hires", "up from 15% in the July 2025 data, which appears to come mainly from fewer hires")
Q["jq2"]["basis"] = rep(Q["jq2"]["basis"], "falling in AI-exposed occupations.", "falling in AI-exposed occupations, though not at the firms adopting AI.")
Q["jq5"]["basis"] = rep(Q["jq5"]["basis"], "present layoffs as AI efficiency", "were presenting layoffs as good news")
Q["jq5"]["basis"] = rep(Q["jq5"]["basis"], "service leaders", "service and support leaders")
Q["jq5"]["moves"]["j4a"] = "partly"
Q["jq6"]["basis"] = rep(Q["jq6"]["basis"], "But Goldman Sachs estimates", "But Goldman Sachs's own estimate is that")
Q["jq6"]["basis"] = rep(Q["jq6"]["basis"], "about a quarter of work hours could be automated,", "about a quarter of work hours could be automated,")
A = lambda k: N[k]["an"]
A("j1")["vx"] = "Technology has long created new kinds of work."
A("j1")["a"][1] = {"t": "Total jobs matter more than who holds the new ones", "hit": "j1a"}
A("j1a2a")["a"][0] = {"t": "Without federal law, no transition help is coming"}
A("j2a1")["a"][0] = {"t": "Free help outside work counts as a real gain"}
A("j3")["f"][0]["t"] = "Where AI mostly assists, employment is flat or rising"
A("j3")["f"].append({"t": "Young workers in exposed jobs still show a gap", "q": "jq2"})
A("j4")["a"][0] = {"t": "Many AI-cited cuts cover other motives"}
A("j4")["f"][0]["t"] = "AI-cited cuts were 4.5% of cuts in 2025's first 11 months"
A("j4a")["f"][0]["t"] = "21% of service and support leaders cut agents for AI; 7% rehired"
A("j1b")["f"][0]["t"] = "Goldman Sachs's own estimate: about a quarter of work hours automatable"
A("j1a1a1")["a"][0] = {"t": "Danish and US data measure comparable things"}
A("j3a")["a"][0] = {"t": "The assist-versus-replace split holds beyond one payroll sample"}
for k in N:
    for part in ("a", "p", "f"):
        for x in N[k].get("an", {}).get(part, []): assert len(x["t"].split()) <= 15, (k, x["t"])
json.dump(d, open(P, "w"), indent=1, ensure_ascii=False); open(P, "a").write("\n"); print("ok")
