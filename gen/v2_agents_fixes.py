# Review fixes for agents (blind verdict; the first content review returned no report and was rerun).
# Applied: agtq8 indep adds the Cloud Security Alliance review beside TechCrunch's report of the NCSC warning;
#   agtq9 to unknown (Google's own threat reports, relayed by press; the FBI alert in aq4 has no source on the map);
#   flags dropped from aq1a1a and aq1b, since moves on both sides rest on the same surveys; aq1 removed from agtq3.
# Declined for now (existing bodies, listed in leads): labeling Meta's guardrail figure in aq3a, the EU transposition
#   wording in aq2b, naming the 57.1% measure in aq3a1, and jargon in aq2a1.
# Blind disagreements: followed on agtq8 (leans to settled no). Kept agtq3 and agtq4 unknown against blind "leans yes":
#   agtq3 rests only on vendor or self-selected surveys, and agtq4's own source says it did not test cause.
import json
P = "data/threads/agents.json"; d = json.load(open(P)); N = {n["id"]: n for n in d["nodes"]}; Q = {q["id"]: q for q in d["qs"]}
Q["agtq8"].update(level="settled", says="Settled no", indep=["tc_openai_inj", "csa_ipi26"])
Q["agtq9"].update(level="unknown", says="Unknown; so far reported by Google alone")
Q["agtq9"].pop("quality"); Q["agtq9"].pop("indep")
for k in ("aq1a1a", "aq1b"): N[k].pop("flags")
del Q["agtq3"]["moves"]["aq1"]
json.dump(d, open(P, "w"), indent=1, ensure_ascii=False); open(P, "a").write("\n"); print("fixed")
