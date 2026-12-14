# Dec 14, 2026: anatomy for the okay debate's opening question, the last move without one.
# Written in the style of the other question openings (wl0, mc0, cn0). Idempotent.
import json
P = "data/threads/okay.json"
d = json.load(open(P))
for n in d["nodes"]:
    if n["id"] == "ok0" and "an" not in n:
        n["an"] = {"v": ["autonomy", "truth", "creativity"],
                   "vx": "Turns on what the work is for: building a skill, selling judgment, or making.",
                   "a": [{"t": "The same use of AI can be fine in one setting and wrong in another", "shared": True}],
                   "ch": "Clear rules from schools, employers and art communities."}
json.dump(d, open(P, "w"), indent=1, ensure_ascii=False); open(P, "a").write("\n")
print("ok")
