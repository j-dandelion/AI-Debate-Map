# Approach v2: verdicts and anatomies for career. Figures from the existing reviewed bodies.
import json
P = "data/threads/career.json"; d = json.load(open(P)); N = {n["id"]: n for n in d["nodes"]}
Q = lambda **k: dict(checked="2026-12", **k)
d["qs"] = [
 Q(id="crq1", kind="facts", q="Is early-career employment down in the jobs most exposed to AI?", level="leans", says="Leans yes",
   basis="Stanford researchers found employment for 22- to 25-year-olds in the most AI-exposed jobs about 19% below where it would otherwise be. In the same data, where AI works alongside people rather than automating tasks, employment is flat or rising.",
   quality="one large payroll study, with follow-up checks", change="Later data showing the gap closing.",
   src=["canaries", "canaries_rates26"], indep=["canaries"], moves={"cr1": "fits", "cr1a1": "fits", "cr2": "partly", "cr1b": "partly"}),
 Q(id="crq2", kind="facts", q="Is AI the main cause of the early-career decline?", level="unknown", says="Unknown",
   basis="The researchers who found the decline say AI isn't its only cause; with the broadest controls, the drop in AI-exposed jobs is significant only from 2024. A Census study ties up to a quarter of the wider early-career decline to interest-rate shocks.",
   change="Studies separating AI from rates and the wider hiring slowdown.", src=["canaries_rates26", "census_early26", "npr_grads26"],
   moves={"cr1b": "fits", "cr1": "partly"}),
 Q(id="crq3", kind="facts", q="Do recent computer science graduates still do well in the job market?", level="contested", says="Mixed",
   basis="New York Fed data show recent computer science graduates with about 7% unemployment, among the highest of any major, yet some of the highest starting salaries and rarely in jobs that don't need their degree. Computer science enrollment fell in 2025.",
   quality="one central-bank dataset showing both", change="Newer graduate data moving clearly one way.",
   src=["nyfed_cs", "cs_enroll"], indep=["nyfed_cs"], moves={"cr1": "partly", "cr1a": "partly"}),
 Q(id="crq4", kind="prediction", q="Will firms cut junior hiring enough to thin the path to expertise?", level="unknown", says="Unknown",
   basis="Early-career employment in AI-exposed jobs is already down. Amazon Web Services' CEO called replacing juniors with AI 'the dumbest thing I've ever heard'; what firms do over years isn't yet measured.",
   change="Hiring data on junior roles over several years.", src=["canaries", "garman_juniors"], moves={"cr1a1": "fits", "cr1a1a": "fits"}),
 Q(id="crq5", kind="prediction", q="Will AI taking some tasks in a job lead to fewer jobs?", level="unknown", says="Unknown",
   basis="If AI does the routine part of several people's work, a company may need fewer of them; no source on the map measures how often that happens.",
   change="Firm-level studies of headcount after partial automation.", src=["canaries"], moves={"cr2a": "fits", "cr2": "partly"}),
]
for k, q in {"cr1b": "crq2", "cr2a": "crq5", "cr1a1a": "crq4"}.items(): N[k]["q"] = q
N["cr1a1a"]["flags"] = [{"f": "narrow", "why": "The evidence is one executive's view, from a company that sells AI tools."}]
def an(k, v, vx, a, f, ch, p=None):
    N[k]["an"] = {"v": v, "vx": vx, "a": a, "f": f, "ch": ch}
    if p: N[k]["an"]["p"] = p
an("cr1", ["livelihood", "care for the vulnerable"], "Young people need a way in.",
   [{"t": "Skills no longer protect beginners", "hit": "cr1a"}, {"t": "AI is the main cause of the drop", "hit": "cr1b"}],
   [{"t": "Early-career employment in exposed jobs about 19% below trend", "q": "crq1"},
    {"t": "Recent CS graduates: about 7% unemployment", "q": "crq3"}],
   "Early-career hiring in exposed jobs recovering.")
an("cr1a", ["livelihood", "progress"], "Skills still pay; the bar moves.",
   [{"t": "Beginners can still build skills on the job", "hit": "cr1a1"}],
   [{"t": "CS graduates earn some of the highest starting salaries", "q": "crq3"}],
   "Pay for skilled graduates falling.")
an("cr1a1", ["livelihood", "progress"], "Expertise needs years of practice.",
   [{"t": "Firms will stop hiring beginners", "hit": "cr1a1a"}],
   [{"t": "Early-career employment in exposed jobs is already down", "q": "crq1"}],
   "Firms keeping junior hiring steady.")
an("cr1a1a", ["progress"], "Juniors are an investment.",
   [{"t": "Firms will follow leaders who say keep hiring juniors"}],
   [{"t": "AWS's CEO called replacing juniors 'the dumbest thing'", "q": "crq4"}],
   "Junior hiring falling at firms that say this.",
   p=[{"t": "Juniors who use AI tools will stay worth hiring"}])
an("cr1b", ["truth"], "Name the right cause before reacting.",
   [{"t": "Other causes explain much of the drop"}],
   [{"t": "Census: up to a quarter tied to interest-rate shocks", "q": "crq2"}],
   "Studies pinning most of the drop on AI.")
an("cr2", ["progress", "livelihood"], "Jobs change before they vanish.",
   [{"t": "Partial automation keeps jobs intact", "hit": "cr2a"}],
   [{"t": "Where AI works alongside people, employment flat or rising", "q": "crq1"}],
   "Jobs shrinking where AI takes only some tasks.")
an("cr2a", ["livelihood"], "Count jobs, not tasks.",
   [{"t": "Firms will cut staff once tasks are automated"}], [],
   "Firms keeping staff and shifting their work.",
   p=[{"t": "Fewer people needed when routine tasks go"}])
for k in N:
    for part in ("a", "p", "f"):
        for x in N[k].get("an", {}).get(part, []): assert len(x["t"].split()) <= 15, (k, x["t"])
json.dump(d, open(P, "w"), indent=1, ensure_ascii=False); open(P, "a").write("\n"); print("ok")
