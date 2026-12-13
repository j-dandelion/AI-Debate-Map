# Approach v2: verdicts, anatomies and flags for aiart. Figures from the existing reviewed bodies.
import json
P = "data/threads/aiart.json"; d = json.load(open(P)); N = {n["id"]: n for n in d["nodes"]}
d["qs"] = [
 {"id": "aaq1", "kind": "facts", "q": "Does US copyright protect an image an AI made on its own?",
  "level": "leans", "says": "Leans no",
  "basis": "US copyright requires a human author. Courts refused to register an image an AI made on its own, and the Supreme Court declined to hear the appeal in 2026. The Copyright Office's January 2025 report also excludes work an AI makes on its own.",
  "quality": "court rulings and agency guidance; no Supreme Court ruling on the merits",
  "change": "A court granting copyright to an AI-made work with no human author.",
  "src": ["thaler_scotus", "usco_part2"], "indep": ["thaler_scotus", "usco_part2"], "moves": {"ar1": "fits", "ar1a": "partly"}, "checked": "2026-12"},
 {"id": "aaq2", "kind": "facts", "q": "Can AI-assisted work be copyrighted when a person shapes it?",
  "level": "leans", "says": "Leans yes, case by case",
  "basis": "The Copyright Office's January 2025 report says using AI doesn't bar copyright, and AI output can be protected where a human has determined enough of its expressive elements, such as by arranging or modifying it; human-made material in the output stays protected. Prompts alone don't qualify, because models don't follow them consistently, and revising prompts didn't change that view. The Office says further advances might change the answer.",
  "quality": "agency guidance; how much shaping is enough is decided case by case",
  "change": "Courts rejecting protection for human-arranged AI output.",
  "src": ["usco_part2", "usco_sidley", "copyrightalliance"], "indep": ["usco_part2", "usco_sidley"],
  "moves": {"ar1a": "fits", "ar1a1": "fits", "ar1a1a": "fits", "ar1": "partly"}, "checked": "2026-12"},
 {"id": "aaq3", "kind": "facts", "q": "Was training image models on artists' work without permission unlawful?",
  "level": "unknown", "says": "Unknown; courts haven't settled it",
  "basis": "In November 2025 Britain's High Court rejected Getty Images' copyright claims against Stability AI, finding the model doesn't keep or output the images it learned from; Getty won a narrow trademark point. In the US, Stability failed in April 2026 to get most of Getty's suit, alleging copying of more than 12 million photos, dismissed at an early stage.",
  "change": "A final ruling on image-model training in a major jurisdiction.",
  "src": ["getty_uk_ap", "getty_uk_fastco", "getty_us_bl", "lawsuits"], "moves": {"ar2": "partly", "ar1a2a": "partly"}, "checked": "2026-12"},
 {"id": "aaq4", "kind": "facts", "q": "Can useful models be trained only on licensed or open material?",
  "level": "leans", "says": "Leans yes, at some scale",
  "basis": "Adobe says its Firefly models were trained on Adobe Stock, openly licensed and public-domain images. Researchers report two text models trained on the openly licensed Common Pile were competitive with older models of similar computing budgets, such as Llama 1 and 2 7B. Neither shows that the most widely used models are, or could be, trained this way.",
  "quality": "one company's account and one research paper at small scale",
  "change": "Evidence that licensed-only models fall far short in use.",
  "src": ["adobe_firefly_bonus", "common_pile"], "indep": ["common_pile"], "moves": {"ar2a": "fits"}, "checked": "2026-12"},
 {"id": "aaq5", "kind": "facts", "q": "Do licensed AI models pay contributors meaningful amounts?",
  "level": "unknown", "says": "Unknown",
  "basis": "Adobe pays Stock contributors a yearly bonus at its discretion, with no published amounts or promise of future payments, and no opt-out. Getty says it shares a cut of its generator's revenue every year but gives no percentage. Both accounts come from the companies.",
  "change": "Published payment amounts for training licenses.",
  "src": ["adobe_firefly_bonus", "getty_share", "getty_aiwire"], "moves": {"ar2a1": "fits", "ar2a1a": "fits"}, "checked": "2026-12"},
 {"id": "aaq6", "kind": "values", "q": "Does directing an AI make someone the author of the result?",
  "level": "values", "says": "Values question", "moves": {"ar0": "fits", "ar1a2": "fits", "ar1a2a": "fits", "ar2": "fits", "ar1a1": "partly"}},
]
N["ar2a1a"]["flags"] = [{"f": "self-graded", "why": "Getty's revenue-sharing claims are Getty's own statements, without the percentage."}]
N["ar2a"]["flags"] = [{"f": "self-graded", "why": "What Firefly was trained on is Adobe's own account."}]
def an(k, v, vx, a, f, ch, p=None):
    N[k]["an"] = {"v": v, "vx": vx, "a": a, "f": f, "ch": ch}
    if p: N[k]["an"]["p"] = p
an("ar0", ["creativity", "access"], "Art is defined by human choices, not by the tool.",
   [{"t": "Choosing among outputs counts as making", "hit": "ar1"},
    {"t": "Choices made with tools built on others' work are still one's own", "hit": "ar2"}],
   [],
   "A widely shared test of art that excludes directed AI work.")
an("ar1", ["truth", "human dignity"], "Authorship requires making, not only choosing.",
   [{"t": "The law's line on authorship tracks what art is", "hit": "ar1a"}],
   [{"t": "The Supreme Court declined to hear the AI authorship appeal in 2026", "q": "aaq1"}],
   "Courts protecting work chosen from AI outputs alone.")
an("ar1a", ["creativity", "progress"], "Credit follows creative control over the whole.",
   [{"t": "Directing an AI gives control like directing a film", "hit": "ar1a1"},
    {"t": "Credit can rest on responsibility without doing each part", "hit": "ar1a2"}],
   [{"t": "AI output can be protected where a human set its expressive elements", "q": "aaq2"}],
   "The Copyright Office refusing human-arranged AI work.")
an("ar1a1", ["truth"], "Control, not selection, makes an author.",
   [{"t": "Revising and combining outputs adds little control", "hit": "ar1a1a"}],
   [{"t": "The Office found prompts alone don't give enough control", "q": "aaq2"}],
   "Tools that follow prompts reliably enough to give real control.")
an("ar1a1a", ["creativity", "autonomy"], "Shaping and combining is real creative work.",
   [{"t": "Editing and arranging AI output is enough shaping"}],
   [{"t": "Human arrangement or modification of AI output can be protected", "q": "aaq2"}],
   "Rulings that edited AI output still lacks a human author.")
an("ar1a2", ["creativity"], "Responsibility for the whole earns the credit.",
   [{"t": "Delegating to a model is like delegating to people", "hit": "ar1a2a"}],
   [],
   "A case where credit for directed work is widely refused.")
an("ar1a2a", ["fairness", "livelihood"], "Contributors should be named and paid.",
   [{"t": "Unpaid contribution bears on who the author is"}],
   [{"t": "25,000+ artists signed a petition against unlicensed training by Oct 2024"}],
   "Artists whose work trained models being paid and credited.")
an("ar2", ["fairness", "livelihood"], "Work built on others' unpaid labor isn't wholly one's own.",
   [{"t": "The training's unfairness carries into each output", "hit": "ar2a"}],
   [{"t": "A UK court rejected Getty's copyright claims against Stability", "q": "aaq3"}],
   "Image models trained only on consented, paid work becoming standard.")
an("ar2a", ["progress", "fairness"], "Fix unfair inputs rather than reject a new art form.",
   [{"t": "Licensed models treat artists fairly", "hit": "ar2a1"}],
   [{"t": "Adobe says Firefly used Stock, openly licensed and public-domain images", "q": "aaq4"}],
   "Evidence that licensed models can't serve the uses people want.")
an("ar2a1", ["fairness", "autonomy"], "Consent means a say in whether and how much.",
   [{"t": "Company-set terms leave artists little real choice", "hit": "ar2a1a"}],
   [{"t": "Adobe's bonus is discretionary, with no amounts and no opt-out", "q": "aaq5"}],
   "Licensing terms negotiated with artists or their groups.")
an("ar2a1a", ["fairness", "livelihood"], "Ongoing pay tied to earnings is fairer than a one-off fee.",
   [{"t": "A revenue share is meaningful without a known size"}],
   [{"t": "Getty says it shares generator revenue yearly, percentage unstated", "q": "aaq5"}],
   "The shares turning out to be tiny.")
for k in N:
    for part in ("a", "p", "f"):
        for x in N[k].get("an", {}).get(part, []): assert len(x["t"].split()) <= 15, (k, x["t"])
json.dump(d, open(P, "w"), indent=1, ensure_ascii=False); open(P, "a").write("\n"); print("ok")
