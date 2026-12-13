# Review fixes for hype v2 (Haiku content review + blind verdict, Dec 13).
# Blind verdict: hyq1 leans (not settled): Hinton's motive is his own account and there's no survey; followed.
# Agreed on hyq2-hyq5. Applied 1-13 (13 as a small text fix to hp2's summary and body). Declined 14 (schema:
# "unknown" is a level, `p` is predictions, values come from the fixed list).
import json
P = "data/threads/hype.json"; d = json.load(open(P)); N = {n["id"]: n for n in d["nodes"]}; Q = {q["id"]: q for q in d["qs"]}
def rep(s, a, b):
    assert a in s, a; return s.replace(a, b)
q = Q["hyq1"]; q.update({"level": "leans", "says": "Leans yes"})
q["basis"] = rep(q["basis"], "Geoffrey Hinton left Google to speak freely", "Geoffrey Hinton said he left Google to speak freely")
q["quality"] = "public statements, not a survey of who warns and why"
q = Q["hyq2"]; q["q"] = "Do big AI companies use capture tactics in AI policy debates?"; q["moves"]["hp1a"] = "partly"
q = Q["hyq3"]; q["q"] = "Was existing law enough for sexual deepfakes?"; q["says"] = "Leans no"
q["basis"] = rep(q["basis"], "Congress passed the TAKE IT DOWN Act in May 2025", "the TAKE IT DOWN Act was signed into law on May 19, 2025")
q["basis"] = rep(q["basis"], " This is one kind of harm.", "")
Q["hyq5"]["basis"] = rep(Q["hyq5"]["basis"], "by a state-backed group using its own model.", "by a state-backed group using an AI agent.")
Q["hyq6"]["moves"].pop("hp0")
A = lambda k: N[k]["an"]
A("hp2a1")["f"][1]["t"] = "A 2025 law set a 48-hour removal duty, enforced from May 2026"
A("hp0")["f"][0]["t"] = "In a 2026 essay, Anthropic's chief urged slowing, not stopping, capability gains"
A("hp0")["a"][0]["t"] = "Warnings are partly driven by people who profit from them"
A("hp0")["vx"] = "Question the motives of those who profit from a warning."
A("hp2a")["a"][0]["t"] = "Existing law covers many of today's AI harms"
A("hp2")["a"][0].pop("hit")
old = "real incidents, like a state-backed group using an AI agent for cyber-espionage, show the capabilities are already dangerous"
new = "a company-reported case of a state-backed group using an AI agent for cyber-espionage suggests the capabilities are already dangerous"
N["hp2"]["x"] = rep(N["hp2"]["x"], "And real incidents, like a state-backed group using an AI agent for cyber-espionage, show", "And a company-reported case of a state-backed group using an AI agent for cyber-espionage suggests")
N["hp2"]["body"] = [p.replace(old, new) for p in N["hp2"]["body"]]
assert any(new in p for p in N["hp2"]["body"])
print(N["hp2"]["x"])
for k in N:
    for part in ("a", "p", "f"):
        for x in N[k].get("an", {}).get(part, []): assert len(x["t"].split()) <= 15, (k, x["t"])
json.dump(d, open(P, "w"), indent=1, ensure_ascii=False); open(P, "a").write("\n"); print("ok")
