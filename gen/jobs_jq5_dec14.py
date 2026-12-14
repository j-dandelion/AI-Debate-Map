"""Dec 14, 2026: jobs jq5 (do layoffs blamed on AI reflect what AI is actually doing?)
unknown -> contested, on a workforce-data comparison of AI-layoff firms with matched peers and the OECD's 2026 employer survey."""
# Review (Dec 14, 2026, Opus reviewer; Haiku not offered): 3 fixes applied (OECD employer countries, Revelio share wording, workforce wording) plus 3 optional (slower AI growth, minor-role share, quality line).
# Idempotent.
import json, os
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SP = os.path.join(R, "data", "sources.json")
s = json.load(open(SP))
NEW = {
 "revelio_scapegoat26": {"title": "Revelio Labs: Is AI Just a Scapegoat For Layoffs? (Aug 2026)",
   "url": "https://www.reveliolabs.com/news/ai-and-work/is-ai-just-a-scapegoat-for-layoffs"},
 "oecd_aiemploy26": {"title": "OECD: The employment impact of AI, evidence from the 2026 OECD AI Surveys of Employers and Workers (Dec 2026)",
   "url": "https://www.oecd.org/en/publications/the-employment-impact-of-ai_2d7de510-en/full-report.html"},
}
for k, v in NEW.items():
    s.setdefault(k, v)
json.dump(s, open(SP, "w"), indent=1, ensure_ascii=False); open(SP, "a").write("\n")

P = os.path.join(R, "data", "threads", "jobs.json")
d = json.load(open(P))
for q in d["qs"]:
    if q["id"] == "jq5":
        q.update({
         "level": "contested",
         "says": "Contested; for some firms yes, for many no",
         "basis": "AI-cited cuts are employers' stated reasons. Oxford Economics suspected some firms were presenting layoffs as good news, and a Lightcast economist said labor data doesn't show mass replacement. A 2026 Gartner survey found 21% of service and support leaders had cut agents because of AI, and only 7% had rehired. Revelio Labs, a workforce-data firm, compared companies that publicly blamed layoffs on AI with matched industry peers: as a group they had cut other roles more and held about twice the peers' share of AI staff, though they grew AI roles more slowly than peers (11% against 13%). Roughly half had shifted their workforces toward AI, but nearly half had shrunk their overall workforces or cut AI staff beforehand and now trail their industries in AI adoption. The analysis, done with an investor research firm, is not peer reviewed. In the OECD's 2026 survey of employers in 11 countries, 11% of AI-adopting employers had cut headcount in the past year; by their own account, 9% of those said AI played a major role and another 24% a minor one. That survey covers all cuts at those employers, not only cuts blamed on AI.",
         "quality": "one workforce-data firm's comparison and one large employer survey, plus an industry survey and analyst commentary",
         "src": ["oxford_fortune", "hcamag_challenger", "gartner_rehire", "revelio_scapegoat26", "oecd_aiemploy26"],
         "indep": ["revelio_scapegoat26", "oecd_aiemploy26"],
        })
json.dump(d, open(P, "w"), indent=1, ensure_ascii=False); open(P, "a").write("\n")
