# Approach v2: verdicts and anatomies for responsible. Figures from the existing reviewed bodies.
# Blind pass: rsq1 raised to settled (the different approaches are documented law). Others agreed.
# Review (Dec 14, 2026): one content reviewer and one blind-verdict reviewer (Opus; Haiku isn't offered in this environment).
# Applied 3 content fixes: rsq2 basis: the Character.AI wrongful-death case (Garcia) settled in January 2026 (fortune_cai_settle, already in sources.json and used in kids) and was later dismissed with prejudice, so the speech question was never decided there. Basis now says so, quality says 'a case that later settled', and the source is added to src.; rs2 'what would change it': 'cases where users had no way to catch the tool's flaw' is already met (rs2a's teenager example), and rs2's claim is about professionals. Now 'careful professionals', which a fair holder of rs2 could accept.
# Declined: rsq3 asks about 'lawyers' while its basis says 'filers' (sanctions also hit people without lawyers). Minor; the question matches rs2's wording.; rsq1 'leans no' is fair; the EU date (products placed on the market after Dec 8, 2026) matches the European Commission page.; rs1 'what would change it' includes 'courts ruling chatbot output protected speech', which is partly a legal rather than moral test, but rs1's own claim is that courts are treating chatbots as products, so it fits.
# Both end points (rs1a, rs2a) are values end points, so none links to a question. The opening rs0 is a question and takes no anatomy.
import json
P = "data/threads/responsible.json"; d = json.load(open(P)); N = {n["id"]: n for n in d["nodes"]}
Q = lambda **k: dict(checked="2026-12", **k)
d["qs"] = [
 Q(id="rsq1", kind="facts", q="Do major legal systems agree on who is liable for AI harms?", level="settled", says="Strong consensus: no; they take different approaches",
   basis="The EU's revised Product Liability Directive covers software, including AI systems, so their makers can be held liable for defects; it applies to products placed on the market after December 8, 2026. In England, a July 2026 statement by the UK Jurisdiction Taskforce, an initiative backed by the Ministry of Justice, concluded that common law is flexible enough to handle AI harms and that the UK's product-liability law generally doesn't apply to AI supplied only as software or as a service, as A&O Shearman summarizes it. In China, opinions issued by the Supreme People's Court on September 7, 2026, guidance rather than legislation, keep fault-based liability as the default, as Greenberg Traurig reports.",
   quality="the European Commission's account of its own law and law firms' summaries of the English and Chinese positions",
   change="Major legal systems moving to a shared approach to who answers for AI harms.",
   src=["ec_pld", "aos_ukjt26", "gt_china_spc26"], indep=["aos_ukjt26", "gt_china_spc26"],
   moves={"rs0": "fits"}),
 Q(id="rsq2", kind="facts", q="Do US courts treat chatbot output as a product rather than protected speech?", level="unknown", says="Unknown; one early ruling, still being decided",
   basis="A federal judge let a wrongful-death suit against Character.AI go forward, rejecting the company's bid to dismiss it and saying the company hadn't explained why chatbot output counts as protected speech. The case then settled in January 2026, so that ruling won't be tested on appeal. Bloomberg Law reports that some argue chatbot output deserves free-speech protection, like books or video games, and that courts are now being asked to decide. Senators have proposed applying product-liability law to AI.",
   quality="one ruling at an early stage of a case that later settled, and news reporting on open cases",
   change="Appeals-court rulings on whether chatbot output is a product or protected speech.",
   src=["garcia_ruling", "chatbot_speech", "fortune_cai_settle"], moves={"rs1": "partly", "rs1a": "partly"}),
 Q(id="rsq3", kind="facts", q="Are lawyers, rather than chatbot makers, held responsible for AI-invented citations?", level="leans", says="Leans yes, so far",
   basis="Bloomberg Law reports that AI-faked cases have become a core issue for judges, and courts have sanctioned filers in hundreds of cases over citations an AI invented. The cases reported on the map sanction the people who filed; none holds a chatbot maker responsible.",
   quality="news reporting on court sanctions",
   change="A court holding a chatbot maker liable for citations its tool invented.",
   src=["halluc_bl"], indep=["halluc_bl"], moves={"rs2": "fits", "rs2a": "partly"}),
 Q(id="rsq4", kind="prediction", q="Would liability for misuse make makers lock tools down for everyone?", level="unknown", says="Unknown; too early to tell",
   basis="The EU's revised liability directive applies only to products placed on the market after December 8, 2026, so there is no record yet of how makers respond. No study on the map measures how liability rules change what AI tools allow.",
   quality="a forecast with no direct evidence yet",
   change="Evidence from the EU or US courts on how makers change their tools after liability rules take effect.",
   src=["ec_pld"], moves={"rs1": "partly", "rs1a": "fits"}),
 Q(id="rsq5", kind="values", q="How should liability weigh accountability against keeping useful tools available?", level="values", says="A values question",
   basis="One side holds that the companies that build and sell AI should answer for harm, as makers of other products do. The other warns that liability for every misuse would lock tools down for everyone, and some argue chatbot output deserves speech protection.",
   moves={"rs1": "fits", "rs1a": "fits"}),
 Q(id="rsq6", kind="values", q="How should responsibility split between those who build AI and those who use it?", level="values", says="A values question",
   basis="One side holds that professionals who use tools answer for their own work. The other holds that when a system's flaws are hidden or its design nudges trust, blaming users alone lets makers off the hook, and that responsibility should follow knowledge and control.",
   moves={"rs0": "fits", "rs1": "partly", "rs2": "fits", "rs2a": "fits"}),
]
def an(k, v, vx, a, f, ch, p=None):
    N[k]["an"] = {"v": v, "vx": vx, "a": a, "f": f, "ch": ch}
    if p: N[k]["an"]["p"] = p
an("rs1", ["accountability", "safety"], "Those who make and sell a product answer for its defects.",
   [{"t": "Liability won't cost safe users useful tools", "hit": "rs1a"},
    {"t": "Chatbot output is a product, not protected speech", "hit": "rs1a"}],
   [{"t": "A judge let a wrongful-death suit against Character.AI go forward", "q": "rsq2"},
    {"t": "Senators have proposed applying product-liability law to AI", "q": "rsq2"}],
   "Courts ruling chatbot output protected speech, or liability shown to strip away useful tools.",
   p=[{"t": "Courts will increasingly treat chatbots as products"}])
an("rs1a", ["access", "progress"], "Keep useful tools open to people who use them safely.",
   [{"t": "Makers would respond to liability by restricting everyone"},
    {"t": "Liability would cover every misuse, not only defects"}],
   [{"t": "Some argue chatbot output deserves speech protection, like books", "q": "rsq2"}],
   "Evidence that makers held to product liability keep their tools broadly open.",
   p=[{"t": "Broad liability will lead makers to lock tools down"}])
an("rs2", ["accountability"], "People answer for the work they put their name to.",
   [{"t": "Users can see and check what the tool does", "hit": "rs2a"},
    {"t": "What holds for professionals holds for other users too", "hit": "rs2a"}],
   [{"t": "Lawyers are sanctioned for fake AI citations; chatbot makers aren't", "q": "rsq3"}],
   "Cases where careful professionals had no way to catch the tool's flaw.")
an("rs2a", ["accountability", "care for the vulnerable"], "Responsibility should follow knowledge and control.",
   [{"t": "Makers know more about their tools' flaws than users do"},
    {"t": "Design can nudge people to trust the tool"}],
   [],
   "Evidence that users can readily see and check the tools' flaws.")
for k in N:
    for part in ("a", "p", "f"):
        for x in N[k].get("an", {}).get(part, []): assert len(x["t"].split()) <= 15, (k, x["t"])
json.dump(d, open(P, "w"), indent=1, ensure_ascii=False); open(P, "a").write("\n"); print("ok")
