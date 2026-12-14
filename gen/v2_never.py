# Approach v2: verdicts and anatomies for never. Figures from the existing reviewed bodies.

# Review (Dec 14, 2026): one content reviewer and one blind-verdict reviewer (Opus; Haiku isn't offered in this environment).
# Applied 13 content fixes: nvq2: question now asks whether companies obtained pirated work for training; basis adds the June 2025 ruling (reported by The Next Web) that Anthropic's pirate-library downloads were not fair use and that training on bought books was, so the leans verdict has an independent court finding behind it, not only a settlement. Copyright Alliance labelled as representing copyright owners.; nvq3: question reworded to 'by one person or many'; as written ('one person') the answer is trivially no, while the basis and the unknown verdict are about collective refusal.; nvq5 and n6a1 anatomy: sources say 41% of US workers farmed in 1900 (about 40%) and 1.9% in 2000, not 'close to half'; question, basis and fact item corrected.; nvq6: removed 'many farm families paid for that over decades', which no body or source states; replaced with the reply's own concession that displacement was real.; nvq7: 'eve
# Declined: Bodies n6a and n6a1 (outside this change) say farms employed 'close to half' of US workers around 1900; sources say 41%. Worth a body fix in a later run.; n6 body says the ERS page gives no employment figures while n6a1 cites the ERS report for them; the full 2005 report does give 41% and 1.9%, so the bodies should be reconciled later.; nvq9 bundles n3a, n3a1, n3a1a (whether 'never' is a moral verdict or a negotiating position) with the condemn-others question; could be its own values question,
# Values-heavy debate: most end points are values; only n2b1 (facts) and n6a1 (prediction) link to questions, both unknown.
# Blind kept against: nvq4 stays unknown (blind: leans yes); the body says the study's strength can't be judged from its summary.
#   nvq5 stays settled (blind: leans) now that the 41% and 1.9% figures are traced to the 2005 USDA report via strategy+business.
import json
P = "data/threads/never.json"; d = json.load(open(P)); N = {n["id"]: n for n in d["nodes"]}
Q = lambda **k: dict(checked="2026-12", **k)
d["qs"] = [
 Q(id="nvq1", kind="facts", q="Do some AI uses have benefits that independent experts recognize?", level="settled", says="Strong consensus: yes, for some uses",
   basis="AlphaFold's protein predictions earned a share of the 2024 Chemistry Nobel. In Sweden's MASAI trial, which covered more than 100,000 women, mammograms read with AI support found more cancers without more false alarms, with radiologists still making the calls. Insilico Medicine says its rentosertib, found with AI, began its final-stage trial in July 2026; that is the company's own report.",
   quality="a Nobel award and a large screening trial; the drug news is a company report",
   change="Follow-up work showing the screening gains or the protein predictions don't hold up.",
   src=["nobel", "masai", "insilico"], indep=["nobel", "masai"],
   moves={"n1": "fits", "n1a1": "partly"}),
 Q(id="nvq2", kind="facts", q="Did some AI companies obtain pirated work to train their models?", level="leans", says="Leans yes, for at least one company",
   basis="The Next Web reports that in a June 2025 ruling a judge found Anthropic's download of millions of books from pirate libraries was not fair use; the same ruling found training on lawfully bought books was fair use. Anthropic then settled for $1.5 billion before a jury weighed the piracy claim, and a judge approved the deal in July 2026. A settlement is not a verdict. The Copyright Alliance, which represents copyright owners, tracks other AI copyright lawsuits that are still open.",
   quality="one company's case, known from a news report of a court ruling and settlement; other cases are unresolved",
   change="Court findings, in this or other cases, on what training data was used and how it was obtained.",
   src=["bartz", "lawsuits"], indep=["bartz"],
   moves={"n2a": "fits", "n2a1": "partly", "n2a1a": "partly"}),
 Q(id="nvq3", kind="facts", q="Does refusing to use AI, by one person or many, slow how the most advanced AI gets built?", level="unknown", says="Unknown; nothing on the map measures it",
   basis="The case that it doesn't is reasoning: a few labs and governments decide on the largest training runs, and one user is a tiny share of demand. The case that it can is that many people refusing together can shift norms and politics. The International AI Safety Report 2026, as heise reported, found safety practices insufficient, which is the worry behind the call to refuse. No study on the map measures how refusal or user demand affects frontier training.",
   quality="arguments on both sides, with no direct study",
   change="Evidence on whether drops in user demand, alone or in organized campaigns, have changed labs' training plans.",
   src=["iasr_sum"], moves={"n2b": "partly", "n2b1": "partly"}),
 Q(id="nvq4", kind="facts", q="Do most people who oppose AI say proof of benefit wouldn't change their view?", level="unknown", says="Unknown; one study says yes, with no figures here",
   basis="A study, 'The Moralization of Artificial Intelligence', found that most participants did not oppose using AI, and that most of those who did said their view would stay the same even if AI proved beneficial. The summary on the map gives no sample size or percentages, and the study describes survey respondents, not every critic.",
   quality="one study, known here only from a summary",
   change="Larger or repeated surveys reporting how often opponents' views shift with evidence of benefit.",
   src=["moral"], moves={"n5": "fits", "n5a": "partly"}),
 Q(id="nvq5", kind="facts", q="Did US farm jobs fall from about two in five workers to a small share?", level="settled", says="Strong consensus: yes",
   basis="Farms employed about 41% of US workers in 1900 and about 2% by 2000, according to a 2005 USDA Economic Research Service report and a strategy+business article that cites it. The USDA overview ties the century's changes in farming to productivity growth, wider markets and consumer influence, and gives no figures on tractors themselves.",
   quality="a government report and a business article on long-run employment records",
   change="Historical employment data showing a very different farm share.",
   src=["ers_transform", "sb_farmjobs"], indep=["ers_transform", "sb_farmjobs"],
   moves={"n6": "partly", "n6a1": "fits"}),
 Q(id="nvq6", kind="prediction", q="Will AI's displacement of workers be absorbed the way farm mechanization's was?", level="unknown", says="Unknown; too early to tell",
   basis="Farm employment fell over the whole 20th century while, the reply says, living standards rose for nearly everyone; it grants that the displacement was real. The tractor comparison comes from a Startup Fortune opinion piece. Critics point to a difference: the farmer owned the tractor and kept the gains, while much generative AI replaces a worker's output. Nothing on the map measures the path or pace of AI's displacement.",
   quality="a historical analogy and an opinion piece",
   change="Several years of data on workers whose tasks AI takes over: new jobs, wages, and how long the shift takes.",
   src=["tractor_sf", "ers_transform", "sb_farmjobs"], moves={"n6": "partly", "n6a": "partly", "n6a1": "partly"}),
 Q(id="nvq7", kind="values", q="Is using a product wrong because of whom it pays, even when the use itself does no harm?", level="values", says="A values question",
   basis="One side holds that each use adds demand, data and revenue for companies whose practices are the problem, as in a boycott; the other that a boycott is a strategy, and that it doesn't make every user a wrongdoer.",
   moves={"n1a": "fits", "n1a1": "fits", "n1a1a": "fits", "n2b": "partly"}),
 Q(id="nvq8", kind="values", q="Does a wrong in how AI was built call for refusal or for repair?", level="values", says="A values question",
   basis="One side holds that a wrong that is still going on justifies refusing the product; the other that wrongs in how things were made are usually met with acknowledgment, compensation and better rules.",
   moves={"n2a": "fits", "n2a1": "fits", "n2a1a": "fits"}),
 Q(id="nvq9", kind="values", q="Can a firm personal line against AI justify condemning people who don't hold it?", level="values", says="A values question",
   basis="One side holds that bright lines resist rationalizing and pressure, and that 'never' can work as a group's bargaining position; the other that a personal commitment needs little defense, while a rule for everyone needs much more.",
   moves={"n3": "partly", "n3a": "fits", "n3a1": "fits", "n3a1a": "fits", "n4": "fits", "n4a": "fits", "n4a1": "fits"}),
]
for k, q in {"n2b1": "nvq3", "n6a1": "nvq6"}.items(): N[k]["q"] = q
def an(k, v, vx, a, f, ch, p=None):
    N[k]["an"] = {"v": v, "vx": vx, "a": a, "f": f, "ch": ch}
    if p: N[k]["an"]["p"] = p
an("n0", ["accountability", "fairness"], "What a tool is built on and enables matters morally.",
   [{"t": "No use of AI is worth its costs", "hit": "n1"},
    {"t": "No fix short of refusal can reach AI's harms", "hit": "n2"},
    {"t": "Using AI makes each user share in its harms", "hit": "n4a1"}],
   [{"t": "Some AI was built on scraped and, in some cases, pirated work", "q": "nvq2"}],
   "Uses with clear benefits and no link to the harms critics name.")
an("n1", ["progress", "care for the vulnerable"], "Judge AI by what particular uses do for people.",
   [{"t": "The literal claim, all AI, is the one worth answering", "hit": "n1a"}],
   [{"t": "AlphaFold's protein predictions shared the 2024 Chemistry Nobel", "q": "nvq1"},
    {"t": "AI-supported mammograms found more cancers without more false alarms", "q": "nvq1"}],
   "Evidence that the cited benefits don't hold up in practice.")
an("n1a", ["accountability", "creativity"], "Hold a few companies to account for scraped work.",
   [{"t": "Generative AI has no uses that clearly outweigh its harms", "hit": "n1a1"}],
   [{"t": "Chatbots and image generators were trained on scraped work"}],
   "Generative tools built only on consented work, sold by many makers.")
an("n1a1", ["access", "care for the vulnerable"], "Uses that help disabled people and outsiders count.",
   [{"t": "A use can be judged apart from the company it pays", "hit": "n1a1a"}],
   [{"t": "Generative AI can describe photos for blind people"}],
   "Showing these uses feed harms that outweigh the help.")
an("n1a1a", ["accountability", "fairness"], "Who you pay matters, not only what you buy.",
   [{"t": "Each use adds meaningful demand or revenue for big companies"},
    {"t": "A boycott can change how the companies behave"}],
   [{"t": "Every prompt adds demand, and often revenue, for the maker"}],
   "Uses that send no money or data to a large company.")
an("n2", ["progress", "accountability"], "Fix harms with rules, not abstention.",
   [{"t": "Every harm of AI can be reduced by policy", "hit": "n2a"},
    {"t": "The fixes will actually be adopted"}],
   [{"t": "Energy, water, bias, job and deepfake harms each have policy remedies"}],
   "A serious harm that no rule or repair could reach.")
an("n2a", ["fairness", "creativity"], "Benefiting from a wrong shares in it.",
   [{"t": "Using a product shares in wrongs done to make it", "hit": "n2a1"}],
   [{"t": "A court found one AI company downloaded millions of pirated books", "q": "nvq2"}],
   "Consent and payment for the work models were trained on.")
an("n2a1", ["progress", "fairness"], "Repair a wrong instead of refusing its benefits.",
   [{"t": "The wrong is in the past, like the cited examples", "hit": "n2a1a"}],
   [{"t": "Much of medicine and industry has tainted origins people still use"}],
   "A wrong that is still going on and can't be repaired.")
an("n2a1a", ["fairness", "livelihood"], "An ongoing wrong calls for refusal, not later repair.",
   [{"t": "Most creators haven't been paid for their work"},
    {"t": "Repair won't come without refusal"}],
   [{"t": "AI copyright lawsuits are still being fought and tracked", "q": "nvq2"}],
   "Consent and payment for creators becoming the norm.")
an("n2b", ["safety"], "Don't feed a race that could end in catastrophe.",
   [{"t": "Each user's demand helps justify bigger models", "hit": "n2b1"},
    {"t": "Advanced AI could become uncontrollable"}],
   [{"t": "The AI Safety Report 2026, per heise, found safety practices insufficient"}],
   "Evidence that user demand has no effect on labs' training plans.",
   p=[{"t": "Without refusal, demand keeps pushing ever bigger models"}])
an("n2b1", ["safety", "accountability"], "Put effort where frontier AI decisions are made.",
   [{"t": "Safety rules can actually be passed and enforced"},
    {"t": "Individual refusals won't add up to political pressure"}],
   [{"t": "A few labs and governments decide on the largest training runs", "q": "nvq3"}],
   "Evidence that mass refusal changed how labs build AI.")
an("n3", ["truth"], "Weigh AI's trade-offs like those of phones or meat.",
   [{"t": "AI's harms are like those of other accepted products"},
    {"t": "An inconsistent line is likely a gut reaction", "hit": "n3a"}],
   [{"t": "Many critics accept trade-offs on phones, cars and meat"}],
   "A clear difference that sets AI apart from those products.")
an("n3a", ["livelihood", "fairness"], "Collective refusal protects creative workers' bargaining power.",
   [{"t": "'Never' works like a strike, with something to bargain for", "hit": "n3a1"},
    {"t": "Refusal only has leverage if nobody crosses the line"}],
   [{"t": "Many creative communities treat 'never use AI' like a strike"}],
   "A refusal with exceptions keeping the same leverage.")
an("n3a1", ["truth"], "A position should say what would satisfy it.",
   [{"t": "'Never' has no conditions behind it", "hit": "n3a1a"}],
   [{"t": "Picket lines say what would bring them down"}],
   "Critics naming concrete demands that would end the refusal.")
an("n3a1a", ["fairness", "autonomy"], "Consent and payment come before acceptance.",
   [{"t": "Critics would soften once their demands are met"},
    {"t": "Companies can meet the demands"}],
   [{"t": "Critics ask for consent, payment, opt-in data, labels and worker protections"}],
   "Critics keeping 'never' after products meet their demands.")
an("n4", ["truth"], "Ethics means weighing outcomes, not keeping clean.",
   [{"t": "A bright line can't be good ethics", "hit": "n4a"},
    {"t": "Abstaining does little about the harm it targets"}],
   [{"t": "Abstaining protects the abstainer more than it reduces harm"}],
   "Evidence that refusal reduces the harms it targets.")
an("n4a", ["autonomy", "accountability"], "Firm commitments resist rationalizing and social pressure.",
   [{"t": "A respected personal bright line can justify a rule for everyone", "hit": "n4a1"}],
   [{"t": "Vegetarianism and refusing to cross picket lines are respected bright lines"}],
   "An argument that AI's specific harms don't justify this line.")
an("n4a1", ["autonomy"], "People may hold rules for themselves without imposing them.",
   [{"t": "Ordinary use isn't itself a wrong"}],
   [{"t": "A rule for everyone needs a stronger argument than a personal one"}],
   "A sound case that ordinary use makes users complicit in harms.")
an("n5", ["truth"], "Understand why people hold a view.",
   [{"t": "A view held regardless of benefits isn't based on reasons", "hit": "n5a"}],
   [{"t": "In one study, most AI opponents said benefits wouldn't change their view", "q": "nvq4"}],
   "Studies showing opponents' views shift with evidence of benefit.")
an("n5a", ["truth", "fairness"], "Answer a view's strongest form, on both sides.",
   [{"t": "Pro-AI views rest on identity just as much"}],
   [{"t": "Where a belief comes from doesn't decide whether it's true"}],
   "Showing identity explanations reliably pick out false views.")
an("n6", ["progress", "livelihood"], "Labor-saving tools raise living standards over time.",
   [{"t": "Workers replaced by AI will share in the gains", "hit": "n6a"}],
   [{"t": "Machines let a small share of farm workers feed everyone", "q": "nvq5"}],
   "AI displacing workers with no broad rise in living standards.",
   p=[{"t": "AI's labor savings will raise living standards, as farm machines did"}])
an("n6a", ["livelihood", "fairness"], "Ask who keeps the gains from a new tool.",
   [{"t": "People replaced by AI won't share in the wider gains", "hit": "n6a1"}],
   [{"t": "Farmers who bought tractors kept farming and kept the gains"}],
   "Displaced workers sharing broadly in the gains from AI.")
an("n6a1", ["progress", "livelihood"], "Judge mechanization by its long-run record.",
   [{"t": "AI's displacement will follow farming's path"},
    {"t": "Long-run gains justify costs borne by those displaced"}],
   [{"t": "Farm jobs fell from about 41% of US workers in 1900 to about 2%", "q": "nvq5"}],
   "AI's displacement proving faster or less absorbed than farming's.",
   p=[{"t": "Living standards will rise broadly despite AI displacing work"}])
for k in N:
    for part in ("a", "p", "f"):
        for x in N[k].get("an", {}).get(part, []): assert len(x["t"].split()) <= 15, (k, x["t"])
json.dump(d, open(P, "w"), indent=1, ensure_ascii=False); open(P, "a").write("\n"); print("ok")
