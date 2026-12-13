# Reviewer fixes for gen/v2_psychosis.py (Haiku content review, Dec 13, 2026). Do not re-run.
# Applied: 1, 3 (+ mirror 'overstated' flag on ps3), 6, 8, 9 (minus the q link: values end points can't take one), 10, 12, 13 (anatomies for critic replies ps1a, ps3a).
# Not applied:
#  2: "can't yet separate trigger, worsening and early sign" is supported by APA ("What remains unclear is whether these cases involve an
#     unrecognized vulnerability ..., acute AI-triggered episodes, or something else").
#  4: psq2 stays "leans": a blind second verdict (Haiku, not shown the level) also gave "leans yes" and "leans no" for psq4.
#     Basis now adds the Danish lead author's judgment and says plainly that cause isn't shown.
#  5: the Danish study is about AI chatbots (title: "Potentially Harmful Consequences of AI Chatbot Use Among Patients With Mental Illness");
#     PsyPost's "digital tools" refers to the same chatbots.
#  7: "Rare" is supported (APA: "relatively rare"; Vanderbilt authors: "remarkably few") and the critic reply ps3a concedes it.
# 11: the GPT-4o removal is sourced on ps2 (tc_4o_retired).
import json
P = "data/threads/psychosis.json"
d = json.load(open(P)); N = {n["id"]: n for n in d["nodes"]}; Q = {q["id"]: q for q in d["qs"]}
def fact(nid, old, new):
    xs = N[nid]["an"]["f"]; i = [x["t"] for x in xs].index(old); xs[i]["t"] = new
fact("ps1", "Many reported cases involve known risk factors", "Most Vanderbilt chatbot-linked cases involved symptoms already developing")
fact("ps3", "OpenAI's estimate implies over 99.9% of weekly users show no signs", "OpenAI counts about 0.07% of weekly users showing possible signs, hard to detect")
N["ps3"]["flags"] = [{"f": "overstated", "why": "OpenAI counts possible signs and says they are hard to detect, so 0.07% doesn't show that the other 99.9% have none."}]
old = "An independent 2026 study in JAMA Psychiatry found ChatGPT doesn't reliably respond safely to psychotic messages, though paid versions did better than free ones."
assert old in Q["psq4"]["basis"]
Q["psq4"]["basis"] = Q["psq4"]["basis"].replace(old, "An independent 2026 study in JAMA Psychiatry suggests ChatGPT doesn't reliably respond safely to psychotic messages, though paid versions tend to do better than free ones.")
assert Q["psq1"]["basis"].endswith(" No controlled studies yet.")
Q["psq1"]["basis"] = Q["psq1"]["basis"].replace(" No controlled studies yet.", " Experts say studies are still needed to tell vulnerability from AI-triggered episodes.")
Q["psq2"]["basis"] += " The Danish study's lead author says enough is known to call chatbot use risky for people with severe mental illness. Neither study can show cause."
Q["psq5"]["moves"] = {"ps3": "fits", "ps3a": "fits", "ps3a1": "partly"}
Q["psq2"]["moves"]["ps0"] = "partly"
N["ps2"]["an"]["a"][1]["t"] = "Companies have reason to fix this themselves"
N["ps1a"]["an"] = {
 "v": ["care for the vulnerable"],
 "vx": "Harm to people already ill counts as much as harm to the healthy.",
 "a": [{"t": "Worsening alongside chatbot use means the chatbot did some of the worsening"},
       {"t": "Doctors' notes capture most cases where chatbots play a part"}],
 "f": [{"t": "In Vanderbilt's records the chatbot amplified existing ideas in 18 of 28 cases", "q": "psq2"}],
 "ch": "Studies showing ill people's delusions worsen just as often without chatbot use."}
N["ps3a"]["an"] = {
 "v": ["care for the vulnerable", "safety"],
 "vx": "A product's safeguards should scale with how many people it reaches.",
 "a": [{"t": "OpenAI's 0.07% signals mostly reflect real cases"},
       {"t": "Safeguards sized to reach won't cost ordinary users much"}],
 "p": [{"t": "Without safeguards, cases will rise as chatbot use grows"}],
 "f": [{"t": "OpenAI estimates about 0.07% of weekly users show possible signs", "q": "psq3"},
       {"t": "17 of Vanderbilt's 28 chatbot-linked cases were first episodes"}],
 "ch": "Evidence that most flagged users weren't harmed by their chatbot use."}
for k in N:
    for part in ("a", "p", "f"):
        for x in N[k].get("an", {}).get(part, []):
            assert len(x["t"].split()) <= 15, (k, x["t"])
json.dump(d, open(P, "w"), indent=1, ensure_ascii=False); open(P, "a").write("\n")
print("fixed")
