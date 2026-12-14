# Body fix flagged by Dec 13 reviewers: south gs1's "cheap open models have helped it spread"
# had no stated source. Microsoft's January 2026 report (ms_h2_2025, already in gs1's src and
# used the same way in race rc3a1a) says DeepSeek, an open-source Chinese model, was gaining in Africa.
import json
f='data/threads/south.json'
s=open(f).read(); o=s
NEW="and Microsoft reported in January 2026 that DeepSeek, an open-source Chinese model, was gaining popularity in Africa"
s=s.replace("and that cheap open models have helped it spread","and that Microsoft reported in January 2026 that DeepSeek, an open-source Chinese model, was gaining popularity in Africa")
s=s.replace("and cheap open models have helped it spread",NEW)
if s!=o: json.loads(s); open(f,'w').write(s)
# Idempotent.
