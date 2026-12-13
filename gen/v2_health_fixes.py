# Fixes from the Haiku content review of the health v2 unit (Dec 13, 2026). Blind verdicts agreed on hq1 (leans yes) and hq3 (leans no).
# Applied: 1 (add "up to"; kept "when safeguards were bypassed": the review's full text says "under jailbreaking conditions,
# up to 18%", the excerpt file cut that), 2, 3, 4, 5, 7 and 8 (assumptions now match the reply they hit), 9, 10, 12.
# Declined: 6 (anatomy facts without q are allowed; these come from the reviewed bodies of hl2 and hl2a);
# 11 (hq6 asks a values trade-off; the factual counterfactual is now hl2a's "what would change minds").
import json
P = "data/threads/health.json"; d = json.load(open(P)); N = {n["id"]: n for n in d["nodes"]}; Q = {q["id"]: q for q in d["qs"]}
def setf(lst, old, new):
    for x in lst:
        if x["t"] == old: x["t"] = new; return x
    raise AssertionError(old)
setf(N["hl2a1"]["an"]["f"], "Unsafe replies reached 18% of prompts when safeguards were bypassed", "Unsafe replies reached up to 18% of prompts when safeguards were bypassed")
setf(N["hl2a1a"]["an"]["a"], "Human backup catches the crises the chatbot misses", "A human team alerted on detected risk can step in when needed")
setf(N["hl2"]["an"]["f"], "36% of surveyed psychologists saw patients grow dependent on chatbots", "36% of surveyed psychologists saw patients grow dependent, though few saw unhealthy use")
setf(N["hl2"]["an"]["a"], "Most mental-health chatbot use happens without clinical oversight", "Mental-health chatbot use often happens without clinical oversight")
setf(N["hl2"]["an"]["a"], "Therapists' observations reflect real patterns, not a few cases", "Therapists' observations point to a real pattern")
x = setf(N["hl0"]["an"]["a"], "Software predictions become hard limits on care in practice", "Software predictions become hard limits on care in practice"); x.pop("hit")
N["hl0"]["an"]["a"].append({"t": "One alleged misuse speaks for AI in health care generally", "hit": "hl1"})
setf(N["hl2a"]["an"]["a"], "People using chatbots would otherwise go without help", "Chatbot help is good enough to beat no help")
N["hl2a"]["an"]["a"].append({"t": "People using chatbots would otherwise go without help"})
o = "Does AI-supported mammography screening find more cancers without more false alarms?"
assert Q["hq1"]["q"] == o; Q["hq1"]["q"] = "Does AI-supported mammography find more cancers, with similar false-alarm rates?"
assert Q["hq1"]["moves"]["hl1a"] == "fits"; Q["hq1"]["moves"]["hl1a"] = "partly"
setf(N["hl2a1a"]["an"]["p"], "Supervised chatbots will be shown to help in more trials", "More trials will find supervised chatbots help")
for k in N:
    for part in ("a", "p", "f"):
        for y in N[k].get("an", {}).get(part, []): assert len(y["t"].split()) <= 15, (k, y["t"])
json.dump(d, open(P, "w"), indent=1, ensure_ascii=False); open(P, "a").write("\n"); print("ok")
