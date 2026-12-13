# Approach v2: verdicts, anatomies and a flag for safer. Figures from the existing reviewed bodies.
import json
P = "data/threads/safer.json"; d = json.load(open(P)); N = {n["id"]: n for n in d["nodes"]}
d["qs"] = [
 {"id": "sfq1", "kind": "facts", "q": "Do Waymo's driverless cars crash less often than human drivers where they operate?",
  "level": "leans", "says": "Leans yes, in the cities studied",
  "basis": "Waymo's own analysis of 271 million driverless miles reports 82% fewer injury crashes than expected for human drivers in the same areas. The insurer-funded IIHS, using federal crash reports for 2021 to 2024 and about 50 million Waymo miles, found 68% fewer likely police-reportable crashes per mile and 81% fewer injury crashes. Results varied by city: Austin's rate was 4% higher on a small sample.",
  "quality": "one outside study, a preprint, relying on Waymo's mileage; company data for the rest",
  "change": "Independent studies with their own mileage data finding no safety gap.",
  "src": ["waymo", "waymo_sep26", "waymo_iihs", "iihs_preprint"], "indep": ["waymo_iihs", "iihs_preprint"],
  "moves": {"sf0": "fits", "sf1": "partly", "sf1a": "fits", "sf1b": "partly"}, "checked": "2026-12"},
 {"id": "sfq2", "kind": "facts", "q": "Can the public check driverless-car safety the same way for every company?",
  "level": "leans", "says": "Leans no",
  "basis": "Companies must file crash reports with federal regulators but aren't required to report driverless mileage, which turns crash counts into rates. Axios reported that Waymo alone among major robotaxi firms releases its mileage. IIHS discarded about a quarter of the filed reports and pressed for stronger federal reporting rules.",
  "quality": "reporting rules and two outside accounts",
  "change": "A requirement for every company to report driverless mileage in a common format.",
  "src": ["axios_iihs_waymo", "waymo_iihs"], "indep": ["axios_iihs_waymo", "waymo_iihs"],
  "moves": {"sf1": "fits", "sf1a": "partly"}, "checked": "2026-12"},
 {"id": "sfq3", "kind": "facts", "q": "Do the safety results hold beyond Waymo's current cities and roads?",
  "level": "unknown", "says": "Unknown",
  "basis": "The IIHS study covers four cities from 2021 to 2024 and limits its conclusions to Waymo's small-scale service. Waymo's benchmark leaves out freeways. Other companies' safety hasn't been measured the same way.",
  "change": "Comparable studies of other companies, freeways and new cities.",
  "src": ["waymo_iihs", "waymo", "gcn_iihs_waymo"], "moves": {"sf0": "partly", "sf1b": "fits"}, "checked": "2026-12"},
 {"id": "sfq4", "kind": "values", "q": "How should fewer total injuries weigh against strange failures and unclear blame?",
  "level": "values", "says": "Values question", "moves": {"sf2": "fits", "sf2a": "fits"}},
]
N["sf1a"]["q"] = "sfq1"; N["sf1b"]["q"] = "sfq3"
N["sf0"]["flags"] = [{"f": "self-graded", "why": "The 82% and 95% figures are Waymo's own analysis of its own cars; the outside IIHS check used Waymo's mileage."}]
def an(k, v, vx, a, f, ch, p=None):
    N[k]["an"] = {"v": v, "vx": vx, "a": a, "f": f, "ch": ch}
    if p: N[k]["an"]["p"] = p
an("sf0", ["safety", "progress"], "Fewer people hurt is the measure that matters.",
   [{"t": "Waymo's figures are measured fairly", "hit": "sf1"},
    {"t": "Results in a few cities show what AI can do", "hit": "sf1b"},
    {"t": "Crash rates capture the main safety risks", "hit": "sf2"}],
   [{"t": "Waymo reports 82% fewer injury crashes across 271 million miles", "q": "sfq1"},
    {"t": "IIHS found 68% fewer likely police-reportable crashes per mile", "q": "sfq1"}],
   "Independent data showing driverless cars crash as often as people.")
an("sf1", ["accountability", "truth"], "Public safety claims should rest on data the public can check.",
   [{"t": "Company data may be skewed in the company's favor", "hit": "sf1a"}],
   [{"t": "Waymo alone among major robotaxi firms releases its mileage", "q": "sfq2"}],
   "Required, common reporting that confirms the company's figures.")
an("sf1a", ["safety", "truth"], "An outside check counts for more than the company's own.",
   [{"t": "Waymo's voluntarily reported mileage is accurate"}],
   [{"t": "81% fewer injury crashes per mile in the IIHS study", "q": "sfq1"},
    {"t": "Austin's crash rate was 4% higher on a small sample", "q": "sfq1"}],
   "An independent mileage source giving a different rate.")
an("sf1b", ["safety", "truth"], "Don't generalize from a few favorable places.",
   [{"t": "Driving conditions elsewhere differ enough to change results"}],
   [{"t": "Waymo's benchmark leaves out freeways", "q": "sfq3"},
    {"t": "NHTSA wrote to companies about cars blocking first responders"}],
   "Comparable results from other cities, freeways and companies.")
an("sf2", ["accountability", "safety"], "How harm happens, and who answers for it, matters.",
   [{"t": "Strange failures are harder to foresee and fix", "hit": "sf2a"}],
   [],
   "Evidence that unusual failures are rare and quickly fixed.")
an("sf2a", ["safety"], "Total harm prevented is what counts most.",
   [{"t": "Each failure can be investigated and fixed"}],
   [],
   "Evidence that strange failures add up to serious harm.")
for k in N:
    for part in ("a", "p", "f"):
        for x in N[k].get("an", {}).get(part, []): assert len(x["t"].split()) <= 15, (k, x["t"])
json.dump(d, open(P, "w"), indent=1, ensure_ascii=False); open(P, "a").write("\n"); print("ok")
