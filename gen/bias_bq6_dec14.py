"""Dec 14, 2026: bias bq6 (are AI hiring tools less biased than the people they replace?)
unknown -> contested, on three 2026 studies that compare AI and human screening of the same applicants."""
# Review (Dec 14, 2026, Opus reviewer; Haiku not offered): 3 fixes applied (design wording, Monash setting, audit line); country and interview counts left out as unverified here.
# Idempotent.
import json, os
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SP = os.path.join(R, "data", "sources.json")
s = json.load(open(SP))
NEW = {
 "barbareschi_hire26": {"title": "Barbareschi et al. (Tilburg University): Humans, Generative AI, and Disparities in Access to Employment (working paper, Nov 2026)",
   "url": "https://silviabarbareschi.github.io/Files/HumansGenerativeAIandDisparities.pdf"},
 "avery_asynch26": {"title": "Avery, Ip, Leibbrandt and Vecci: A Brave New World of Hiring: a natural field experiment on asynchronous interviews and AI assessment (Monash working paper, 2026)",
   "url": "https://www.monash.edu/__data/assets/pdf_file/0009/4296042/wp05-26.pdf"},
 "kaya_facct26": {"title": "Kaya and Bogers: Human, Algorithm, or Both? Gender Bias in Human-Augmented Recruiting (FAccT 2026)",
   "url": "https://dl.acm.org/doi/10.1145/3805689.3806756"},
}
for k, v in NEW.items():
    s.setdefault(k, v)
json.dump(s, open(SP, "w"), indent=1, ensure_ascii=False); open(SP, "a").write("\n")

P = os.path.join(R, "data", "threads", "bias.json")
d = json.load(open(P))
for q in d["qs"]:
    if q["id"] == "bq6":
        q.update({
         "level": "contested",
         "says": "Contested; it depends on the tool and the setting",
         "basis": "Three 2026 studies now compare AI and human screening on the same job platform or applicant pool, and they point different ways. On an Italian hospitality job platform that moved screening to a large language model in 2025, human screeners shortlisted applicants with immigrant-sounding names 27% less often than similar applicants; the AI cut that penalty by 63% and also removed an age penalty, though employers' own hiring decisions brought the age penalty back. In a field experiment by Monash University economists with over 3,000 applicants, a commercial AI tool for scoring recorded interviews rated women and minority applicants higher than professional recruiters did, and its scores better predicted later employment. On a recruitment platform studied for a fairness conference, recruiters searching on their own produced fairer gender lists than the AI matching alone, and a mix of both was fairest. The first two are working papers, not yet peer reviewed, and neither the Italian platform nor the unnamed tool's maker is an independent party. The 2026 resume audit on the map tests models alone, comparing an older model's tilt with classic studies of human recruiters.",
         "quality": "three studies comparing AI and human screening in different settings, two not yet peer reviewed",
         "change": "More head-to-head studies across other tools, countries and jobs, or replications of these three.",
         "src": ["llm_hire_audit26", "barbareschi_hire26", "avery_asynch26", "kaya_facct26"],
         "indep": ["barbareschi_hire26", "avery_asynch26", "kaya_facct26"],
        })
json.dump(d, open(P, "w"), indent=1, ensure_ascii=False); open(P, "a").write("\n")
