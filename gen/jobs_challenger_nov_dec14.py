"""Dec 14, 2026: jobs thread: update Challenger AI-cited job-cut figures from through October to through November 2026.
Checked directly against Challenger, Gray & Christmas's November 2026 report (Dec 3, 2026): 20,992 AI-cited cuts in November
(28%), 142,393 year to date (about 21% of 692,510), total cuts down 41%. No separate reviewer pass (Haiku not offered)."""
# Idempotent.
import json, os
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = os.path.join(R, "data", "threads", "jobs.json")
S = os.path.join(R, "data", "sources.json")
REPL = [
 ("Employers also cited AI for 121,401 announced US job cuts through October 2026, more than double all of 2025",
  "Employers also cited AI for 142,393 announced US job cuts through November 2026, more than double all of 2025"),
 ("counted 121,401 announced US job cuts through October 2026 that employers attributed to AI, more than double the 54,836 attributed to it in all of 2025. That is about 20% of the 617,189 total cuts announced through October, and total announced cuts were down 44% from the same period in 2025. AI citations were 38,579 in May, about 40% of that month's cuts, and fell to 1,265 in October, under 3% of that month's cuts and the lowest monthly count of the year.",
  "counted 142,393 announced US job cuts through November 2026 that employers attributed to AI, more than double the 54,836 attributed to it in all of 2025. That is about 21% of the 692,510 total cuts announced through November, and total announced cuts were down 41% from the same period in 2025. AI citations were 38,579 in May, about 40% of that month's cuts, fell to 1,265 in October, the lowest monthly count of the year, then rose to 20,992 in November, 28% of that month's cuts."),
 ("Employers cited AI for 121,401 announced cuts through October 2026",
  "Employers cited AI for 142,393 announced cuts through November 2026"),
 ("Through October, employers cited AI for 121,401 announced cuts, about 20% of the 617,189 total and more than double all of 2025, including a record 38,579 in May, about 40% of that month's cuts. Total announced cuts were down 44% on 2025, and AI's share fell below 3% in October.",
  "Through November, employers cited AI for 142,393 announced cuts, about 21% of the 692,510 total and more than double all of 2025, including a record 38,579 in May, about 40% of that month's cuts. Total announced cuts were down 41% on 2025. AI's share fell below 3% in October, then rose to 28% in November, when Challenger said most AI-cited cuts came from outside tech."),
]
def fix(o):
    ch = False
    if isinstance(o, dict):
        for k, v in list(o.items()):
            if isinstance(v, str):
                nv = v
                for a, b in REPL: nv = nv.replace(a, b)
                if nv != v: o[k] = nv; ch = True
            elif isinstance(v, (dict, list)):
                if fix(v): ch = True
        if ch and "checked" in o: o["checked"] = "2026-12"
        if isinstance(o.get("src"), list) and "hcamag_challenger" in o["src"] and "challenger_nov26" not in o["src"]:
            o["src"].append("challenger_nov26")
    elif isinstance(o, list):
        for i, v in enumerate(o):
            if isinstance(v, str):
                nv = v
                for a, b in REPL: nv = nv.replace(a, b)
                if nv != v: o[i] = nv; ch = True
            elif fix(v): ch = True
    return ch
d = json.load(open(P)); fix(d)
json.dump(d, open(P, "w"), indent=1, ensure_ascii=False); open(P, "a").write("\n")
s = json.load(open(S))
s.setdefault("challenger_nov26", {"title": "Challenger, Gray & Christmas: November 2026 job cuts report (Dec 2026)", "url": "https://www.challengergray.com/blog/challenger-report-november-2026-job-cut-plans-rise-71/"})
json.dump(s, open(S, "w"), indent=1, ensure_ascii=False); open(S, "a").write("\n")
