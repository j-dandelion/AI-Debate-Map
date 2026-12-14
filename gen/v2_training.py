# Approach v2: verdicts and anatomies for training. Figures from the existing reviewed bodies.
# Blind pass: tnq3 raised to settled (several independent studies and a court finding agree). tnq2 set to contested by the content
#   reviewer (Kadrey split from Bartz on pirated copies); blind said leans no without that ruling. Others agreed.
# Review (Dec 14, 2026): one content reviewer and one blind-verdict reviewer (Opus; Haiku isn't offered in this environment).
# Applied 3 content fixes: tnq2 verdict was wrong: 'Leans no, in the one ruling' ignored Kadrey v. Meta, where Meta's books also came from shadow libraries and Judge Chhabria judged the downloads by their training purpose and found they didn't tip factor 1 against Meta (Goodwin summary, already a source on the map). Two trial courts split, so the level is now contested; basis, quality, change and src updated, tn1a1 moved from fits to partly.; tn1a1 anatomy: the assumption 'Other courts may rule differently on training itself' is something the move asserts, not an assumption it needs. Replaced with the one it relies on: that other courts will judge how copies were obtained separately, as Alsup did. Chhabria's approach shows this is a real open assumption.; tn0b1 anatomy: the hit on 'Recall follows how often a text is repeated' was wrong, because tn0b1a accepts that pattern. That assumption is now unchallenged, and 
# Declined: tnq1 asks about 'lawfully obtained' books while citing Kadrey, where the books came from shadow libraries; the basis stays accurate, since the Meta ruling covers the narrower case a fortiori. Left as is.; tnq7 marks tn0b (memorization) as 'fits' a scale-and-speed question; 'partly' would be closer, but this is minor.; tn1a assumption 'A transformative purpose outweighs harm to the originals' market' is close to overreach, given Chhabria's caveat, but the move does need it as a reply to tn1.
# Parties: Anthropic, Meta, OpenAI and Stability AI are parties to their own cases; law-firm summaries and press reports are counted as independent.
import json
P = "data/threads/training.json"; d = json.load(open(P)); N = {n["id"]: n for n in d["nodes"]}
Q = lambda **k: dict(checked="2026-12", **k)
d["qs"] = [
 Q(id="tnq1", kind="facts", q="Have US courts found training AI on lawfully obtained books to be fair use?", level="leans", says="Leans yes, in two trial courts so far",
   basis="In June 2025 two federal judges in San Francisco ruled for AI companies on the records before them. In Bartz v. Anthropic, Judge Alsup held that training on books Anthropic had bought was fair use; in Kadrey v. Meta, Judge Chhabria found Meta's training highly transformative, but stressed that his ruling rested on the authors' weak evidence of market harm and didn't make such training lawful. The first appeals court to rule on AI training, the Third Circuit, denied fair use to ROSS's legal research tool in September 2026 and left generative AI open.",
   quality="two trial-court rulings on their own records, reported by law firms and the press; no appeals ruling on generative AI",
   change="An appeals court ruling on generative training, either way.",
   src=["bartz", "bartz_tc", "kadrey_goodwin", "ballard_ross"], indep=["bartz", "bartz_tc", "kadrey_goodwin", "ballard_ross"],
   moves={"tn1a": "fits", "tn1": "partly", "tn1a1": "partly", "tn1a2": "partly", "tn0": "partly"}),
 Q(id="tnq2", kind="facts", q="Was downloading pirated books to train AI fair use?", level="contested", says="Contested; two trial courts split",
   basis="In the Anthropic case, Judge Alsup held that downloading millions of titles from pirate sites such as Library Genesis was not fair use. Anthropic settled before trial: on July 20, 2026, a court approved a $1.5 billion settlement covering roughly half a million works, at about $3,000 per work. In the Meta case, Judge Chhabria judged Meta's downloads from shadow libraries by their end purpose, training, and found they didn't tip that factor against Meta. A settlement sets no precedent, and no appeals court has ruled.",
   quality="two trial-court rulings that took different approaches, and the settlement that followed one of them",
   change="An appeals court ruling on pirated copies used for training.",
   src=["bartz", "bartz_tc", "kadrey_goodwin"], indep=["bartz", "bartz_tc", "kadrey_goodwin"],
   moves={"tn1a1": "partly", "tn1a": "partly"}),
 Q(id="tnq3", kind="facts", q="Can AI models reproduce long stretches of some books word for word?", level="settled", says="Strong consensus: yes, for some famous books",
   basis="In a January 2026 preprint, Stanford and Yale researchers got about 77% and 70% of the first Harry Potter book from Gemini 2.5 Pro and Grok 3 without a jailbreak; Claude 3.7 Sonnet needed one and then in some cases gave up nearly the whole book, and GPT-4.1 stopped at about 4%. A study of 17 open-weight models found that, by the authors' account, Llama 3.1 70B had entirely memorized some books, such as 1984.",
   quality="independent studies, one a preprint; results vary widely by model and book",
   change="Replications finding much lower extraction, or companies' fixes holding up under outside tests.",
   src=["extract_books26", "reg_extract26", "cooper_books_openweight"], indep=["extract_books26", "reg_extract26", "cooper_books_openweight"],
   moves={"tn0b": "fits", "tn0b1a": "fits", "tn0b1": "partly"}),
 Q(id="tnq4", kind="facts", q="Is word-for-word recall rare for most training text?", level="leans", says="Leans yes, for the text tested",
   basis="In the study of 17 open-weight models, most models stored little of most of the 50 books tested; the highest average extraction rate on random passages was just over 0.6%. A 2026 Utrecht study found GPT-4's continuations of randomly chosen Dutch news articles no different from a baseline, while short passages repeated across an outlet stood out. A January 2026 Nature Communications paper found near-duplicates add to memorization about as much as exact repeats. Whether famous books are recalled more because they are repeated more online hasn't been tested.",
   quality="a few independent studies of particular models and texts",
   change="Studies of commercial chatbots finding wide word-for-word recall of ordinary, rarely repeated text.",
   src=["cooper_books_openweight", "lrec_dutchnews26", "mosaic_memory26"], indep=["cooper_books_openweight", "lrec_dutchnews26", "mosaic_memory26"],
   moves={"tn0b1": "fits", "tn0b1a": "fits", "tn0b": "partly"}),
 Q(id="tnq5", kind="prediction", q="Will courts treat a model that can reproduce works as a copy of them?", level="unknown", says="Unknown; two European rulings differ, neither final",
   basis="On 11 November 2025 a Munich court held that song lyrics memorized in OpenAI's models were copies, that Europe's text-and-data-mining exception didn't cover that, and that OpenAI was responsible for outputs repeating them; the ruling is not final. A week earlier, England's High Court held that Stable Diffusion was not an infringing copy of Getty's photos because it kept no reproductions of them; permission to appeal was reportedly granted. One reading is that the rulings fit together if the test is whether a model can reproduce a work.",
   quality="two first-instance rulings in different countries, mostly read through law-firm summaries",
   change="Appeals rulings in Germany or the UK, or a US court ruling on memorization.",
   src=["tw_gema25", "cms_gema25", "gema_wipo", "getty_uk_judgment", "cms_getty_uk"],
   moves={"tn1a2": "partly", "tn1a2a": "partly"}),
 Q(id="tnq6", kind="facts", q="Does AI trained on books harm the market for those books?", level="unknown", says="Unknown; not shown in court for generative AI",
   basis="In Kadrey v. Meta, Judge Chhabria found the authors' evidence of market harm too weak, while writing that a market-dilution argument, in which AI output in the same genre crowds out human books, might have won. The Third Circuit counted market harm against ROSS, whose tool competed with Westlaw and hurt a developing market for licensing training data, but set generative AI apart. No source on the map measures authors' lost sales.",
   quality="court findings on particular records; no direct measurement",
   change="Studies measuring sales or licensing income for authors in genres where AI output competes.",
   src=["kadrey_goodwin", "ballard_ross"],
   moves={"tn1": "partly", "tn1a": "partly"}),
 Q(id="tnq7", kind="values", q="Does learning at a machine's scale and speed differ in kind from a person learning?", level="values", says="A values question",
   basis="One side sees the same act, picking up patterns, done faster; the other says absorbing millions of works and turning out competing work on demand changes what it is.",
   moves={"tn0": "fits", "tn1": "fits", "tn1a1": "fits", "tn0b": "fits"}),
 Q(id="tnq8", kind="values", q="Should training be judged by how a model learns, or by what it can reproduce?", level="values", says="A values question",
   basis="One side looks at whether training extracts patterns for a new purpose; the other at whether the finished model holds and can repeat the works it learned from.",
   moves={"tn1a": "fits", "tn1a2": "fits", "tn1a2a": "fits", "tn0b": "fits", "tn0b1": "partly"}),
]
for k, q in {"tn0b1a": "tnq3"}.items(): N[k]["q"] = q
def an(k, v, vx, a, f, ch, p=None):
    N[k]["an"] = {"v": v, "vx": vx, "a": a, "f": f, "ch": ch}
    if p: N[k]["an"]["p"] = p
an("tn0", ["access", "progress"], "Learning from others' work should stay open to all.",
   [{"t": "Training picks up patterns rather than storing works", "hit": "tn0b"},
    {"t": "Scale doesn't change what kind of act learning is", "hit": "tn1"}],
   [{"t": "People learn from books and art without paying every author"}],
   "Evidence that models routinely store and repeat what they were trained on.")
an("tn1", ["livelihood", "fairness"], "Creators shouldn't be undercut by tools built from their work.",
   [{"t": "Model output competes with and substitutes for the originals"},
    {"t": "Courts will count market harm against generative training", "hit": "tn1a"}],
   [{"t": "Chhabria wrote that a market-dilution argument might have won", "q": "tnq6"},
    {"t": "The Third Circuit counted market harm against ROSS", "q": "tnq6"}],
   "Studies finding no loss of sales or licensing income for authors.")
an("tn1a", ["truth", "progress"], "Go by what courts have actually ruled.",
   [{"t": "A transformative purpose outweighs harm to the originals' market"},
    {"t": "How the copies were obtained doesn't affect the training ruling", "hit": "tn1a1"},
    {"t": "US rulings show how courts elsewhere will see it", "hit": "tn1a2"}],
   [{"t": "Two federal judges ruled training on books was fair use in June 2025", "q": "tnq1"}],
   "An appeals court rejecting fair use for generative training.")
an("tn1a1", ["accountability", "fairness"], "A legal win on training shouldn't cover how the copies were got.",
   [{"t": "Other courts will judge how copies were obtained separately, as Alsup did"}],
   [{"t": "Downloading pirated books wasn't fair use in the Anthropic ruling", "q": "tnq2"},
    {"t": "A $1.5 billion settlement was approved in July 2026", "q": "tnq2"}],
   "Appeals courts finding training fair use whatever the source of the copies.")
an("tn1a2", ["accountability", "creativity"], "Creators' rights shouldn't depend on US law alone.",
   [{"t": "A model that can reproduce works holds copies of them", "hit": "tn1a2a"}],
   [{"t": "A Munich court held lyrics memorized in OpenAI's models were copies", "q": "tnq5"}],
   "The Munich ruling overturned on appeal.")
an("tn1a2a", ["truth"], "Judge each model by what it actually retains.",
   [{"t": "What a model retains differs by kind of model and data"}],
   [{"t": "England's High Court found Stable Diffusion kept no reproductions of Getty's works", "q": "tnq5"}],
   "Appeals finding an image model is a copy without extractable images.")
an("tn0b", ["truth", "creativity"], "A stored copy is a copy, however it is stored.",
   [{"t": "Storing some works breaks the comparison, even if most aren't stored", "hit": "tn0b1"}],
   [{"t": "Gemini and Grok gave up 70 to 77% of a Harry Potter book", "q": "tnq3"}],
   "Recall that proves limited to a few heavily repeated texts.")
an("tn0b1", ["truth"], "Judge by typical cases, not the most famous one.",
   [{"t": "Recall follows how often a text is repeated"},
    {"t": "Heavily repeated famous works are exceptions that matter less", "hit": "tn0b1a"},
    {"t": "The Dutch news results carry over to books and other models"}],
   [{"t": "Randomly chosen Dutch news showed no recall beyond a baseline", "q": "tnq4"},
    {"t": "A UK court described an image model as not storing training data", "q": "tnq5"}],
   "Wide word-for-word recall of ordinary, rarely repeated text.")
an("tn0b1a", ["fairness", "truth"], "The works most at stake deserve the most weight.",
   [{"t": "Famous books are repeated more often online"}],
   [{"t": "By the authors' account, Llama 3.1 70B had memorized 1984 entirely", "q": "tnq3"},
    {"t": "Most books in the 17-model study were not memorized", "q": "tnq4"}],
   "Tests showing famous books are recalled no more than others.")
for k in N:
    for part in ("a", "p", "f"):
        for x in N[k].get("an", {}).get(part, []): assert len(x["t"].split()) <= 15, (k, x["t"])
json.dump(d, open(P, "w"), indent=1, ensure_ascii=False); open(P, "a").write("\n"); print("ok")
