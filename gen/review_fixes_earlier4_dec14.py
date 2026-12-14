"""Dec 14, 2026: reviewer fixes for fq5 and agtq3 (updated earlier today without a reviewer pass)."""
# Review (Dec 14, 2026, Opus reviewer; Haiku not offered): 2 fixes, 4 optional; hp2 and fdq6 checked out.
# Adopted both fixes and three optional changes (household scams, self-reported controls, softer inference,
# "security product"). Not adopted: an fdq6 clause on the remaining 1,848 decisions, not checked directly.
# Idempotent.
import json, os
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
T = os.path.join(R, "data", "threads")
REPL = {
 "fakes.json": [
  ("found that 12% of scams people said cost them money in 2025 included AI or a deepfake, and that only 13% of victims reported to the FTC or federal law enforcement.",
   "found that 12% of scams that people said cost them or their household money in 2025 included AI or a deepfake, and that only 13% of those scams were reported to the FTC or federal law enforcement."),
 ],
 "agents.json": [
  ("Two sources without a product to sell", "Two sources without a security product to sell"),
  ("In an April 2026 survey of security leaders by Enterprise Technology Research,", "In an April 2026 survey of 517 enterprise technology leaders by Enterprise Technology Research,"),
  ("and 69% had emergency controls such as", "and 69% reported emergency controls such as"),
  ("organizations that choose to report are likely the better prepared.", "organizations that choose to report may be the better prepared."),
 ],
}
def fix(o, pairs):
    if isinstance(o, dict):
        for k, v in o.items():
            if isinstance(v, str):
                for a, b in pairs: v = v.replace(a, b)
                o[k] = v
            else: fix(v, pairs)
    elif isinstance(o, list):
        for i, v in enumerate(o):
            if isinstance(v, str):
                for a, b in pairs: v = v.replace(a, b)
                o[i] = v
            else: fix(v, pairs)
for f, pairs in REPL.items():
    p = os.path.join(T, f); d = json.load(open(p)); fix(d, pairs)
    json.dump(d, open(p, "w"), indent=1, ensure_ascii=False); open(p, "a").write("\n")
