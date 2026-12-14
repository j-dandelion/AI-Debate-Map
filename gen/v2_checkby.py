# Approach v2: check-by months for every prediction question (spec section 4: "Each prediction verdict names what
# to watch and a check-by date"). Proposed Dec 14, 2026 from each question's basis and 'change' fields; 45 have no dated
# trigger and use June 2027. Idempotent: sets q["by"] from the table below.
import json, os
BY = json.load(open(os.path.join(os.path.dirname(__file__), "v2_checkby.json")))
n = 0
for f in sorted(os.listdir("data/threads")):
    p = f"data/threads/{f}"; d = json.load(open(p)); ch = False
    for q in d.get("qs", []):
        if q["kind"] == "prediction":
            b = BY[q["id"]]["by"]
            if q.get("by") != b:
                # keep 'by' just after 'checked' for readable diffs
                items = list(q.items()); q.clear()
                for k, v in items:
                    if k != "by": q[k] = v
                    if k == "checked": q["by"] = b
                if "by" not in q: q["by"] = b
                ch = True; n += 1
    if ch: json.dump(d, open(p, "w"), indent=1, ensure_ascii=False); open(p, "a").write("\n")
print("set", n)
