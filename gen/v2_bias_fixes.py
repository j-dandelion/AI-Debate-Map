# Fixes from the Haiku content review of the bias v2 unit (Dec 13, 2026). Blind verdicts agreed on bq1, bq2, bq3 (all leans).
# Applied: 1, 2, 3, 4, 6, 7, 8 (as an "unknown" evidence question), 10, and the note moving b0 to "partly" on bq5.
# Declined: 5 (the copying finding is the uw_mirror source on b1a). Left for a later run: 9 (b0 body wording on model maker
# and OpenAI's 2024 model needs a re-read of the preprint).
import json
P = "data/threads/bias.json"; d = json.load(open(P)); N = {n["id"]: n for n in d["nodes"]}; Q = {q["id"]: q for q in d["qs"]}
Q["bq3"]["q"] = "Are hiring AI tools required to be independently audited?"
Q["bq3"]["change"] = "Evidence that most hiring AI is covered by an audit rule, or audited voluntarily."
Q["bq1"]["change"] = "Audits across several vendors finding no adverse impact in real use."
Q["bq1"]["moves"]["b1"] = "partly"
N["b1"]["an"]["vx"] = "Bias in AI should be measured so it can be corrected."
f = N["b1a1"]["an"]["f"][0]; assert f["t"].startswith("Most employers"); f["t"] = "Bloomberg Law reported most employers concluded New York City's law didn't cover them"
a = N["b1a"]["an"]["a"][0]; assert a["t"] == "Without rules, companies won't audit"; a.pop("hit")
f = N["b1a"]["an"]["f"][0]; assert f["t"].startswith("New York City's audit law"); f["t"] = "In December 2025 the state Comptroller called the city's enforcement ineffective"
Q["bq5"]["moves"]["b0"] = "partly"
new = {"id": "bq6", "kind": "facts", "q": "Are AI hiring tools less biased than the people they replace?",
  "level": "unknown", "says": "Unknown; no study on the map compares them",
  "basis": "The studies on the map test AI tools or models on their own. The 2026 resume audit compares its 2023 model's tilt with classic studies of human recruiters, but no study measures the same hiring done both ways.",
  "change": "Studies comparing outcomes of AI and human screening of the same applicants.",
  "src": ["llm_hire_audit26"], "moves": {"b0": "partly", "b1": "partly"}, "checked": "2026-12"}
d["qs"].insert(3, new)
a = N["b1"]["an"]["a"][1]; assert a["t"].startswith("Human screeners"); a["t"] = "Human screeners are at least as biased"
N["b1"]["an"]["f"].append({"t": "No study on the map compares AI and human screening directly", "q": "bq6"})
for k in N:
    for part in ("a", "p", "f"):
        for x in N[k].get("an", {}).get(part, []): assert len(x["t"].split()) <= 15, (k, x["t"])
json.dump(d, open(P, "w"), indent=1, ensure_ascii=False); open(P, "a").write("\n"); print("ok")
