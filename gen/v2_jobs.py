# Approach v2: verdicts and anatomies for jobs. Figures from the existing reviewed bodies (no new sources). No flags earned:
# each move already labels its estimates, stated reasons and models.
import json
P = "data/threads/jobs.json"; d = json.load(open(P)); N = {n["id"]: n for n in d["nodes"]}
d["qs"] = [
 {"id": "jq1", "kind": "facts", "q": "Has AI caused job losses across the US economy so far?",
  "level": "leans", "says": "Leans no, so far",
  "basis": "Yale's Budget Lab, in its October 2026 update, finds no clear AI-linked shift in the US occupational mix and no link between AI use and employment. Stanford's payroll study through June 2026 sees no widespread, economy-wide displacement. Employers cited AI for 121,401 announced cuts through October 2026, but those are stated reasons, not measured causes.",
  "quality": "payroll and occupation data a few years into wide AI use; effects could lag",
  "change": "Labor data showing employment falling in AI-exposed jobs across age groups.",
  "src": ["yale_track", "canaries", "hcamag_challenger"], "indep": ["yale_track", "canaries"],
  "moves": {"j0": "partly", "j1a1": "fits", "j3": "fits", "j4": "fits"}, "checked": "2026-12"},
 {"id": "jq2", "kind": "facts", "q": "Is early-career employment falling in the jobs most exposed to AI?",
  "level": "leans", "says": "Leans yes",
  "basis": "Stanford's August 2026 update finds employment for 22- to 25-year-olds in highly AI-exposed jobs about 19% below its counterfactual, up from 15% a year earlier, mostly through fewer hires. Danish data also shows early-career jobs falling in AI-exposed occupations. The Stanford gap shrinks when education is accounted for.",
  "quality": "two datasets in two countries; descriptive, not causal",
  "change": "National survey data showing no early-career gap in exposed jobs.",
  "src": ["canaries", "humlum"], "indep": ["canaries", "humlum"], "moves": {"j1a1a": "fits", "j1a1": "partly", "j3": "partly"}, "checked": "2026-12"},
 {"id": "jq3", "kind": "facts", "q": "Is AI the cause of the early-career decline?",
  "level": "unknown", "says": "Unknown",
  "basis": "The Stanford authors say their data can't show how much of the decline AI caused, and some trends start before wide AI use. Danish data shows the drop in AI-exposed occupations but not at the firms adopting AI.",
  "change": "Firm-level evidence linking AI adoption to fewer young hires.",
  "src": ["canaries", "humlum"], "moves": {"j1a1a": "partly", "j1a1a1": "fits"}, "checked": "2026-12"},
 {"id": "jq4", "kind": "facts", "q": "Since 1980, has technology displaced more US work than it created?",
  "level": "leans", "says": "Leans yes, in one major study",
  "basis": "Autor, Chin, Salomons and Seegmiller, in the Quarterly Journal of Economics, find technology replaced more US jobs than it generated on net, especially since 1980, while about 60% of today's jobs are in occupations that didn't exist in 1940. New work split between high-paid professionals and lower-paid service jobs.",
  "quality": "one large study of US census and patent data; the authors say AI may differ",
  "change": "Other long-run studies finding technology added more work than it removed since 1980.",
  "src": ["autor_net", "autor_new"], "indep": ["autor_net"], "moves": {"j1": "partly", "j1a": "fits", "j2": "partly"}, "checked": "2026-12"},
 {"id": "jq5", "kind": "facts", "q": "Do layoffs blamed on AI reflect what AI is actually doing?",
  "level": "unknown", "says": "Unknown",
  "basis": "AI-cited cuts are employers' stated reasons. Oxford Economics suspected some firms present layoffs as AI efficiency, and a Lightcast economist said labor data doesn't show mass replacement. A 2026 Gartner survey found 21% of service leaders had cut agents because of AI, and only 7% had rehired.",
  "change": "Studies matching AI-cited layoffs to firms' actual AI use.",
  "src": ["oxford_fortune", "hcamag_challenger", "gartner_rehire"], "moves": {"j0": "partly", "j4": "fits", "j4a": "fits"}, "checked": "2026-12"},
 {"id": "jq6", "kind": "prediction", "q": "Will new work keep appearing as AI spreads?",
  "level": "unknown", "says": "Unknown",
  "basis": "New occupations have kept appearing since 1940. But Goldman Sachs estimates about a quarter of work hours could be automated, and in Korinek and Suh's model wages collapse if machines can do every task. Neither the past record nor the models settle what AI will do.",
  "change": "Evidence of new occupations growing as AI use spreads.",
  "src": ["autor_new", "fortune_horses", "korinek_suh"], "moves": {"j1": "partly", "j1b": "fits", "j1b1": "fits", "j2b": "fits"}, "checked": "2026-12"},
 {"id": "jq7", "kind": "prediction", "q": "Will companies use AI mostly to assist workers rather than replace them?",
  "level": "unknown", "says": "Unknown",
  "basis": "Stanford finds employment flat or rising where AI mostly assists, and declines where it mostly automates tasks. No study on the map shows which use firms will favor.",
  "change": "Data on firms' AI deployment showing a clear trend toward assisting or replacing.",
  "src": ["canaries"], "moves": {"j3": "partly", "j3a": "fits"}, "checked": "2026-12"},
 {"id": "jq8", "kind": "values", "q": "Can you back a disruptive technology on the promise of policies not yet in place?",
  "level": "values", "says": "Values question", "moves": {"j1a2": "fits", "j1a2a": "fits"}},
 {"id": "jq9", "kind": "values", "q": "Does cheap help for ordinary people offset gains flowing to owners?",
  "level": "values", "says": "Values question", "moves": {"j2a": "fits", "j2a1": "fits"}},
]
for k, q in {"j1a1a1": "jq3", "j4a": "jq5", "j1b1": "jq6", "j2b": "jq6", "j3a": "jq7"}.items(): N[k]["q"] = q
def an(k, v, vx, a, f, ch, p=None):
    N[k]["an"] = {"v": v, "vx": vx, "a": a, "f": f, "ch": ch}
    if p: N[k]["an"]["p"] = p
an("j0", ["livelihood", "fairness"], "People's livelihoods matter more than efficiency gains.",
   [{"t": "Jobs lost to AI won't be replaced by new ones", "hit": "j1"}, {"t": "AI-cited layoffs show AI's real effect", "hit": "j4"}],
   [{"t": "71% of Americans expect AI to mean fewer jobs in 20 years"},
    {"t": "Employers cited AI for 121,401 announced cuts through October 2026", "q": "jq5"}],
   "Labor data showing employment holding up in AI-exposed jobs.")
an("j1", ["progress", "livelihood"], "History shows technology creates more work than it destroys.",
   [{"t": "AI will follow past technology's pattern", "hit": "j1b"}, {"t": "The new jobs go to the people who lost old ones", "hit": "j1a"}],
   [{"t": "About 60% of US jobs are in occupations that didn't exist in 1940", "q": "jq4"}],
   "Evidence that AI automates new work as fast as it appears.")
an("j1a", ["fairness", "livelihood"], "Who gets the new jobs matters as much as how many.",
   [{"t": "The post-1980 pattern will repeat with AI", "hit": "j1a1"}],
   [{"t": "Since 1980, technology displaced more US work than it created, one study finds", "q": "jq4"}],
   "Evidence that AI-era job growth reaches middle-wage workers.")
an("j1a1", ["progress"], "Judge by what has happened, not what might.",
   [{"t": "Aggregate data would show harm if it were happening", "hit": "j1a1a"}],
   [{"t": "Yale finds no clear AI-linked shift in the US job mix", "q": "jq1"}],
   "Labor data showing broad job losses in exposed occupations.")
an("j1a1a", ["fairness", "care for the vulnerable"], "The first rung of a career matters.",
   [{"t": "The early-career drop comes from AI", "hit": "j1a1a1"}],
   [{"t": "Young workers' employment in exposed jobs is about 19% below counterfactual", "q": "jq2"}],
   "Evidence that the drop has other causes, or reverses.")
an("j1a1a1", ["truth"], "Don't blame a cause before the evidence shows it.",
   [{"t": "Firm-level data would show AI's effect if it existed"}],
   [{"t": "In Danish data, early-career jobs didn't fall at AI-adopting firms", "q": "jq3"}],
   "Firm-level evidence linking AI adoption to fewer young hires.")
an("j1a2", ["progress", "care for the vulnerable"], "Protect workers through policy, not by stopping technology.",
   [{"t": "Governments will adopt transition policies", "hit": "j1a2a"}],
   [],
   "Evidence that transition policies fail even when adopted.")
an("j1a2a", ["accountability", "livelihood"], "Promises of policy don't protect anyone until they exist.",
   [{"t": "Transition help has to come from AI law"}],
   [{"t": "As of March 2026, there was no significant federal AI law"}],
   "Transition policies for workers being adopted.")
an("j2", ["progress", "access"], "Cheaper goods and services make everyone better off.",
   [{"t": "Savings get spent on work done by people", "hit": "j2b"}, {"t": "Gains spread beyond owners", "hit": "j2a"}],
   [{"t": "Long-run data shows new work keeps emerging", "q": "jq4"}],
   "Evidence that productivity gains stopped creating demand for work.")
an("j2a", ["fairness"], "Gains should be shared, not captured.",
   [{"t": "Ordinary people get little of the gains", "hit": "j2a1"}],
   [{"t": "Four firms' capital spending was about $359 billion in 2025"}],
   "Evidence that wages rise with AI productivity.")
an("j2a1", ["access", "fairness"], "Cheap expert help is a real gain for people who lacked it.",
   [{"t": "Productivity gains for workers show up in their pay"}],
   [{"t": "The least experienced support workers gained most in one study"}],
   "Evidence that these gains don't reach workers' pay or lives.")
an("j2b", ["livelihood", "fairness"], "Demand needs people with income.",
   [{"t": "Machines may do every task people can"}],
   [{"t": "In one model, wages collapse if machines can do every task", "q": "jq6"}],
   "Evidence that people keep paid work even as AI spreads.",
   p=[{"t": "Income from work may shrink if AI does most tasks"}])
an("j3", ["progress", "livelihood"], "Tools that make workers better are good for workers.",
   [{"t": "Firms will use AI to assist rather than replace", "hit": "j3a"}],
   [{"t": "Where AI mostly assists, employment is flat or rising", "q": "jq1"}],
   "Evidence that assisting uses also cut jobs over time.")
an("j3a", ["livelihood", "accountability"], "Firms' choices, not the technology, decide who keeps jobs.",
   [{"t": "Cost pressure pushes firms toward replacing"}],
   [{"t": "Declines concentrate where AI mostly takes over tasks", "q": "jq7"}],
   "Evidence that firms mostly choose to assist without being pushed.")
an("j4", ["truth"], "Don't take companies' stated reasons at face value.",
   [{"t": "Stated AI reasons mostly cover other motives", "hit": "j4a"}],
   [{"t": "AI-cited cuts were about 4.5% of reported cuts in 2025", "q": "jq5"}],
   "Evidence matching AI-cited cuts to real AI use.")
an("j4a", ["livelihood", "care for the vulnerable"], "A lost job is a loss whatever the reason.",
   [{"t": "Reversed jobs come back worse"}],
   [{"t": "21% of service leaders cut agents for AI; 7% had rehired", "q": "jq5"}],
   "Evidence that rehired jobs return on the same terms.")
an("j1b", ["livelihood"], "Past patterns may not hold for a technology that can do new work too.",
   [{"t": "AI can do new kinds of work as well as old", "hit": "j1b1"}],
   [{"t": "Goldman Sachs estimates about a quarter of work hours could be automated", "q": "jq6"}],
   "Evidence that new occupations keep growing as AI spreads.")
an("j1b1", ["progress", "human dignity"], "People's own wants keep creating work.",
   [{"t": "People will want to pay people for some things"}],
   [{"t": "A 2024 WEF essay argues AI won't end work for this reason", "q": "jq6"}],
   "Evidence that new demand is met by AI rather than people.",
   p=[{"t": "New kinds of paid work will keep appearing"}])
for k in N:
    for part in ("a", "p", "f"):
        for x in N[k].get("an", {}).get(part, []): assert len(x["t"].split()) <= 15, (k, x["t"])
json.dump(d, open(P, "w"), indent=1, ensure_ascii=False); open(P, "a").write("\n"); print("ok")
