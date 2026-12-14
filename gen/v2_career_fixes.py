# Review fixes for career (one Haiku content review, one blind-verdict Haiku).
# Applied: 19% figure described as against less-exposed peers, not a trend; "CS" spelled out; crq2 adds the
#   Census and Stanford points for the AI-cause side; crq4 notes AWS sells AI tools; crq5 says canaries is the nearest
#   source and doesn't measure cuts; "with follow-up checks" dropped from crq1.
# Blind disagreement kept: crq2 stays unknown against blind "contested"; the blind's own reason was that no source
#   apportions AI's share, which is what unknown means here.
import json
P = "data/threads/career.json"; d = json.load(open(P)); N = {n["id"]: n for n in d["nodes"]}; Q = {q["id"]: q for q in d["qs"]}
def r(obj, key, old, new):
    assert old in obj[key], (key, old); obj[key] = obj[key].replace(old, new)
N["cr1"]["an"]["f"][0]["t"] = "Early-career jobs in exposed roles about 19% below less-exposed peers' pace"
N["cr1"]["an"]["f"][1]["t"] = "Recent computer science graduates: about 7% unemployment"
N["cr1a"]["an"]["f"][0]["t"] = "Computer science graduates earn some of the highest starting salaries"
r(Q["crq2"], "basis", "to interest-rate shocks.", "to interest-rate shocks. The Census paper also finds an immediate drop in young hires in the most exposed industries after ChatGPT's release, and the Stanford note finds those jobs less sensitive to rates than average.")
r(Q["crq4"], "basis", "Amazon Web Services' CEO called", "Amazon Web Services' CEO, whose company sells AI tools, called")
r(Q["crq5"], "basis", "no source on the map measures how often that happens.", "the map's sources don't measure how often firms cut staff after partial automation; the nearest, the Stanford study, reports only that employment is flat or rising where AI works alongside people.")
Q["crq1"]["quality"] = "one large payroll study"
for k in N:
    for part in ("a", "p", "f"):
        for x in N[k].get("an", {}).get(part, []): assert len(x["t"].split()) <= 15, (k, x["t"])
json.dump(d, open(P, "w"), indent=1, ensure_ascii=False); open(P, "a").write("\n"); print("fixed")
