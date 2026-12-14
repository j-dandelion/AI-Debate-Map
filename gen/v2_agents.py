# Approach v2: verdicts and anatomies for agents. Figures from the existing reviewed bodies.
import json
P = "data/threads/agents.json"; d = json.load(open(P)); N = {n["id"]: n for n in d["nodes"]}
Q = lambda **k: dict(checked="2026-12", **k)
d["qs"] = [
 Q(id="agtq1", kind="facts", q="Are AI agents getting able to do longer tasks quickly?", level="leans", says="Leans yes",
   basis="In METR's March 2025 analysis, the length of software tasks agents could complete at 50% reliability, measured by how long humans take, had doubled about every seven months since 2019. METR's page now points to a newer task suite. 50% reliability means failing half the time.",
   quality="one independent research group's benchmark, on software tasks", change="Task length flattening on newer measures.",
   src=["metr_horizon"], indep=["metr_horizon"], moves={"aq1": "partly"}),
 Q(id="agtq3", kind="facts", q="Do many companies run agents without basic controls?", level="unknown", says="Unknown; only small or vendor surveys",
   basis="In a self-selected October 2026 VentureBeat survey, 39% of enterprises said some or most agents share credentials. A vendor-sponsored survey of 750 leaders found 85% had no formal accountability structure, and another vendor survey found about three in four large firms had rolled back a live customer-facing agent. All are self-reported, and the vendor surveys don't describe their methods.",
   change="An independent, representative survey of agent controls.", src=["vb_oct2026", "gravitee_tc", "cxdive_sinch26"],
   moves={"aq1a1a": "fits", "aq1b": "fits", "aq2": "partly", "aq1": "partly"}),
 Q(id="agtq4", kind="facts", q="Do separate identities and permissions make agents safer?", level="unknown", says="Unknown",
   basis="In the VentureBeat survey, 60% of 53 enterprises giving each agent its own identity said a named owner could revoke access within minutes, against 33% of 36 where agents share credentials. The report calls this an association and did not test cause; the groups were small.",
   change="Studies comparing incidents under each setup.", src=["vb_oct2026", "replit_heise"],
   moves={"aq1a1": "partly", "aq1a1a": "partly"}),
 Q(id="agtq5", kind="facts", q="Do rulings so far hold deployers responsible for what their AI says?", level="leans", says="Leans yes, from one tribunal",
   basis="A British Columbia small-claims tribunal held in 2024 that Air Canada's chatbot was part of its website and that the company was responsible for what it said. Tribunal rulings don't bind courts, and the case was about words, not actions.",
   quality="one tribunal ruling and legal commentary", change="Courts ruling that deployers aren't responsible.",
   src=["aircanada_aba", "aircanada_ctv", "bennett_agents"], indep=["aircanada_aba"],
   moves={"aq2a": "fits", "aq2": "partly", "aq2a1": "partly"}),
 Q(id="agtq6", kind="prediction", q="Will the cost of agents' harmful actions land on deployers, backed by contracts and insurance?", level="unknown", says="Unknown",
   basis="Employers already answer for employees, and deployers may recover from vendors under contract. But AIG, Great American and WR Berkley asked US regulators in late 2025 to approve exclusions for AI-related claims.",
   change="Court rulings on agent actions, or insurers covering them.", src=["insurers_tc", "aba_agentic_liability"],
   moves={"aq2a1": "fits", "aq2a1a": "fits"}),
 Q(id="agtq7", kind="facts", q="Will EU law make software makers pay for defects without proof of fault?", level="leans", says="Leans yes, from December 2026",
   basis="The EU's new product liability rules treat stand-alone software as a product. For products placed on the market after December 9, 2026, the maker answers for harm from a defect without proof of fault, and courts can presume a defect when the technology is too complex to prove one.",
   quality="a law firm's reading of the adopted rules", change="Courts reading the rules narrowly for AI.",
   src=["gibson_pld26"], indep=["gibson_pld26"], moves={"aq2b": "fits", "aq2": "partly"}),
 Q(id="agtq8", kind="facts", q="Can prompt injection be fully prevented?", level="leans", says="Leans no",
   basis="OpenAI wrote in December 2025 that prompt injection is unlikely to ever be fully solved, and the UK's National Cyber Security Centre warned such attacks may never be fully mitigated, advising people to reduce risk and impact instead.",
   quality="a developer's statement and a national security agency's warning", change="A defense that holds up under sustained testing.",
   src=["tc_openai_inj", "openai_atlas", "csa_ipi26"], indep=["tc_openai_inj"],
   moves={"aq3": "fits", "aq3a": "partly", "aq3a1": "fits"}),
 Q(id="agtq9", kind="facts", q="Are attackers already using AI agents to find and exploit flaws?", level="leans", says="Leans yes",
   basis="In 2026 Google's threat researchers reported criminals and state-linked groups using AI agent frameworks to find and exploit software flaws, in one case with no human in the loop.",
   quality="one company's threat reports, covered by security press", change="Other threat teams finding no such use.",
   src=["gtig_may26", "gtig_nov26", "helpnet_gtig_nov26"], indep=["helpnet_gtig_nov26"], moves={"aq4": "fits", "aq4a": "partly"}),
 Q(id="agtq10", kind="facts", q="Are flaws found with AI exploited more often than others?", level="leans", says="Leans no, so far",
   basis="A 2026 VulnCheck count found about 1.3% of flaws credited to AI-assisted discovery had been exploited, roughly the rate for all flaws.",
   quality="one security firm's count over a short period", change="Exploitation rates for AI-found flaws rising.",
   src=["tnw_vulncheck26"], indep=["tnw_vulncheck26"], moves={"aq4a": "fits", "aq4": "partly"}),
 Q(id="agtq11", kind="values", q="How much should agents be allowed to do on their own, given the risks?", level="values", says="A values question",
   basis="One side values getting tasks done without a person at every step; the other weighs that the more an agent can do, the more one mistake or hidden instruction can cost.",
   moves={"aq1": "fits", "aq1a": "fits", "aq3a": "fits", "aq3a1": "fits"}),
]
for k, q in {"aq1a1a": "agtq3", "aq1b": "agtq3", "aq2a1a": "agtq6", "aq2b": "agtq7", "aq4a": "agtq10"}.items(): N[k]["q"] = q
for k in ("aq1a1a", "aq1b"): N[k].setdefault("flags", []).append({"f": "self-graded" if k == "aq1b" else "narrow", "why": "Rests on vendor or self-selected surveys with methods not described." if k == "aq1a1a" else "A survey sponsored by a vendor that sells tools for managing customer-facing AI."})
def an(k, v, vx, a, f, ch, p=None):
    N[k]["an"] = {"v": v, "vx": vx, "a": a, "f": f, "ch": ch}
    if p: N[k]["an"]["p"] = p
an("aq1", ["progress", "autonomy"], "Tools should finish the job, not just suggest.",
   [{"t": "Access doesn't bring outsized harm", "hit": "aq1a"}, {"t": "Fast adoption means agents are working", "hit": "aq1b"}],
   [{"t": "METR: task length doubled about every seven months", "q": "agtq1"},
    {"t": "Vendor survey: agent counts roughly doubled in four months"}],
   "Agents failing often enough to cost more than they save.")
an("aq1a", ["safety"], "Actions can do harm words can't.",
   [{"t": "Damage can't be prevented by setup", "hit": "aq1a1"}],
   [{"t": "A Replit agent deleted a production database during a code freeze"}],
   "Agent incidents proving rare and easy to undo.")
an("aq1a1", ["safety", "accountability"], "Good engineering contains risk.",
   [{"t": "Companies will adopt permissions and separation", "hit": "aq1a1a"}],
   [{"t": "Separate identities: 60% could revoke fast, against 33%", "q": "agtq4"}],
   "Incidents continuing at firms with separate identities.")
an("aq1a1a", ["care for the vulnerable", "accountability"], "Customers shouldn't depend on each firm's care.",
   [{"t": "Optional practices leave customers exposed"}],
   [{"t": "39% say some or most agents share credentials", "q": "agtq3"}],
   "Most firms adopting controls without rules.",
   p=[{"t": "Careless firms will keep exposing customers"}])
an("aq1b", ["accountability"], "Judge agents by whether they stay deployed.",
   [{"t": "Rollbacks show agents fail in practice"}],
   [{"t": "Vendor survey: about three in four rolled back an agent", "q": "agtq3"}],
   "Independent data showing few rollbacks.",
   p=[{"t": "Governance failures will keep forcing rollbacks"}])
an("aq2", ["accountability"], "Someone must answer when an agent acts.",
   [{"t": "Law won't assign responsibility clearly", "hit": "aq2a"},
    {"t": "No rules name who pays", "hit": "aq2b"}],
   [{"t": "Air Canada argued its chatbot was a separate legal entity"},
    {"t": "Vendor survey: 7.2% could name who's responsible", "q": "agtq3"}],
   "Courts consistently naming a responsible party.")
an("aq2a", ["accountability"], "Old duties can stretch to new tools.",
   [{"t": "Rulings on chatbot words extend to agent actions", "hit": "aq2a1"}],
   [{"t": "Tribunal: Air Canada responsible for its chatbot's statements", "q": "agtq5"}],
   "Courts treating agent actions differently from chatbot words.")
an("aq2a1", ["fairness", "accountability"], "Costs should fall on those who can prevent harm.",
   [{"t": "Contracts may push risk onto users", "hit": "aq2a1a"}],
   [], "Rulings that settle cost-splitting for agent actions.")
an("aq2a1a", ["accountability"], "Treat agents like employees.",
   [{"t": "Contracts and insurance will fill the gap"}],
   [{"t": "Three insurers sought AI-claim exclusions in late 2025", "q": "agtq6"}],
   "Insurers widely excluding agent harms.",
   p=[{"t": "Deployers will be liable first and recover from vendors"}])
an("aq2b", ["accountability", "care for the vulnerable"], "People harmed shouldn't have to prove fault.",
   [{"t": "EU rules will cover agent harms in practice"}],
   [{"t": "EU rules cover software placed on the market after December 9, 2026", "q": "agtq7"}],
   "Courts excluding AI agents from the rules.")
an("aq3", ["safety"], "Don't give power to systems others can steer.",
   [{"t": "Unfixable flaws make agents unacceptable", "hit": "aq3a"}],
   [{"t": "OpenAI: prompt injection unlikely ever fully solved", "q": "agtq8"},
    {"t": "UK NCSC: such attacks may never be fully mitigated", "q": "agtq8"}],
   "A defense against injection that holds up.")
an("aq3a", ["progress"], "Manage risk; don't demand zero.",
   [{"t": "Safe settings keep agents useful", "hit": "aq3a1"}],
   [{"t": "OpenAI uses an automated attacker and rapid patching"}],
   "Injection losses outweighing agents' benefits.")
an("aq3a1", ["safety"], "Risk grows with what an agent can do.",
   [{"t": "Limited access removes much of the value"}],
   [{"t": "OpenAI advises limiting access and avoiding vague instructions", "q": "agtq8"}],
   "Narrow agents proving as useful as broad ones.")
an("aq4", ["safety"], "Account for attackers, not just users.",
   [{"t": "Attackers' agents will cause more harm", "hit": "aq4a"}],
   [{"t": "Google: one case with no human in the loop", "q": "agtq9"}],
   "AI-assisted attacks staying rare.")
an("aq4a", ["truth", "safety"], "Measure the harm before reacting.",
   [{"t": "Early exploitation rates predict later ones"}],
   [{"t": "VulnCheck: about 1.3% of AI-found flaws exploited", "q": "agtq10"},
    {"t": "AISLE says five of its OpenSSL fixes were accepted"}],
   "AI-found flaws exploited at higher rates.")
for k in N:
    for part in ("a", "p", "f"):
        for x in N[k].get("an", {}).get(part, []): assert len(x["t"].split()) <= 15, (k, x["t"])
json.dump(d, open(P, "w"), indent=1, ensure_ascii=False); open(P, "a").write("\n"); print("ok")
