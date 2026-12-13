# Fixes from the Haiku content review and blind verdicts of the connect v2 unit (Dec 13, 2026).
# Applied: blind verdict on cq2 said "unknown" (one survey of attitudes, not behavior) -> lowered from leans to unknown;
# cq1 basis adds the study's finding that favors companions; h0 fact says "worse outcomes" as the source does;
# dropped mismatched hit on h1; dropped h2b1 from cq3 (it changes the question, fits cq4); dropped h1a from cq5; added h1a anatomy.
# Declined: fixes 1-3 (the "felt better right after" and negative-emotion findings come from the full Greater Good article,
# read in full earlier the same day; the excerpt file was shortened); fix 6-7 (bodies outside this unit, already name OpenAI as co-author);
# fix 11 (the h2b title reports what the critic side argues, the same way h1's title reports the other side).
import json
P = "data/threads/connect.json"; d = json.load(open(P)); N = {n["id"]: n for n in d["nodes"]}; Q = {q["id"]: q for q in d["qs"]}
q = Q["cq2"]; q["level"] = "unknown"; q["says"] = "Unknown; most teens say friends come first"
q["indep"] = []
q["basis"] = q["basis"].replace("The concern on the map", "That is what teens say, not how they spend their time. The concern on the map")
assert "That is what teens say" in q["basis"]
b = Q["cq1"]["basis"]; s = "its authors call the analysis exploratory."
assert s in b; Q["cq1"]["basis"] = b.replace(s, s + " On overall social connection, though, more chatbot use did not predict lower connection later.")
f = N["h0"]["an"]["f"][1]; assert "more loneliness" in f["t"]; f["t"] = "Heavier daily use went with worse outcomes in an MIT and OpenAI study"
a = N["h1"]["an"]["a"][0]; assert a["t"].startswith("The alternative"); a.pop("hit")
assert Q["cq3"]["moves"].pop("h2b1") == "partly"
assert Q["cq5"]["moves"].pop("h1a") == "fits"
N["h1a"]["an"] = {"v": ["care for the vulnerable", "accountability"],
 "vx": "Companies should answer for products that exploit lonely people.",
 "a": [{"t": "Lawsuits point to a real design pattern, not isolated failures"},
       {"t": "Engagement-driven business models reward attachment"}],
 "f": [{"t": "At least 10 lawsuits against OpenAI and Character.AI by end of 2025"}],
 "ch": "Court findings or audits showing products were not built to foster attachment."}
for k in ("h1a",):
    for part in ("a", "p", "f"):
        for x in N[k]["an"].get(part, []): assert len(x["t"].split()) <= 15
json.dump(d, open(P, "w"), indent=1, ensure_ascii=False); open(P, "a").write("\n"); print("ok")
