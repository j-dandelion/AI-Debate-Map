# Approach v2: verdicts and anatomies for copy. Figures from the existing reviewed bodies.
import json
P = "data/threads/copy.json"; d = json.load(open(P)); N = {n["id"]: n for n in d["nodes"]}
d["qs"] = [
 {"id": "cyq1", "kind": "facts", "q": "Have US courts held that training generative models on lawfully obtained works is fair use?",
  "level": "leans", "says": "Leans yes, in two district courts so far",
  "basis": "In Bartz v. Anthropic (June 2025), Judge Alsup ruled training on books the company had bought was fair use because it was transformative; Kadrey v. Meta also found training fair use, in a ruling the Copyright Alliance calls narrow. The only appellate ruling, the Third Circuit in September 2026, rejected fair use for a legal-research tool that doesn't generate text, and didn't decide the generative question. The biggest generative cases, including NYT v. OpenAI, are undecided.",
  "quality": "two trial-court rulings; no appellate ruling on generative models",
  "change": "An appeals court ruling that generative training isn't fair use.",
  "src": ["bartz_order", "lawsuits", "ballard_ross", "cleary"], "indep": ["bartz_order", "ballard_ross", "cleary"],
  "moves": {"c1": "fits", "c1b": "partly", "c1b1": "fits", "c0": "partly", "c2": "partly"}, "checked": "2026-12"},
 {"id": "cyq2", "kind": "facts", "q": "Was downloading pirated books for an AI library fair use?",
  "level": "leans", "says": "Leans no, in the one ruling",
  "basis": "In Bartz v. Anthropic, Judge Alsup didn't find the downloading of millions of books from pirate sites to be fair use. Anthropic settled for $1.5 billion, about $3,000 for each of more than 480,000 works, approved in July 2026. A settlement isn't a verdict and binds no one else.",
  "quality": "one trial-court ruling and a settlement",
  "change": "An appeals court finding such copying fair use.",
  "src": ["bartz", "bartz_order", "jurist", "bartz_ag"], "indep": ["bartz_order", "jurist"],
  "moves": {"c1a": "fits", "c4b": "fits", "c1a1": "fits", "c0": "partly"}, "checked": "2026-12"},
 {"id": "cyq3", "kind": "facts", "q": "Can models trained only on openly licensed text match today's best?",
  "level": "leans", "says": "Leans no, not yet shown",
  "basis": "The Common Pile v0.1 models (7 billion parameters) matched budget-matched models from 2023 and 2024 such as Llama 1 and 2, but their builders say recent models like Qwen3, trained on 18 to 36 times more data, tend to do better. The 2023 SILO models, trained on a smaller low-risk collection, did significantly worse.",
  "quality": "two studies at small model sizes",
  "change": "A leading-scale model trained only on openly licensed text matching current models.",
  "src": ["common_pile", "silo"], "indep": ["common_pile", "silo"],
  "moves": {"c4": "partly", "c4a": "fits", "c4b": "partly"}, "checked": "2026-12"},
 {"id": "cyq4", "kind": "prediction", "q": "Will most creators whose work was used in training be paid?",
  "level": "unknown", "says": "Unknown",
  "basis": "Licensing deals so far go mainly to large rights-holders such as labels, stock agencies and publishers. The Bartz settlement covers listed works and pirated copies only. Dozens of other cases remain open.",
  "change": "Collective licensing or court rulings that reach individual creators.",
  "src": ["lawsuits", "bartz_ag", "cleary"], "moves": {"c1a1a": "fits", "c3": "partly", "c3a": "fits"}, "checked": "2026-12"},
 {"id": "cyq5", "kind": "values", "q": "Should creators be asked and paid before their work trains AI?",
  "level": "values", "says": "Values question",
  "moves": {"c0": "fits", "c2": "fits", "c2a": "fits", "c2a1": "fits", "c3a": "fits", "c1b1": "partly", "c1a1a": "partly"}},
]
N["c4a"]["q"] = "cyq3"
def an(k, v, vx, a, f, ch, p=None):
    N[k]["an"] = {"v": v, "vx": vx, "a": a, "f": f, "ch": ch}
    if p: N[k]["an"]["p"] = p
an("c0", ["fairness", "creativity"], "People should be asked and paid before their work is used.",
   [{"t": "Training without permission is wrongful, whatever courts decide", "hit": "c1"},
    {"t": "A model's learning differs from a person's", "hit": "c2"},
    {"t": "Licensing deals don't make the earlier taking right", "hit": "c3"},
    {"t": "The disputed works were needed to build these models", "hit": "c4"}],
   [{"t": "Over 70 copyright suits against AI companies by end of 2025"},
    {"t": "A judge found downloading pirated books wasn't fair use", "q": "cyq2"}],
   "Courts and creators broadly accepting training as fair use.")
an("c1", ["progress", "truth"], "Follow what courts actually decide.",
   [{"t": "District rulings show where the law is heading", "hit": "c1b"},
    {"t": "Lawfully bought copies cover how the data was gathered", "hit": "c1a"}],
   [{"t": "Bartz: training on bought books was fair use", "q": "cyq1"}],
   "An appeals court ruling against generative training.")
an("c1a", ["accountability", "fairness"], "Wrongs should be named for what they are.",
   [{"t": "A settlement shows wrongdoing even without a verdict", "hit": "c1a1"}],
   [{"t": "$1.5 billion, about $3,000 per book for 480,000+ works", "q": "cyq2"}],
   "Courts finding the downloads lawful.")
an("c1a1", ["accountability", "progress"], "The law catching a wrong shows the system works.",
   [{"t": "This case's outcome will deter others", "hit": "c1a1a"}],
   [{"t": "About $3,000 per book is four times the $750 legal minimum", "q": "cyq2"}],
   "Other cases where creators go unpaid.")
an("c1a1a", ["fairness", "care for the vulnerable"], "Justice for a few isn't justice for most.",
   [{"t": "Other companies' cases won't end the same way"}],
   [{"t": "The settlement's release covers only listed works", "q": "cyq4"}],
   "Courts or deals paying most creators whose work was used.",
   p=[{"t": "Most scraped creators may never be paid"}])
an("c1b", ["truth"], "Don't treat an open legal question as settled.",
   [{"t": "Pending generative cases may go the other way", "hit": "c1b1"}],
   [{"t": "The first appeals ruling, Sept 2026, rejected fair use for ROSS", "q": "cyq1"},
    {"t": "A Munich court found ChatGPT's memorized lyrics infringed"}],
   "Appeals courts upholding fair use for generative training.")
an("c1b1", ["truth", "fairness"], "An accusation isn't a finding.",
   [{"t": "Legal and moral questions can be kept apart"}],
   [{"t": "No US court has found generative training on lawful copies unlawful", "q": "cyq1"}],
   "A US court ruling generative training unlawful.")
an("c2", ["creativity", "progress"], "Learning from others is how creativity works.",
   [{"t": "Model training works like human learning", "hit": "c2a"}],
   [{"t": "Two 2025 district rulings found training transformative", "q": "cyq1"}],
   "Evidence that models mostly store and reproduce copies.")
an("c2a", ["livelihood", "fairness"], "Creators shouldn't be undercut by tools built from their work.",
   [{"t": "Market harm to a style counts like harm to a work", "hit": "c2a1"}],
   [{"t": "Fair-use law weighs harm to the original's market"}],
   "Evidence that artists' markets haven't shrunk.")
an("c2a1", ["creativity", "autonomy"], "Styles belong to everyone.",
   [{"t": "Current copyright lines fit mass-produced imitation"}],
   [{"t": "Copyright protects specific works, not styles"}],
   "Courts or lawmakers extending protection to style imitation.")
an("c3", ["progress", "fairness"], "Contracts are a fair way to settle who gets paid.",
   [{"t": "Deals reflect what the law requires, not litigation risk", "hit": "c3a"}],
   [{"t": "Bartz settlement: about $3,000 each for 482,460 books", "q": "cyq2"}],
   "Deals collapsing or courts rejecting the licensing model.")
an("c3a", ["fairness", "autonomy"], "Consent should come before use, for everyone.",
   [{"t": "Individual creators can't get into these deals"}],
   [{"t": "Deals go mainly to labels, stock agencies and publishers", "q": "cyq4"}],
   "Licensing schemes that pay individual creators.")
an("c4", ["progress", "truth"], "Judge a charge by what it actually changed.",
   [{"t": "Small-model results say something about large ones", "hit": "c4b"}],
   [{"t": "Openly licensed 7B models matched 2023-2024 budget-matched models", "q": "cyq3"}],
   "Evidence that disputed data was essential at scale.")
an("c4b", ["accountability", "fairness"], "Choosing a wrong when a right option exists is worse.",
   [{"t": "Lawful sources were practical at the needed scale", "hit": "c4a"}],
   [{"t": "Anthropic later bought and scanned print books", "q": "cyq2"}],
   "Evidence that lawful sources couldn't supply enough data.")
an("c4a", ["truth"], "Compare against today's models, not yesterday's.",
   [{"t": "Today's best models need far more data than open text offers"}],
   [{"t": "Qwen3 trained on 18 to 36 times more data", "q": "cyq3"},
    {"t": "SILO models on low-risk text did significantly worse", "q": "cyq3"}],
   "An openly licensed model matching current leaders.")
for k in N:
    for part in ("a", "p", "f"):
        for x in N[k].get("an", {}).get(part, []): assert len(x["t"].split()) <= 15, (k, x["t"])
json.dump(d, open(P, "w"), indent=1, ensure_ascii=False); open(P, "a").write("\n"); print("ok")
