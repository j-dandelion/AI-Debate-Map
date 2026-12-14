"""Dec 14, 2026: career crq2 (is AI the main cause of the early-career decline?)
Stays unknown; adds the firm-level adoption studies and the LSE remote-work study (wording reviewed for jobs jq3)."""
# Wording reuses the reviewed jq3 text (Dec 14, 2026); sources added there.
# Idempotent.
import json, os
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = os.path.join(R, "data", "threads", "career.json")
d = json.load(open(P))
for q in d["qs"]:
    if q["id"] == "crq2":
        q.update({
         "says": "Unknown; AI, interest rates and remote work all have support",
         "basis": "The researchers who found the decline say AI isn't its only cause; with the broadest controls, the drop in AI-exposed jobs is significant only from 2024. A Census study ties up to a quarter of the wider early-career decline to interest-rate shocks. The Census paper also finds an immediate drop in young hires in the most exposed industries after ChatGPT's release, and the Stanford note finds those jobs less sensitive to rates than average. Two firm-level working papers, from Harvard and from Stanford and King's College London, find that firms adopting generative AI shift their workforces away from junior staff relative to similar firms. A London School of Economics working paper finds that once exposure to remote work is accounted for, the link between AI exposure and a smaller junior share of new hires largely fades. No study yet weighs all of these causes together.",
         "quality": "large working papers and one Census study that each test some causes, not all together",
         "change": "Studies separating AI from rates, remote work and the wider hiring slowdown.",
         "src": ["canaries_rates26", "census_early26", "npr_grads26", "hosseini_senior26", "chandar_41c26", "cep_brokenladder26"],
        })
json.dump(d, open(P, "w"), indent=1, ensure_ascii=False); open(P, "a").write("\n")
