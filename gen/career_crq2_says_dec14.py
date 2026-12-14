# Dec 14, 2026: crq2 ("Is AI the main cause...?") vs jobs jq3 ("Is AI the cause...?").
# Checked directly against both questions' bases: jq3 is contested because good studies disagree on
# whether AI is a cause at all; crq2 asks which cause matters most, and no study yet weighs AI, interest
# rates and remote work together, so crq2 stays unknown (limited evidence on the relative size).
# Only the short verdict is reworded so the two read as consistent; no evidence changes.
import json
p = "data/threads/career.json"
t = json.load(open(p))
for q in t["qs"]:
    if q["id"] == "crq2":
        q["says"] = "Unknown which cause matters most; AI, interest rates and remote work all have support"
open(p, "w").write(json.dumps(t, indent=1, ensure_ascii=False) + "\n")
# Idempotent.
