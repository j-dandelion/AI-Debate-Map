"""Dec 14, 2026: labor lq3 (does AI data work pay better than workers' local alternatives?)
Moves from unknown to contested: a 2026 Kenya pay survey and a Latin America study point different ways by country."""
# Checked directly against WageIndicator's Kenya report and news story (2026) and the DiPLab Latin America
# article (HAL); no separate reviewer pass (Haiku not offered, end of run).
# Idempotent.
import json, os
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = os.path.join(R, "data", "threads", "labor.json")
S = os.path.join(R, "data", "sources.json")
d = json.load(open(P))
for q in d["qs"]:
    if q["id"] == "lq3":
        q.update({
         "level": "contested",
         "says": "Contested; it depends on the country, and the surveys are small",
         "basis": "A 2026 WageIndicator survey of 57 members of Kenya's Data Labelers Association found that most earned at least the minimum wage for similar jobs, adjusted for hours, but only one in five women and one in four men said their pay covered living costs; no women and only two in ten men reached the survey's living-cost benchmark. A study of data workers in Venezuela, Argentina and Brazil, surveyed in 2021 to 2023, found that in Venezuela even the smallest tasks paid in dollars compared favourably with local wages. Neither study is representative of all data workers.",
         "quality": "one small member survey in Kenya and one larger regional study with older data",
         "change": "Representative pay surveys of data workers in several countries, compared with similar local jobs.",
         "src": ["kenya", "wageindicator_kenya26", "diplab_latam"],
         "checked": "2026-12",
        })
json.dump(d, open(P, "w"), indent=1, ensure_ascii=False); open(P, "a").write("\n")
s = json.load(open(S))
s.setdefault("wageindicator_kenya26", {"title": "WageIndicator Foundation (Tijdens and Bhattacharya): Work and Wages of Data Workers in Kenya (Sep 2026)", "url": "https://wageindicator.org/what-we-do/publications/2026/data-labelers-kenya"})
s.setdefault("diplab_latam", {"title": "DiPLab: The digital labour of artificial intelligence in Latin America: Argentina, Brazil and Venezuela", "url": "https://cnrs.hal.science/hal-04935984/document"})
json.dump(s, open(S, "w"), indent=1, ensure_ascii=False); open(S, "a").write("\n")
