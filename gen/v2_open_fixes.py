# Review fixes for open (one Haiku content review, one blind-verdict Haiku).
# Applied: op1 body drops the 88% figure it borrowed from op1a's source; op1a body names Menlo Ventures as an AI
#   investor with an undescribed method; op1a fact keeps the source's scope; unsourced Hinton fact dropped from op2's
#   anatomy; op1's assumption no longer claims op1a challenges it (op1a concedes it); opq2 drops op2; opq1 marks op1a fits.
# Declined for now: rewriting op1's closing sentence (body pass, in leads).
# Blind disagreements kept: opq1 stays leans yes (blind said unknown because the file shows no citation, but op1
#   cites MIT Technology Review, an independent outlet); opq2 stays unknown against blind "leans" (the only figure is
#   an investor's, relayed by an interested party, and the map's rule needs an independent source for leans).
import json
P = "data/threads/open.json"; d = json.load(open(P)); N = {n["id"]: n for n in d["nodes"]}; Q = {q["id"]: q for q in d["qs"]}
s = " It adds that three providers handle about 88% of US business use of AI through their APIs (the connections businesses use to access the models), and that open models reduce that dependence."
b = N["op1"]["body"]; hits = [i for i, p in enumerate(b) if s in p]; assert len(hits) == 1; b[hits[0]] = b[hits[0]].replace(s, "")
b = N["op1a"]["body"]; hits = [i for i, p in enumerate(b) if "cites a Menlo Ventures estimate that" in p]; assert len(hits) == 1
b[hits[0]] = b[hits[0]].replace("cites a Menlo Ventures estimate that", "cites an estimate from Menlo Ventures, an investor in AI companies whose method isn't described, that")
N["op1a"]["an"]["f"][0]["t"] = "Menlo Ventures: three providers, about 88% of US firms' production API use"
N["op2"]["an"]["f"] = []
N["op1"]["an"]["a"][0].pop("hit")
del Q["opq2"]["moves"]["op2"]
Q["opq1"]["moves"]["op1a"] = "fits"
for k in N:
    for part in ("a", "p", "f"):
        for x in N[k].get("an", {}).get(part, []): assert len(x["t"].split()) <= 15, (k, x["t"])
json.dump(d, open(P, "w"), indent=1, ensure_ascii=False); open(P, "a").write("\n"); print("fixed")
