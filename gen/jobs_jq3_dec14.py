"""Dec 14, 2026: jobs jq3 (is AI the cause of the early-career decline?)
unknown -> contested, on 2025-2026 firm-level studies of AI adoption and junior hiring, plus a study pointing to remote work."""
# Review (Dec 14, 2026, Opus reviewer; Haiku not offered): 2 fixes applied (foreign affiliates vs matched controls, junior share of new hires) plus 1 optional (LSE design note).
# Idempotent.
import json, os
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SP = os.path.join(R, "data", "sources.json")
s = json.load(open(SP))
NEW = {
 "hosseini_senior26": {"title": "Hosseini and Lichtinger (Harvard): Generative AI as Seniority-Biased Technological Change (SSRN working paper, revised Dec 2026)",
   "url": "https://papers.ssrn.com/sol3/papers.cfm?abstract_id=5425555"},
 "chandar_41c26": {"title": "Chandar and Klein Teeselink (Stanford, King's College London): How Does AI Change Labor Demand? Evidence from 41 Countries (working paper, Nov 2026)",
   "url": "https://digitaleconomy.stanford.edu/app/uploads/2026/11/Does-AI-Change-Labor-Demand.pdf"},
 "cep_brokenladder26": {"title": "LSE Centre for Economic Performance: The broken ladder: AI, remote work, and early-career hiring (discussion paper 2193, May 2026)",
   "url": "https://cep.lse.ac.uk/pubs/download/dp2193.pdf"},
}
for k, v in NEW.items():
    s.setdefault(k, v)
json.dump(s, open(SP, "w"), indent=1, ensure_ascii=False); open(SP, "a").write("\n")

P = os.path.join(R, "data", "threads", "jobs.json")
d = json.load(open(P))
for q in d["qs"]:
    if q["id"] == "jq3":
        q.update({
         "level": "contested",
         "says": "Contested; adopting firms tilt away from juniors, but other causes compete",
         "basis": "The Stanford authors say their data can't show how much of the decline AI caused, and some trends start before wide AI use. Danish data shows the drop in AI-exposed occupations but not at the firms adopting AI. Two firm-level studies do find a shift at adopting firms. Using US resume data, Harvard economists found that after firms adopt generative AI, their junior employment falls relative to senior employment compared with non-adopters, mainly through slower hiring. Across 41 countries, Stanford and King's College London economists found that foreign affiliates of adopting companies cut the junior share of their workforce by 1.9 percentage points relative to similar non-adopters by March 2026, mostly by adding senior staff; the drop in junior jobs itself was not statistically significant. A London School of Economics study found that once exposure to remote work is accounted for, the link between AI exposure and a smaller junior share of new hires largely fades, while remote work still predicts the decline. It uses occupation-level AI exposure rather than firm adoption, so it does not directly test the two adoption studies. All three are working papers, and the two adoption studies infer adoption from job postings.",
         "quality": "several large working papers using different designs, which disagree on how much is AI",
         "change": "Peer-reviewed firm-level studies that agree, or evidence separating AI from remote work and interest rates.",
         "src": ["canaries", "humlum", "hosseini_senior26", "chandar_41c26", "cep_brokenladder26"],
         "indep": ["humlum", "hosseini_senior26", "chandar_41c26", "cep_brokenladder26"],
        })
json.dump(d, open(P, "w"), indent=1, ensure_ascii=False); open(P, "a").write("\n")
