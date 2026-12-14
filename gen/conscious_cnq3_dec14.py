"""Dec 14, 2026: conscious cnq3 (are more people crediting AI with feelings?) unknown -> leans no,
on the Sentience Institute's five-wave AIMS survey (released Dec 7, 2026) and repeated YouGov polls."""
# Review (Dec 14, 2026, Opus reviewer; Haiku not offered): 4 fixes applied (paper says sentience, CHI figures added, YouGov comparability, cn2 scope noted); cn2 text now says sentience.
# Idempotent.
import json, os
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SP = os.path.join(R, "data", "sources.json")
s = json.load(open(SP))
NEW = {
 "aims_2026": {"title": "Sentience Institute: People More Worried about AI and Care Less about AI Welfare Since 2021 (AIMS survey, 5 waves 2021 to 2026; Dec 7, 2026)",
   "url": "https://www.sentienceinstitute.org/press/aims-2026-press-release"},
 "aims_chi25": {"title": "Anthis, Pauketat et al.: Perceptions of Sentient AI and Other Digital Minds: Evidence from the AIMS Survey (CHI 2025)",
   "url": "https://dl.acm.org/doi/full/10.1145/3706598.3713329"},
 "yougov_consc25": {"title": "YouGov daily question: Will some AI systems eventually develop consciousness? (Apr 30, 2025; 3,516 US adults)",
   "url": "https://yougov.com/en-us/daily-results/20250430-dcf71-1"},
 "yougov_ai_apr26": {"title": "YouGov survey: AI (Mar 31 to Apr 2, 2026; 1,099 US adult citizens), question 24",
   "url": "https://d3nkl3psvxxpe9.cloudfront.net/documents/AI_poll_results_20260402.pdf"},
 "yougov_think_jul26": {"title": "YouGov survey: AI Thinking (Jul 16 to 20, 2026; 1,110 US adult citizens), question 3",
   "url": "https://ygo-assets-websites-editorial-emea.yougov.net/documents/AI_Thinking_poll_results.pdf"},
}
for k, v in NEW.items():
    s.setdefault(k, v)
json.dump(s, open(SP, "w"), indent=1, ensure_ascii=False); open(SP, "a").write("\n")

P = os.path.join(R, "data", "threads", "conscious.json")
d = json.load(open(P))
for q in d["qs"]:
    if q["id"] == "cnq3":
        q.update({
         "level": "leans",
         "says": "Leans no, in US surveys",
         "basis": "A 2026 paper on AI and consciousness says the public shows a growing readiness to credit AI with sentience, citing one-time surveys rather than repeated ones. Repeated US surveys don't show a lasting rise. The Sentience Institute, a nonprofit that studies the moral standing of AI, has asked the same questions of fresh national samples five times since 2021. Its CHI 2025 paper found a small rise from 2021 to 2023: average ratings on a 0 to 100 scale went from 34.3 to 36.8 for experiencing emotions and from 33.7 to 36.5 for having feelings. Its 2026 release, which gives no figures for these items, says they have since fallen back to 2021 levels, and that the share who think some current AIs are sentient held at about 17 to 18%. Three YouGov polls asking the same question found 7% to 11% saying some AI systems already have consciousness between April 2025 and July 2026; the polls differ in sample and the changes are within the margin of error. All of this covers only the United States, and it tests the claim of a rising trend, not the risks the move warns about.",
         "quality": "two repeated US survey series; one release gives no figures for its feelings questions",
         "change": "Later survey waves showing a sustained rise, or similar surveys outside the United States.",
         "src": ["consc_state", "aims_2026", "aims_chi25", "yougov_consc25", "yougov_ai_apr26", "yougov_think_jul26"],
         "indep": ["aims_2026", "yougov_consc25", "yougov_ai_apr26", "yougov_think_jul26"],
         "moves": {"cn2": "against"},
        })
for n in d["nodes"]:
    if n["id"] == "cn2":
        n["x"] = n["x"].replace("credit AI with feelings", "credit AI with sentience")
        n["body"] = [b.replace("credit AI with feelings", "credit AI with sentience") for b in n["body"]]
        for f in n["an"]["f"]:
            if f.get("q") == "cnq3":
                f["t"] = "A 2026 paper says more people credit AI with sentience"
json.dump(d, open(P, "w"), indent=1, ensure_ascii=False); open(P, "a").write("\n")
