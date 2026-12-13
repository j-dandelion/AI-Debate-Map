# Approach v2: verdicts, anatomies and a flag for dctown. Figures from the existing reviewed bodies.
import json
P = "data/threads/dctown.json"; d = json.load(open(P)); N = {n["id"]: n for n in d["nodes"]}
d["qs"] = [
 {"id": "dcq1", "kind": "facts", "q": "Has public opinion turned against local data centers?",
  "level": "leans", "says": "Leans yes",
  "basis": "In Change Research polls of US registered voters, support for a data center in the voter's own area fell from 51% in March 2025 to about 25% in April 2026, and opposition rose from 26% to about 65%. Data Center Watch counted at least 75 projects worth about $130 billion blocked or delayed by local opposition in the first quarter of 2026, a record for its tracking.",
  "quality": "one polling series and one project tracker",
  "change": "Other polls finding most residents support local data centers.",
  "src": ["changeres_dc26", "nbc_dcwatch_q1"], "indep": ["changeres_dc26", "nbc_dcwatch_q1"],
  "moves": {"dc0": "fits"}, "checked": "2026-12"},
 {"id": "dcq2", "kind": "facts", "q": "Do states' data-center tax breaks outweigh the revenue they bring?",
  "level": "unknown", "says": "Unknown",
  "basis": "Virginia gave up $1.6 billion in data-center tax exemptions in fiscal 2025, and a Good Jobs First study found at least 10 states each losing over $100 million a year. Loudoun County says its data-center revenue let it cut its property tax rate from $1.145 to $0.805 per $100. No source on the map nets the two against each other.",
  "change": "A study netting tax breaks against revenue and jobs.",
  "src": ["register_va", "gjf_bgov", "loudoun_dc"], "moves": {"dc1": "partly", "dc1a": "fits"}, "checked": "2026-12"},
 {"id": "dcq3", "kind": "facts", "q": "Does a large data center bring many local jobs?",
  "level": "leans", "says": "Leans no",
  "basis": "A 2026 Brookings study of about 1,500 US data centers found a county's first large one added roughly 100 to 200 jobs in a typical case, with no rise in local wages; home prices rose 2% to 5%. Over a decade, data-processing jobs in those counties rose 56% and telecom jobs 43%, without absolute numbers or a shown cause.",
  "quality": "one large study",
  "change": "Studies finding large direct or related job gains.",
  "src": ["brookings_dcjobs"], "indep": ["brookings_dcjobs"], "moves": {"dc2": "fits", "dc2a": "partly", "dc1": "partly"}, "checked": "2026-12"},
 {"id": "dcq4", "kind": "values", "q": "How should a town weigh tax revenue against land, power and water?",
  "level": "values", "says": "Values question", "moves": {"dc0": "fits", "dc1": "fits", "dc2": "partly"}},
]
N["dc1a"]["q"] = "dcq2"; N["dc2a"]["q"] = "dcq3"
N["dc1"]["flags"] = [{"f": "self-graded", "why": "Loudoun County's account of its own data-center revenue comes from the county itself."}]
def an(k, v, vx, a, f, ch, p=None):
    N[k]["an"] = {"v": v, "vx": vx, "a": a, "f": f, "ch": ch}
    if p: N[k]["an"]["p"] = p
an("dc1", ["livelihood", "progress"], "Lower taxes and a bigger budget serve residents.",
   [{"t": "The revenue isn't mostly given back in tax breaks", "hit": "dc1a"},
    {"t": "One large cluster's gains carry over to a typical town"}],
   [{"t": "Loudoun cut its property tax rate from $1.145 to $0.805", "q": "dcq2"}],
   "Net accounting showing tax breaks exceed the revenue.")
an("dc1a", ["fairness", "accountability"], "Count what taxpayers give up, not only what they get.",
   [{"t": "State tax breaks offset much of the local gain"}],
   [{"t": "Virginia gave up $1.6 billion in data-center exemptions in fiscal 2025", "q": "dcq2"},
    {"t": "Loudoun expects data-center revenue to level off in 5 to 10 years"}],
   "A study showing the breaks pay for themselves.")
an("dc2", ["livelihood", "fairness"], "A project should bring good jobs to the people nearby.",
   [{"t": "Jobs are a main reason to accept a data center", "hit": "dc2a"}],
   [{"t": "A first large data center adds roughly 100 to 200 jobs", "q": "dcq3"},
    {"t": "Home prices rose 2% to 5% in those counties", "q": "dcq3"}],
   "Studies finding large job or wage gains.")
an("dc2a", ["progress", "livelihood"], "Look at long-run growth, not only the building's staff.",
   [{"t": "The data center caused the related job growth"}],
   [{"t": "Data-processing jobs rose 56% and telecom jobs 43% over a decade", "q": "dcq3"}],
   "Evidence the related growth happened without the data center.")
for k in N:
    for part in ("a", "p", "f"):
        for x in N[k].get("an", {}).get(part, []): assert len(x["t"].split()) <= 15, (k, x["t"])
json.dump(d, open(P, "w"), indent=1, ensure_ascii=False); open(P, "a").write("\n"); print("ok")
