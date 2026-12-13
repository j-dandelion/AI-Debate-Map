# Reviewer fixes for gen/v2_kids.py (Haiku, Dec 13, 2026). Do not re-run.
# Applied 1, 2, 3, 5. Declined 4 (the values list has no "learning" value; adding one needs the owner).
# Blind second verdict on kq3 (Haiku, level hidden): leans yes, agrees.
import json
P = "data/threads/kids.json"; d = json.load(open(P)); N = {n["id"]: n for n in d["nodes"]}; Q = {q["id"]: q for q in d["qs"]}
Q["kq2"]["basis"] = "The study cited here, an MIT Media Lab preprint, split 54 adults into three groups. Those who wrote essays with ChatGPT showed the weakest brain connectivity and struggled to quote their own work. It tested adults, not children."
Q["kq3"]["basis"] = "In the World Economic Forum's Future of Jobs Report 2025, drawing on data from over 1,000 companies, employers expected technology skills in AI, big data, networks and cybersecurity to see the fastest growth in demand, alongside human skills such as analytical thinking."
Q["kq3"]["quality"] = "employers' expectations in one report, not measurements; says nothing about what age to start"
f = N["kd2"]["an"]["f"][0]; assert f["t"].startswith("Employers expect AI skills"); f["t"] = "Employers expect technology skills, AI among them, to grow fastest in demand"
N["kd1a1a"]["an"] = {"v": ["truth", "access"],
 "vx": "Judge a tool by what it changes, not by its presence in a tragedy.",
 "a": [{"t": "The right comparison is the other options a struggling teenager had"},
       {"t": "Rules made ahead of the research may take away help"}],
 "f": [{"t": "Effects in chatbot studies change with what they're compared against"}],
 "ch": "A study showing at-risk teens fare worse with chatbots than with their real alternatives."}
Q["kq1"]["moves"]["kd1a1a"] = "fits"
for k in N:
    for part in ("a", "p", "f"):
        for x in N[k].get("an", {}).get(part, []): assert len(x["t"].split()) <= 15, (k, x["t"])
json.dump(d, open(P, "w"), indent=1, ensure_ascii=False); open(P, "a").write("\n"); print("fixed")
