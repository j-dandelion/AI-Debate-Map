# Approach v2: verdicts and anatomies for art. Figures from the existing reviewed bodies.
import json
P = "data/threads/art.json"; d = json.load(open(P)); N = {n["id"]: n for n in d["nodes"]}
d["qs"] = [
 {"id": "atq1", "kind": "facts", "q": "Are creative workers losing paid work to generative AI?",
  "level": "leans", "says": "Leans yes, in some fields",
  "basis": "A Management Science study of a large freelancing platform found posts for automation-prone writing and coding jobs fell 21% within eight months of ChatGPT, relative to manual-skill jobs, and image-making posts fell 17% after image generators arrived. It counts posts, not earnings. In surveys by the UK's Society of Authors, 26% of illustrators and 36% of translators said AI had already cost them work; in a 2026 survey by the National Association of Voice Actors, 21% said synthetic voices had cost them work in the past year.",
  "quality": "one platform study plus surveys by creators' own organizations",
  "change": "Earnings data showing creative workers' income holding up.",
  "src": ["mgmtsci", "freelance", "soa_survey24", "nava_survey26"], "indep": ["mgmtsci", "freelance"],
  "moves": {"a0": "fits", "a1": "partly", "a2": "partly"}, "checked": "2026-12"},
 {"id": "atq2", "kind": "facts", "q": "Is high-end creative work holding up as cheap work shrinks?",
  "level": "unknown", "says": "Unknown",
  "basis": "Upwork's own research found earnings for high-value writing contracts rose after generative AI arrived. The platform study found the posts left in exposed fields tended to be harder and better paid. No independent earnings data on high-end creative work is on the map.",
  "change": "Independent earnings data on high-end creative work since 2022.",
  "src": ["upwork", "mgmtsci"], "moves": {"a1a1": "fits", "a1a1a": "partly"}, "checked": "2026-12"},
 {"id": "atq3", "kind": "facts", "q": "When photography arrived, did the painters it replaced lose their trade?",
  "level": "leans", "says": "Leans yes, though many moved into new work",
  "basis": "The Metropolitan Museum says many portrait miniaturists gave up after the daguerreotype arrived in 1839, and miniature painting became a lost art. Its catalogue says that by the 1860s most had moved to other genres, other work, or photography studios. A Cornell University Library exhibition says hand-coloring photographs was a livelihood for thousands.",
  "quality": "museum and library histories",
  "change": "Historical records showing miniaturists largely kept their trade.",
  "src": ["met_miniatures", "met_miniatures_cat", "cornell_handcolor"], "indep": ["met_miniatures", "met_miniatures_cat", "cornell_handcolor"],
  "moves": {"a1b": "fits", "a1b1": "fits", "a1": "partly"}, "checked": "2026-12"},
 {"id": "atq4", "kind": "facts", "q": "Do people value art more when told a human made it?",
  "level": "leans", "says": "Leans yes",
  "basis": "In University of British Columbia experiments published in 2023, people preferred artworks they were told a human had made, even when the labels were assigned at random. A 2024 Scientific Reports study tested for a similar bias against works believed to be AI-made and linked it to personal traits.",
  "quality": "a few experiments on audience judgments",
  "change": "Experiments finding no preference once labels are randomized.",
  "src": ["ubc_art", "grassini_bias"], "indep": ["ubc_art", "grassini_bias"], "moves": {"a2a": "fits", "a2": "partly"}, "checked": "2026-12"},
 {"id": "atq5", "kind": "prediction", "q": "Will fewer people enter creative careers as small gigs shrink?",
  "level": "unknown", "says": "Unknown",
  "basis": "Stanford researchers found employment of 22- to 25-year-olds in highly AI-exposed jobs about 19% below its counterfactual, mainly through less hiring, but the study isn't about creative work, and no source on the map tracks how many new artists enter the field.",
  "change": "Data on new entrants to creative fields since 2022.",
  "src": ["canaries"], "moves": {"a1a1a": "fits"}, "checked": "2026-12"},
 {"id": "atq6", "kind": "values", "q": "Is anyone owed a career when technology changes the market?",
  "level": "values", "says": "Values question", "moves": {"a3": "fits", "a3a": "fits", "a0": "partly"}},
 {"id": "atq7", "kind": "values", "q": "Does opening up making things outweigh what it takes from skilled artists?",
  "level": "values", "says": "Values question", "moves": {"a2": "fits", "a2a": "fits", "a1a": "partly"}},
]
def an(k, v, vx, a, f, ch, p=None):
    N[k]["an"] = {"v": v, "vx": vx, "a": a, "f": f, "ch": ch}
    if p: N[k]["an"]["p"] = p
an("a0", ["livelihood", "creativity"], "People who make art should be able to earn a living from it.",
   [{"t": "This shift won't create offsetting creative work", "hit": "a1"},
    {"t": "New amateur creators don't make up for lost paid work", "hit": "a2"},
    {"t": "Losing a livelihood to technology is a wrong worth answering", "hit": "a3"}],
   [{"t": "Image-making job posts fell 17% after image generators arrived", "q": "atq1"},
    {"t": "21% of surveyed voice actors lost work to synthetic voices", "q": "atq1"}],
   "Earnings data showing creative incomes holding up.")
an("a1", ["progress", "creativity"], "New media expand creative work over time.",
   [{"t": "AI follows the pattern of past media", "hit": "a1a"},
    {"t": "Displaced workers find their place in the new forms", "hit": "a1b"}],
   [],
   "Evidence that total creative work shrinks as AI spreads.",
   p=[{"t": "New creative forms and work will appear"}])
an("a1a", ["livelihood", "fairness"], "Speed and scale of change matter to the people living through it.",
   [{"t": "Cheap, fast output replaces paid work rather than adding to it", "hit": "a1a1"}],
   [{"t": "Image-making job posts fell 17% after image generators", "q": "atq1"}],
   "Evidence that demand for paid creative work grows with AI.")
an("a1a1", ["progress"], "Judge a field by its best-paid work.",
   [{"t": "The high end can grow without a pipeline of cheap work", "hit": "a1a1a"}],
   [{"t": "Upwork reports high-value writing earnings rose", "q": "atq2"}],
   "Independent data showing high-end earnings falling.")
an("a1a1a", ["care for the vulnerable", "fairness"], "Beginners need a way in.",
   [{"t": "Small gigs are how most artists learn"}],
   [{"t": "Young workers in exposed jobs: about 19% below counterfactual", "q": "atq5"}],
   "Data showing new artists still entering at past rates.",
   p=[{"t": "Fewer people will reach the high end"}])
an("a1b", ["livelihood", "truth"], "A medium surviving isn't the same as its workers surviving.",
   [{"t": "The workers closest to the new tool bear the loss", "hit": "a1b1"}],
   [{"t": "Many miniaturists gave up after the daguerreotype arrived", "q": "atq3"}],
   "Evidence that today's illustrators adapt as most miniaturists did.")
an("a1b1", ["access", "progress"], "Wider access to portraits was a real gain.",
   [{"t": "Today's artists can move into AI-related work as painters did"}],
   [{"t": "About three million daguerreotypes made in the US in 1853", "q": "atq3"},
    {"t": "By the 1860s most miniaturists had moved to other work", "q": "atq3"}],
   "Evidence that displaced artists today find no new trade.")
an("a2", ["access", "creativity"], "More people should be able to make things.",
   [{"t": "Getting an output counts as creating", "hit": "a2a"}],
   [],
   "Evidence that few new creators emerge or keep making things.")
an("a2a", ["human dignity", "fairness"], "The value of art lies partly in the making.",
   [{"t": "Audiences' preference reflects what art is worth"}],
   [{"t": "People preferred art they were told a human made", "q": "atq4"}],
   "Audiences valuing AI-assisted work as much once labels are randomized.")
an("a3", ["progress", "autonomy"], "Markets decide which work is paid.",
   [{"t": "No job carries a right to continue", "hit": "a3a"}],
   [],
   "A broad case for protecting work threatened by technology.")
an("a3a", ["livelihood", "fairness"], "Apply principles consistently, including to your own job.",
   [{"t": "Many people would reject the principle if it hit them"}],
   [],
   "People accepting the principle when it reaches their own work.",
   p=[{"t": "AI will reach programmers, analysts and most office work"}])
for k in N:
    for part in ("a", "p", "f"):
        for x in N[k].get("an", {}).get(part, []): assert len(x["t"].split()) <= 15, (k, x["t"])
json.dump(d, open(P, "w"), indent=1, ensure_ascii=False); open(P, "a").write("\n"); print("ok")
