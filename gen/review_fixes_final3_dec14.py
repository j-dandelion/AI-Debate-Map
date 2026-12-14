"""Dec 14, 2026: reviewer fixes for aaq5, lq3 and the Challenger November update."""
# Review (Dec 14, 2026, Opus reviewer; Haiku not offered): 4 fixes, 2 optional.
# Adopted: aaq5 dates only the dated bonus; Challenger wording matches its "not just technology companies";
# aaq5 says line names the one-off payment; lq3 says it compares with minimum wage, not actual alternatives.
# Reviewer found the hours-adjusted minimum-wage and living-tariff figures missing from the September report;
# they are in WageIndicator's June 2026 news story on preliminary results, so that story is now cited and
# the text says the figures are preliminary.
# Idempotent.
import json, os
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
T = os.path.join(R, "data", "threads")
S = os.path.join(R, "data", "sources.json")
def load(n): return json.load(open(os.path.join(T, n)))
def save(n, d):
    p = os.path.join(T, n); json.dump(d, open(p, "w"), indent=1, ensure_ascii=False); open(p, "a").write("\n")
d = load("aiart.json")
for q in d["qs"]:
    if q["id"] == "aaq5":
        q["says"] = "Unknown; reported payments range from a one-off $5 to a few hundred dollars a year"
        q["basis"] = q["basis"].replace("two contributors reported Adobe bonuses of $286.70 and $225.47 for 2025,",
                                        "two contributors reported Adobe bonuses of $286.70 (September 2025) and $225.47,")
save("aiart.json", d)
d = load("labor.json")
for q in d["qs"]:
    if q["id"] == "lq3":
        q["basis"] = ("A 2026 WageIndicator survey of 57 members of Kenya's Data Labelers Association compared pay with the minimum wage, not with workers' actual alternatives. "
                      "Its preliminary results found that, adjusted for hours, most earned at least the minimum wage for similar jobs, but no women and only two in ten men reached its living-cost benchmark. "
                      "In the final report, women's average monthly pay was below Nairobi's minimum wage for comparable jobs and men's slightly above, and only one in five women and one in four men said their pay covered living costs. "
                      "A study of data workers in Venezuela, Argentina and Brazil, surveyed in 2021 to 2023, found that in Venezuela even the smallest tasks paid in dollars compared favourably with local wages. "
                      "Neither study is representative of all data workers.")
        if "wageindicator_kenya_prelim26" not in q["src"]: q["src"].insert(2, "wageindicator_kenya_prelim26")
save("labor.json", d)
d = load("jobs.json")
s_old = "when Challenger said most AI-cited cuts came from outside tech."
s_new = "when Challenger noted that AI-cited cuts came from consumer products makers and insurers, not just tech companies."
txt = json.dumps(d, ensure_ascii=False)
if s_old in txt: d = json.loads(txt.replace(s_old, s_new))
save("jobs.json", d)
s = json.load(open(S))
s.setdefault("wageindicator_kenya_prelim26", {"title": "WageIndicator: Life After Meta, preliminary survey results on data workers in Kenya (Jun 2026)", "url": "https://wageindicator.org/what-we-do/news-stories/meta-data-workers-kenya-survey"})
json.dump(s, open(S, "w"), indent=1, ensure_ascii=False); open(S, "a").write("\n")
