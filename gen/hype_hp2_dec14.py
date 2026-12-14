"""Dec 14, 2026: hype hp2 now reflects that several company reports, not one, describe state-linked groups using AI agents (see hyq5)."""
# Wording follows the reviewed hyq5 basis (Dec 14, 2026).
# Idempotent.
import json, os
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = os.path.join(R, "data", "threads", "hype.json")
d = json.load(open(P))
OLD = "a company-reported case of a state-backed group using an AI agent for cyber-espionage suggests"
NEW = "company reports from Anthropic and Microsoft of state-linked groups using AI agents for spying or data theft suggest"
def walk(n):
    for x in n:
        if isinstance(x, dict):
            if x.get("id") == "hp2":
                x["x"] = x["x"].replace(OLD, NEW)
                x["body"] = [b.replace(OLD, NEW) for b in x["body"]]
                for k in ("ms_storm0940_26",):
                    if k not in x["src"]:
                        x["src"].append(k)
                x["checked"] = "2026-12"
            walk(x.get("n", []))
walk(d["nodes"])
json.dump(d, open(P, "w"), indent=1, ensure_ascii=False); open(P, "a").write("\n")
