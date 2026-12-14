# Review fixes for race (content review and blind verdict; the first attempt at each returned no report and was rerun).
# Applied: rc1a2 x says "implied promise" as GovAI does; EU rules "became enforceable" (rc1a2a x and fact);
#   rc1a2 assumption restated so rc1a2a challenges it; rc1a2a1 assumption softened to "may"; Brennan Center named
#   in rc3 fact; Hugging Face's report marked as its own and Wing's 56% and caveat added (rcq6); rcq2 notes that
#   only Anthropic gave competition as a reason and kept existing protections; SAS's full-implementation finding
#   added to rcq7; rc4a added to rcq10's moves and its basis says the 86% is data-center capacity; rcq12 gets sources.
# Declined: dropping "about 2% in late 2024" (it is in rc4a2's reviewed summary). Rewording rc1/rc1a bodies to
#   "are said to have slowed" left for a later body pass (listed in leads).
# Blind disagreement followed: rcq7 contested to unknown.
import json
P = "data/threads/race.json"; d = json.load(open(P)); N = {n["id"]: n for n in d["nodes"]}; Q = {q["id"]: q for q in d["qs"]}
def r(obj, key, old, new):
    assert old in obj[key], (key, old); obj[key] = obj[key].replace(old, new)
r(N["rc1a2"], "x", "Anthropic dropped its pledge to pause if it couldn't put required safeguards in place", "Anthropic dropped its implied promise to pause if its safeguards fell short")
r(N["rc1a2a"], "x", "EU enforcement of its rules for the most capable models began in August 2026", "EU rules for the most capable models became enforceable in August 2026")
f = N["rc1a2a"]["an"]["f"][1]; assert f["t"].startswith("EU"); f["t"] = "EU rules for the most capable models enforceable since August 2026"
N["rc1a2"]["an"]["a"][0]["t"] = "Voluntary pledges are the only check on labs"
N["rc1a2a1"]["an"]["a"][0]["t"] = "Federal action may override state safety laws"
f = N["rc3"]["an"]["f"][0]; assert "face" in f["t"]; f["t"] = "Brennan Center: immigration agents use a face-recognition app on people stopped"
r(Q["rcq6"], "basis", "Hugging Face's spring 2026 report", "Hugging Face's own spring 2026 report")
r(Q["rcq6"], "basis", "up from about 2% in late 2024.", "up from about 2% in late 2024, or near 56% counting only identified vendors; the investor notes downloads don't prove production use.")
r(Q["rcq2"], "basis", "had all weakened or dropped earlier pause commitments.", "had all weakened or dropped earlier pause commitments. Only Anthropic gave competition as a reason; it kept its existing protections, and GovAI said its new risk reports partly make up for the change.")
r(Q["rcq7"], "basis", "CSIS concluded", "SAS also found the US slightly ahead in full implementation. CSIS concluded")
Q["rcq7"].update(level="unknown", says="Unknown; the measures disagree"); Q["rcq7"].pop("quality"); Q["rcq7"].pop("indep")
Q["rcq10"]["moves"]["rc4a"] = "fits"
r(Q["rcq10"], "basis", "host 86% of the world's data-center capacity", "host 86% of the world's data-center capacity (all data centers, not only those for frontier work)")
Q["rcq12"]["src"] = ["techcrunch_cn_genai", "lawfare_omb_woke", "brennan_dhs"]
for k in N:
    for part in ("a", "p", "f"):
        for x in N[k].get("an", {}).get(part, []): assert len(x["t"].split()) <= 15, (k, x["t"])
json.dump(d, open(P, "w"), indent=1, ensure_ascii=False); open(P, "a").write("\n"); print("fixed")
