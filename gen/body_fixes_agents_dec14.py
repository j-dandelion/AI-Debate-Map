# Body fixes flagged by Dec 13 reviewers: aq3a's Meta figure is Meta's own report; aq3a1's
# 57.1% is the same measure as the 78.6% (attack success by the 200th try), with safeguards on.
# aq2b (transposition date) and aq4 (FBI ARTEX source) were already fixed earlier.
import json
f='data/threads/agents.json'
s=open(f).read(); o=s
for a,b in [
 ("Meta's guardrail tools cut attack success on a public benchmark from 17.6% to 1.75%.","Meta reported that its own guardrail tools cut attack success on a public benchmark from 17.6% to 1.75%."),
 ("78.6% by the 200th without safeguards, and 57.1% with them.","78.6% by the 200th without safeguards, and 57.1% by the 200th with them."),
]:
    if b not in s: s=s.replace(a,b)
if s!=o: json.loads(s); open(f,'w').write(s)
# Idempotent.
