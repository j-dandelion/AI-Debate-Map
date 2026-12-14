# Approach v2: verdicts and anatomies for milcos. Figures from the existing reviewed bodies.
# Blind pass: mcq5 raised to settled (a matter of record, independently reported). Kept against: mcq4 stays unknown (blind: leans yes; the panel was divided).
# Review (Dec 14, 2026): one content reviewer and one blind-verdict reviewer (Opus; Haiku isn't offered in this environment).
# Applied 6 content fixes: mcq1: basis states the government opposed rehearing on November 18, which comes from the Lawfare Nov 20 analysis (lawfare_enbanc), not Reuters (Oct 13); added it to src and indep.; mcq4 says-line: 'disputed in the other case' overstated it; the California ruling called the overall security-risk evidence slim but the sources don't show it addressing the operation account. Now 'the other court weighed the risk evidence differently'.; mcq5 question: Microsoft ended certain subscriptions for one unit, not the whole customer; 'cut off a military customer' -> 'cut off services to a military customer'.; mcq5 moves: removed mc1a 'partly'. mc1a (elected officials decide) makes no claim about whether suppliers have enforced terms, so a 'partly fits' tag on it was misleading.; mcq6 basis: attributed the cloud-only / OpenAI-run safeguards / existing-law description to 'the Pentagon's reading'. The b
# Declined: mcq4 level: an appeals majority's findings are decent evidence for 'yes', but only one court addressed the operation and its details aren't public; 'unknown' is defensible, 'contested' would also be. Left as is.; mcq3 'leans yes' on one opinion piece: the directive's status as internal policy is close to definitional, so leans is if anything cautious; left.; mc1 anatomy: assumption 'Anthropic's stated limits reflect safety, not other motives' could take hit mc1a (Pentagon officials called the li
# Anthropic is a party to this dispute (see the debate's balance note); its stated reasons stay attributed to it,
# and no verdict rests on its own account. The existing 'balance' field is kept as it is.
import json
P = "data/threads/milcos.json"; d = json.load(open(P)); N = {n["id"]: n for n in d["nodes"]}
Q = lambda **k: dict(checked="2026-12", **k)
d["qs"] = [
 Q(id="mcq1", kind="facts", q="Was it lawful for the Pentagon to brand Anthropic a supply-chain risk?", level="contested", says="Contested; two courts split and appeals are pending",
   basis="In August 2026 a federal judge in California held one designation unlawful, finding First Amendment retaliation and that it exceeded the statute's authority; NPR reports she called the evidence of a security risk slim. She rejected Anthropic's separate challenge to the presidential directive. On September 25 a divided D.C. Circuit panel upheld a second designation under a 2018 supply-chain law, saying the test is what Anthropic does regardless of why, and Judge Henderson dissented. Anthropic and The Hill describe the two rulings as in conflict on the First Amendment; the D.C. court said its case was different. Anthropic asked for rehearing on October 13 and the government opposed it on November 18, and the Justice Department filed a notice of appeal of the California ruling on October 26, according to Bloomberg as summarized by AI Weekly.",
   quality="court rulings, as reported by news outlets and law firms; both cases are on appeal",
   change="Rulings on the D.C. rehearing petition and the Ninth Circuit appeal, or a Supreme Court decision.",
   src=["npr_lin_aug", "taft_lin", "ctv_dc", "hill_dc", "cn_dc", "reuters_rehear", "lawfare_enbanc", "aiweekly_appeal"], indep=["npr_lin_aug", "taft_lin", "ctv_dc", "hill_dc", "cn_dc", "reuters_rehear", "lawfare_enbanc"],
   moves={"mc0": "fits", "mc2": "partly", "mc2a": "partly", "mc2a1": "partly", "mc2a1a": "partly"}),
 Q(id="mcq2", kind="facts", q="Are Anthropic's models reliable enough for mass surveillance or fully autonomous weapons?", level="unknown", says="Unknown; the main account is Anthropic's own",
   basis="Anthropic said its models were not yet capable enough to support mass surveillance or fully autonomous weapons safely, citing the risk of misidentifying a target, escalating a conflict or making a lethal decision that can't be reversed, and said these were not permanent limits. Anthropic is a party to the dispute. A Pentagon spokesperson said the department had no interest in those uses. No independent test of the models for these uses is on the map.",
   quality="a party's own statement, with no outside evaluation",
   change="An independent evaluation of how current models perform at target identification or surveillance tasks.",
   src=["tc_pentagon"], moves={"mc1": "partly", "mc1a": "partly"}),
 Q(id="mcq3", kind="facts", q="Is the main US rule on autonomous weapons one the Pentagon can change itself?", level="leans", says="Leans yes",
   basis="An Oxford researcher, Brianna Rosen, notes in an opinion piece that DoD Directive 3000.09 on autonomous weapons, from January 2023, is internal policy rather than a statute, so the department can change it without Congress. She also argues that current law falls short on AI surveillance and autonomous weapons, and that contract terms can't replace real governance.",
   quality="one expert's opinion piece on the legal status of a published directive",
   change="A statute or binding rule covering these uses that the department can't change on its own.",
   src=["rosen_ox"], indep=["rosen_ox"], moves={"mc1a1": "fits", "mc1a1a": "partly"}),
 Q(id="mcq4", kind="facts", q="Did vendor limits create real uncertainty during a military operation?", level="unknown", says="Unknown; one court's account, and the other court weighed the risk evidence differently",
   basis="The D.C. Circuit majority described a dispute over whether Anthropic's contract limits barred use of Claude in an ongoing overseas operation, and cited instances where Claude's restrictions stopped it from doing tasks government users asked for. It found the Pentagon had ample support for treating Claude's integration as a national security risk. The California judge called the evidence of a security risk slim, and Anthropic says its objections were about how its models would be used, not a security flaw. The sources on the map don't give the operation's details.",
   quality="findings by two courts that weighed it differently",
   change="Public records of the operation, or a final appeals ruling on the evidence.",
   src=["cn_dc", "ctv_dc", "npr_lin_aug"], moves={"mc1a1a": "partly", "mc2a1": "partly", "mc2a1a": "partly"}),
 Q(id="mcq5", kind="facts", q="Has a major supplier cut off services to a military customer under its usage terms?", level="settled", says="Strong consensus: yes; one documented case",
   basis="In September 2025 Microsoft ended certain subscriptions held by Israel's Ministry of Defense, covering Azure cloud storage and some AI services, after a Guardian report that Unit 8200 stored data from intercepted phone calls on Azure. Microsoft's president said its standard terms bar mass surveillance of civilians. TechCrunch reported the decision while Microsoft's review was still under way. The customer was a foreign government's unit, not the supplier's home government, and the cutoff came after the fact.",
   quality="news reporting of a company's own announced decision",
   change="Reporting that the cutoff was reversed or never took effect.",
   src=["tc_msft_8200"], indep=["tc_msft_8200"], moves={"mc1a2": "fits"}),
 Q(id="mcq6", kind="prediction", q="Will limits written into a military AI contract hold in practice?", level="unknown", says="Unknown; untested",
   basis="OpenAI says its contract lets the department use its models for all lawful purposes while banning deliberate domestic surveillance of U.S. persons and independently directing autonomous weapons where law or policy requires human control; after criticism it added language on commercially acquired personal information. Sam Altman said the Pentagon accepted the same two prohibitions Anthropic had asked for. Critics say the first version didn't bar collecting public or commercially acquired information and that the weapons provision could change. OpenAI describes its terms as resting on cloud-only deployment, safeguards it runs and existing law, rather than limits a vendor invokes on a given mission.",
   quality="one company's description of its own contract, plus critics' readings",
   change="Reporting on how the contract terms are applied or enforced during actual use.",
   src=["openai_dow", "nbc_openai_alter", "axios_openai_mar1"], moves={"mc1a1a1": "partly", "mc1a1": "partly"}),
 Q(id="mcq7", kind="prediction", q="Will penalizing Anthropic deter other AI companies from setting military-use limits?", level="unknown", says="Unknown",
   basis="It was the first time the supply-chain-risk label was publicly applied to a US company, under laws an Oxford researcher says were aimed at vendors tied to adversaries such as Huawei. The Pentagon went on to approve AI models from xAI, Google and six other companies for classified systems. OpenAI signed a contract with stated limits of its own and said it did not think Anthropic should be designated a risk. Nothing on the map measures whether other labs changed their policies.",
   quality="events and an opinion piece; the deterrent effect is a forecast",
   change="Evidence that labs dropped or kept military-use limits after the designation.",
   src=["rosen_ox", "crs_if13217", "hsf_dccir_anthropic", "openai_dow"], moves={"mc2": "partly", "mc2a": "partly", "mc1a1a1": "partly"}),
 Q(id="mcq8", kind="values", q="Who should decide how AI may be used in war: its maker or the government that buys it?", level="values", says="A values question",
   basis="One side holds that the maker knows its system's limits and may refuse uses it judges unsafe; the other that elected officials and the chain of command answer for military decisions and a vendor should not hold a veto over them.",
   moves={"mc0": "fits", "mc1": "fits", "mc1a": "fits", "mc1a1": "fits", "mc1a1a": "fits", "mc1a2": "fits"}),
 Q(id="mcq9", kind="values", q="May a government go beyond declining to buy and penalize a supplier over its limits?", level="values", says="A values question",
   basis="One side holds that branding a domestic supplier a risk for its usage limits punishes it for a policy stance; the other that a supplier whose limits may bind an operation is a real dependency, whatever its reasons.",
   moves={"mc2": "fits", "mc2a": "fits", "mc2a1": "fits", "mc2a1a": "fits"}),
]
for k, q in {"mc1a1a1": "mcq6", "mc2a1a": "mcq1"}.items(): N[k]["q"] = q
def an(k, v, vx, a, f, ch, p=None):
    N[k]["an"] = {"v": v, "vx": vx, "a": a, "f": f, "ch": ch}
    if p: N[k]["an"]["p"] = p
an("mc1", ["safety", "accountability"], "Those who know a system's failure modes should say so.",
   [{"t": "The maker, not the buyer, should make the final call", "hit": "mc1a"},
    {"t": "Anthropic's stated limits reflect safety, not other motives"}],
   [{"t": "Anthropic says its models aren't yet reliable enough for these uses", "q": "mcq2"}],
   "Independent tests showing the models perform these tasks reliably.",
   p=[{"t": "Limits can be lifted as models become more reliable"}])
an("mc1a", ["accountability", "safety"], "Those who answer to voters should make military decisions.",
   [{"t": "A vendor's limits intrude on operational decisions", "hit": "mc1a2"},
    {"t": "Writing its intentions into a contract would cost the department something", "hit": "mc1a1"}],
   [{"t": "A Pentagon spokesperson said it had no interest in those uses"}],
   "Evidence that officials planned the uses the limits rule out.")
an("mc1a1", ["accountability"], "Stated intentions should be written down.",
   [{"t": "A clause recording intent costs the department nothing", "hit": "mc1a1a"}],
   [{"t": "DoD Directive 3000.09 is internal policy, not a statute", "q": "mcq3"}],
   "A binding law covering these uses that the department can't change.")
an("mc1a1a", ["safety", "accountability"], "Military tools must work when it matters.",
   [{"t": "Vendor limits can't be written to avoid mid-operation disputes", "hit": "mc1a1a1"}],
   [{"t": "The D.C. Circuit described a dispute during an overseas operation", "q": "mcq4"},
    {"t": "A January 2026 memo directed 'any lawful use' clauses into contracts"}],
   "Contracts with vendor limits working without disputes during operations.")
an("mc1a1a1", ["safety", "accountability"], "Limits and reliability can sit in one contract.",
   [{"t": "OpenAI's terms limit the same uses Anthropic's did"},
    {"t": "Written limits will hold once the models are in use"}],
   [{"t": "OpenAI says its contract bars deliberate domestic surveillance", "q": "mcq6"}],
   "Reporting that OpenAI's limits were changed or not applied.",
   p=[{"t": "Contract limits plus vendor safeguards can satisfy both sides"}])
an("mc1a2", ["accountability", "privacy"], "Suppliers may refuse uses their terms forbid.",
   [{"t": "Enforcing terms against a foreign military resembles doing so at home"}],
   [{"t": "Microsoft cut services to an Israeli military unit in 2025", "q": "mcq5"}],
   "A principled reason why a home government should be treated differently.")
an("mc2", ["fairness", "safety"], "Punishing caution teaches the industry to drop it.",
   [{"t": "Ending purchases and branding a risk are one penalty", "hit": "mc2a"},
    {"t": "Other labs will read the penalty as the price of limits"},
    {"t": "The designation was aimed at the limits, not a real risk", "hit": "mc2a1a"}],
   [{"t": "It was the first public use of the label on a US company", "q": "mcq7"},
    {"t": "A California judge found the designation was unlawful retaliation", "q": "mcq1"}],
   "Labs keeping their military-use limits after the designation.",
   p=[{"t": "Fewer labs will set limits on military use"}])
an("mc2a", ["accountability", "autonomy"], "A buyer may choose suppliers whose terms it accepts.",
   [{"t": "Declining to buy and branding a risk can be judged separately"},
    {"t": "The designation can be set aside when judging the government's response", "hit": "mc2a1"}],
   [{"t": "The order gave agencies six months to switch suppliers"}],
   "Evidence that the choice not to buy was itself retaliation.")
an("mc2a1", ["fairness", "truth"], "Security labels need evidence behind them.",
   [{"t": "One trial court's view of the evidence is the right one", "hit": "mc2a1a"}],
   [{"t": "The judge called the security-risk evidence slim, per NPR", "q": "mcq1"},
    {"t": "Anthropic won four of its five claims", "q": "mcq1"}],
   "Higher courts finding the evidence of risk sufficient.")
an("mc2a1a", ["safety", "accountability"], "Judge a supplier by what it does, not why.",
   [{"t": "Refusing a contract term isn't protected speech"},
    {"t": "The 2018 law reaches domestic suppliers over usage limits"}],
   [{"t": "A 2-1 D.C. Circuit panel upheld a separate designation", "q": "mcq1"}],
   "The D.C. Circuit granting rehearing and ruling the other way.")
for k in N:
    for part in ("a", "p", "f"):
        for x in N[k].get("an", {}).get(part, []): assert len(x["t"].split()) <= 15, (k, x["t"])
json.dump(d, open(P, "w"), indent=1, ensure_ascii=False); open(P, "a").write("\n"); print("ok")
