"""Dec 14, 2026: aiart aaq5 (do licensed AI models pay contributors meaningful amounts?)
Stays unknown; adds reported payment amounts from contributor submissions to the UK competition regulator, Adobe's fourth yearly bonus and Wirestock's stated payouts."""
# Checked directly against the Adobe FAQ (updated Sep 16, 2026), the CMA contributor responses PDF (Mar 2026)
# and TechCrunch (May 14, 2026); no separate reviewer pass (Haiku not offered, end of run).
# Idempotent.
import json, os
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = os.path.join(R, "data", "threads", "aiart.json")
S = os.path.join(R, "data", "sources.json")
d = json.load(open(P))
for q in d["qs"]:
    if q["id"] == "aaq5":
        q.update({
         "says": "Unknown; reported payments range from a few dollars to a few hundred a year",
         "basis": "Adobe says it has paid eligible Stock contributors a yearly bonus four years running, at its discretion, with no published amounts and nothing promised for future years. In submissions published by the UK competition regulator in March 2026, two contributors reported Adobe bonuses of $286.70 and $225.47 for 2025, and one reported a single $5.35 payment from Shutterstock's AI contributor fund. Wirestock's chief executive told TechCrunch it has paid $15 million to contributors and has more than 700,000 creators signed up, without saying how the money is spread. Getty says it shares revenue each year but gives no percentage. No source shows what a typical contributor receives.",
         "quality": "company statements and a few contributors' own accounts; no survey of payments",
         "change": "A survey or company data showing what typical contributors receive for training use.",
         "src": ["adobe_firefly_bonus", "cma_contrib26", "techcrunch_wirestock26", "getty_share", "getty_aiwire"],
        })
json.dump(d, open(P, "w"), indent=1, ensure_ascii=False); open(P, "a").write("\n")
s = json.load(open(S))
s.setdefault("cma_contrib26", {"title": "UK Competition and Markets Authority: contributor responses to the interim report, Getty Images and Shutterstock merger (Mar 2026)", "url": "https://assets.publishing.service.gov.uk/media/69c67283cdfd19de13d0f794/Contributor_responses_to_the_interim_report_27_March_2026.pdf"})
s.setdefault("techcrunch_wirestock26", {"title": "TechCrunch: Wirestock raises $23M to supply creative multimodal data to AI labs (May 2026)", "url": "https://techcrunch.com/2026/05/14/wirestock-raises-23m-to-supply-multi-modal-data-to-ai-labs/"})
json.dump(s, open(S, "w"), indent=1, ensure_ascii=False); open(S, "a").write("\n")
