# Approach v2: verdicts, anatomies and flags for kids. Sources re-read Dec 13, 2026: WEF press release, Fortune (settlement), MIT Media Lab abstract.
# Do not re-run after reviewer fixes.
import json
P = "data/threads/kids.json"; d = json.load(open(P)); N = {n["id"]: n for n in d["nodes"]}
d["qs"] = [
 {"id": "kq1", "kind": "facts", "q": "Have chatbots been shown to harm children or teenagers?",
  "level": "unknown", "says": "Unknown",
  "basis": "Lawsuits allege that ChatGPT and Character.AI's chatbots contributed to suicides, including teenagers'. Character.AI and Google agreed in principle to settle several suits, with no admission of liability in the filings, and OpenAI denies the claims. The studies cited on this branch measure other things, such as loneliness and agreeableness, not risk to young users.",
  "quality": "allegations in lawsuits and company responses; no court findings and no study of young users' risk on the map",
  "change": "A study comparing outcomes for at-risk teens who use chatbots with similar teens who don't, or court findings on the facts of the cases.",
  "src": ["techcrunch_raine_resp", "fortune_cai_settle", "p21_chatgpt_cases"],
  "moves": {"kd1": "fits", "kd1a1": "fits", "kd1a1a": "fits"}, "checked": "2026-12"},
 {"id": "kq2", "kind": "facts", "q": "Does leaning on AI early weaken the basic skills kids are still learning?",
  "level": "unknown", "says": "Unknown",
  "basis": "The study cited here, an MIT Media Lab preprint, found the weakest brain engagement and worst recall among 54 adults who wrote essays with ChatGPT. It tested adults, not children.",
  "quality": "one small adult study, not peer-reviewed when released",
  "change": "Studies of children that compare those who use AI early with those who don't, on writing, reasoning and math.",
  "src": ["mit_brain"], "moves": {"kd2a": "partly"}, "checked": "2026-12"},
 {"id": "kq3", "kind": "prediction", "q": "Will employers want AI skills in the coming years?",
  "level": "leans", "says": "Leans yes, by employers' forecasts",
  "basis": "In the World Economic Forum's 2025 survey of over 1,000 companies, employers expected skills in AI, big data, networks and cybersecurity to grow fastest in demand by 2030, alongside human skills such as analytical thinking.",
  "quality": "employers' expectations in one survey, not measurements; says nothing about what age to start",
  "change": "Later surveys or job-posting data showing demand for AI skills flattening or falling.",
  "src": ["wef_foj25"], "indep": ["wef_foj25"], "moves": {"kd2": "partly"}, "checked": "2026-12"},
 {"id": "kq4", "kind": "values", "q": "Should rules for kids target companion-style chatbots, or all chatbots?",
  "level": "values", "says": "Values question", "moves": {"kd1a": "fits", "kd1a1": "fits"}},
 {"id": "kq5", "kind": "values", "q": "At what age and stage does AI help kids more than it hurts?",
  "level": "values", "says": "Values question", "moves": {"kd2": "fits", "kd2a": "fits"}},
]
N["kd1"]["an"] = {"v": ["care for the vulnerable", "safety"],
 "vx": "Children need protection from products built to hold their attention.",
 "a": [{"t": "Lawsuits and company moves signal real harm, not just risk", "hit": "kd1a1a"},
       {"t": "Kids are less able than adults to resist a companion bot's pull", "shared": True}],
 "p": [{"t": "More harm cases will surface as teen use grows"}],
 "f": [{"t": "Lawsuits allege chatbots harmed teenagers", "q": "kq1"},
       {"t": "Character.AI and Meta barred minors from their AI chatbots"}],
 "ch": "Studies showing teens who use companion bots fare no worse than similar teens who don't."}
N["kd1a"]["an"] = {"v": ["access", "care for the vulnerable"],
 "vx": "Kids should keep the tools that help them learn while the risky ones are limited.",
 "a": [{"t": "Companion bots and general tools can be told apart", "hit": "kd1a1"},
       {"t": "Design rules can target the riskiest features"}],
 "p": [{"t": "Targeted rules will cut harm without cutting useful tools"}],
 "f": [{"t": "New York and California already regulate companion chatbots"}],
 "ch": "Evidence that harm comes as often from general chatbots as from companions."}
N["kd1a1"]["an"] = {"v": ["care for the vulnerable", "accountability"],
 "vx": "Rules should follow where harm shows up, whatever a product is called.",
 "a": [{"t": "The suits' allegations point to real risk from general chatbots", "hit": "kd1a1a"}],
 "f": [{"t": "Families sued OpenAI over suicides they link to ChatGPT", "q": "kq1"},
       {"t": "Character.AI and Google agreed in principle to settle several suits", "q": "kq1"}],
 "ch": "Court findings that ChatGPT played no part in the harms alleged."}
N["kd2"]["an"] = {"v": ["livelihood", "access"],
 "vx": "Kids should be ready for the work they'll actually do.",
 "a": [{"t": "Using AI early builds skills that carry over to later work", "hit": "kd2a"},
       {"t": "A ban would leave kids to learn AI alone"}],
 "p": [{"t": "AI will be part of most jobs kids will hold"}],
 "f": [{"t": "Employers expect AI skills to grow fastest in demand", "q": "kq3"}],
 "ch": "Evidence that early AI use leaves kids worse at the skills jobs need."}
N["kd2"]["flags"] = [{"f": "overstated", "why": "Employer surveys expect demand for AI skills to grow; they don't show that AI will be part of most jobs."}]
N["kd2a"]["an"] = {"v": ["autonomy"],
 "vx": "Kids should be able to write and reason on their own first.",
 "a": [{"t": "Results from adults writing essays apply to children learning basics"},
       {"t": "Using AI and learning basics compete rather than combine"}],
 "f": [{"t": "An MIT preprint found weaker recall in adults writing with ChatGPT", "q": "kq2"}],
 "ch": "Studies showing children who use AI early learn the basics just as well."}
for k in N:
    for part in ("a", "p", "f"):
        for x in N[k].get("an", {}).get(part, []): assert len(x["t"].split()) <= 15, (k, x["t"])
json.dump(d, open(P, "w"), indent=1, ensure_ascii=False); open(P, "a").write("\n"); print("ok")
