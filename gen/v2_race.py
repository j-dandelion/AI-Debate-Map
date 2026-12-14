# Approach v2: verdicts and anatomies for race. Figures from the existing reviewed bodies.
import json
P = "data/threads/race.json"; d = json.load(open(P)); N = {n["id"]: n for n in d["nodes"]}
Q = lambda **k: dict(checked="2026-12", **k)
d["qs"] = [
 Q(id="rcq1", kind="facts", q="How far behind the US are China's best AI models?", level="leans", says="Leans months, not years",
   basis="Epoch AI found every frontier model since 2023 was built in the US, with Chinese models trailing by an average of seven months (four to 14). Microsoft put the gap at under six months. President Trump said after the September 2026 summit that the US leads by at least a year, a claim by one of the two rivals.",
   quality="one tracking group's index plus company and political claims", change="Chinese models reaching or passing the frontier.",
   src=["epoch_uschina_eci", "csis_china", "ms_diffusion_nov2025", "pbs_summit"], indep=["epoch_uschina_eci"],
   moves={"rc0": "fits", "rc4": "partly", "rc6a": "partly"}),
 Q(id="rcq2", kind="facts", q="Have leading AI labs loosened pause pledges amid competition?", level="leans", says="Leans yes",
   basis="In February 2026 Anthropic's revised scaling policy dropped its implied pause promise, by GovAI's analysis, and Anthropic gave rivals' behavior as a reason. In July, reviewers for a Future of Life Institute index said Anthropic, OpenAI, Google DeepMind and Meta had all weakened or dropped earlier pause commitments.",
   quality="the labs' own documents read by outside analysts", change="Labs restoring binding pause commitments.",
   src=["anthropic_rsp3", "govai_rsp3", "axios_fli_jul26"], indep=["govai_rsp3", "axios_fli_jul26"],
   moves={"rc1": "fits", "rc1a": "partly", "rc1a2": "fits"}),
 Q(id="rcq3", kind="facts", q="Have US chip export limits slowed China's AI?", level="unknown", says="Unknown",
   basis="Council on Foreign Relations experts judged in 2026 that the US lead is holding; other analysts argue the limits pushed China to build its own chips, and DeepSeek's 2026 model was tuned for Huawei chips. Both are expert judgments, not measurements of the limits' effect.",
   change="Studies separating the limits' effect from other causes of China's progress.", src=["cfr_ds4", "natrev_controls"],
   moves={"rc1a": "partly", "rc1a1": "partly"}),
 Q(id="rcq4", kind="prediction", q="Will federal action override state AI safety laws?", level="unknown", says="Unknown",
   basis="A December 2025 executive order set up a task force to challenge state AI laws, and a March 2026 White House framework asked Congress to override state laws. California's SB 53 has been in force since January 2026.",
   change="Congress passing preemption, or courts ruling on the challenges.", src=["tnw_preempt26", "ca_sb53"],
   moves={"rc1a2a": "partly", "rc1a2a1": "fits"}),
 Q(id="rcq5", kind="facts", q="Do Chinese rules restrict what chatbots say about politics?", level="leans", says="Leans yes",
   basis="Beijing requires generative AI to follow 'core socialist values', and the Financial Times reported in 2024 that regulators test models on politics and that popular chatbots decline topics such as Tiananmen.",
   quality="official rules and press reporting", change="Evidence that Chinese chatbots answer such questions freely.",
   src=["techcrunch_cn_genai", "euronews_cac"], indep=["techcrunch_cn_genai", "euronews_cac"],
   moves={"rc3a": "fits", "rc3": "partly"}),
 Q(id="rcq6", kind="facts", q="Are Chinese open models gaining ground with developers?", level="leans", says="Leans yes",
   basis="Hugging Face's spring 2026 report put Chinese open-weight models at 41% of its downloads, ahead of US models. An investor's analysis of OpenRouter data put them at about 61% of tokens by May 2026, up from about 2% in late 2024.",
   quality="platform data and one investor's analysis", change="Chinese models' share of downloads and use falling.",
   src=["tc_openrace26", "eo_hf41_26", "wing_openweight26"], indep=["tc_openrace26"],
   moves={"rc4a2": "fits", "rc4a": "partly"}),
 Q(id="rcq7", kind="facts", q="Is China ahead of the US in everyday AI use?", level="contested", says="Contested",
   basis="A 2024 SAS survey had 83% of Chinese organizations using generative AI against 65% of US ones, while Microsoft's estimate had 15.4% of working-age people in China using AI against 26.3% in the US. CSIS concluded it is unclear China has an adoption advantage.",
   quality="surveys measuring different things", change="Comparable measures of use in both countries.",
   src=["csis_hedged", "stimson_burrows"], indep=["csis_hedged"], moves={"rc4a1": "partly", "rc4a": "partly"}),
 Q(id="rcq8", kind="prediction", q="Will US-China AI talks limit what either side builds?", level="unknown", says="Unknown",
   basis="In September 2026 the two governments agreed to a channel for AI incidents and a dialogue on risks. It sets no development limits, and no verification method has been published.",
   change="Talks producing agreed limits with a way to check them.", src=["pbs_summit", "brookings_uschina", "warrocks_aihotline"],
   moves={"rc5": "partly", "rc5a": "fits"}),
 Q(id="rcq9", kind="prediction", q="Will the most widely spread models set speech and data defaults abroad?", level="unknown", says="Unknown",
   basis="Microsoft, a competitor, reported DeepSeek gaining in Africa and strongest in China, Russia, Iran, Cuba and Belarus. Whether wide use carries a model maker's speech and data rules with it hasn't been measured on the map.",
   change="Studies of how imported models change local norms.", src=["ms_h2_2025", "stimson_burrows"],
   moves={"rc3a1a": "fits", "rc2a": "partly", "rc3a1": "partly"}),
 Q(id="rcq10", kind="facts", q="Is the capacity to build frontier AI concentrated in the US and China?", level="leans", says="Leans yes",
   basis="Epoch AI found every frontier model since 2023 was built in the US. Microsoft said the US and China host 86% of the world's data-center capacity, without saying how it measured that. JPMorgan's Center for Geopolitics said the US remains ahead in frontier models and compute.",
   quality="one tracking index plus company and bank analyses", change="Frontier models coming from other countries.",
   src=["epoch_uschina_eci", "ms_diffusion_nov2025", "jpm_cfg"], indep=["epoch_uschina_eci", "jpm_cfg"],
   moves={"rc6a": "fits", "rc6": "partly"}),
 Q(id="rcq11", kind="values", q="Is staying ahead of China worth the safety risks of racing?", level="values", says="A values question",
   basis="One side weighs an authoritarian rival setting the terms; the other weighs corners cut under pressure and harms that happen wherever models are built.",
   moves={"rc0": "fits", "rc1": "fits", "rc2": "fits", "rc2a": "fits", "rc3a1": "partly"}),
 Q(id="rcq12", kind="values", q="Is the gap between US and Chinese state control of AI big enough to justify racing?", level="values", says="A values question",
   basis="China requires chatbots to follow state values; the US government sets content principles for AI it buys and uses face recognition in immigration enforcement. How much these differences matter is a judgment.",
   moves={"rc3": "fits", "rc3a": "fits", "rc3a2": "fits"}),
]
for k, q in {"rc1a1": "rcq3", "rc1a2a1": "rcq4", "rc3a1a": "rcq9", "rc4a1": "rcq7", "rc4a2": "rcq6", "rc5a": "rcq8"}.items(): N[k]["q"] = q
def an(k, v, vx, a, f, ch, p=None):
    N[k]["an"] = {"v": v, "vx": vx, "a": a, "f": f, "ch": ch}
    if p: N[k]["an"]["p"] = p
an("rc0", ["autonomy", "safety"], "Democracies, not autocracies, should shape powerful AI.",
   [{"t": "Racing doesn't cost safety", "hit": "rc1"}, {"t": "Who leads decides how AI is used", "hit": "rc2"},
    {"t": "The contest is democracy against dictatorship", "hit": "rc3"}, {"t": "There is a race with a clear winner", "hit": "rc4"},
    {"t": "Racing and slowing are the only choices", "hit": "rc5"}, {"t": "Only two countries matter", "hit": "rc6"}],
   [{"t": "Chinese models trail by about seven months on Epoch's index", "q": "rcq1"}],
   "Evidence that China's lead would not change how AI is used.",
   p=[{"t": "If democracies slow down, China sets the terms"}])
an("rc1", ["safety"], "Safety shouldn't bend to competition.",
   [{"t": "Competition pressure leads labs to cut testing", "hit": "rc1a"}],
   [], "Labs keeping full testing while racing.",
   p=[{"t": "Racing pressure will push safety aside"}])
an("rc1a", ["safety", "progress"], "Compete and stay careful.",
   [{"t": "Chip limits slow China without hurting US safety", "hit": "rc1a1"},
    {"t": "US labs keep their safety programs under pressure", "hit": "rc1a2"}],
   [{"t": "CFR experts judged in 2026 that the US lead is holding", "q": "rcq3"}],
   "Labs cutting safety work to keep pace.")
an("rc1a1", ["truth"], "Judge policies by their side effects.",
   [{"t": "Export limits are speeding China's chip independence"}],
   [{"t": "DeepSeek's 2026 model was tuned for Huawei chips", "q": "rcq3"}],
   "China's chipmaking stalling under the limits.",
   p=[{"t": "Limits may backfire by building China's own supply"}])
an("rc1a2", ["safety", "accountability"], "Hold labs to their safety promises.",
   [{"t": "Voluntary pledges bend under competition", "hit": "rc1a2a"}],
   [{"t": "Anthropic dropped its implied pause promise in February 2026", "q": "rcq2"},
    {"t": "FLI reviewers: four labs weakened pause commitments", "q": "rcq2"}],
   "Labs restoring binding pause commitments.")
an("rc1a2a", ["accountability", "safety"], "Binding law beats voluntary pledges.",
   [{"t": "State laws will hold", "hit": "rc1a2a1"}],
   [{"t": "California's SB 53 in force since January 2026", "q": "rcq4"},
    {"t": "EU enforcement for the most capable models began August 2026"}],
   "The laws being struck down or not enforced.")
an("rc1a2a1", ["accountability"], "Check whether laws will last.",
   [{"t": "Federal action will override state safety laws"}],
   [{"t": "December 2025 order set up a task force against state AI laws", "q": "rcq4"}],
   "Courts or Congress leaving state laws in place.",
   p=[{"t": "State safety laws may be replaced by a weaker national standard"}])
an("rc2", ["care for the vulnerable"], "Focus on how AI is used, not who builds it.",
   [{"t": "Leadership doesn't shape norms", "hit": "rc2a"}],
   [], "Evidence that a US lead reduces harms at home.")
an("rc2a", ["autonomy", "privacy"], "Defaults on speech and data matter.",
   [{"t": "Leading systems set others' defaults"}], [],
   "Countries adopting models without their makers' norms.",
   p=[{"t": "Democracies in the lead mean better norms on surveillance and speech"}])
an("rc3", ["truth", "privacy"], "Look at how AI is actually controlled.",
   [{"t": "The two systems differ less than claimed", "hit": "rc3a"}],
   [{"t": "US immigration agents use a face-recognition app on people they stop"},
    {"t": "A 2025 study: China's state is usually a non-controlling investor"}],
   "Evidence of sharply stronger state control in China.")
an("rc3a", ["autonomy", "accountability"], "Independent courts and free speech matter.",
   [{"t": "The differences justify racing", "hit": "rc3a1"},
    {"t": "Only China sets content rules for AI", "hit": "rc3a2"}],
   [{"t": "China requires AI to follow 'core socialist values'", "q": "rcq5"},
    {"t": "Chatbots tested on politics decline topics like Tiananmen", "q": "rcq5"}],
   "Evidence that Chinese AI firms resist state access in practice.")
an("rc3a1", ["safety", "autonomy"], "Trust and careful use protect democracy.",
   [{"t": "Speed isn't what keeps democratic values ahead", "hit": "rc3a1a"}],
   [], "Evidence that first movers set lasting norms.")
an("rc3a1a", ["autonomy"], "Speed matters because defaults spread.",
   [{"t": "Countries adopt cheap, capable, easy models"}],
   [{"t": "Microsoft: DeepSeek gaining in Africa", "q": "rcq9"}],
   "Countries choosing models on trust rather than price.",
   p=[{"t": "The widest-spread model shapes speech and data rules abroad"}])
an("rc3a2", ["autonomy", "truth"], "Apply the same standard to both governments.",
   [{"t": "Purchase rules are a form of content control"}],
   [{"t": "A 2025 order set 'ideological neutrality' rules for federal AI purchases"}],
   "The rules being dropped or proving toothless.")
an("rc4", ["truth"], "Define the goal before racing toward it.",
   [{"t": "There is no clear finish line", "hit": "rc4a"}],
   [{"t": "Trump: US leads by at least a year", "q": "rcq1"},
    {"t": "Epoch: Chinese models trail by about seven months", "q": "rcq1"}],
   "A shared definition of what winning means.")
an("rc4a", ["progress"], "The frontier is where advantage lasts.",
   [{"t": "A frontier lead turns into lasting advantage", "hit": "rc4a1"},
    {"t": "Frontier leads decide what gets used", "hit": "rc4a2"}],
   [{"t": "JPMorgan: US ahead in frontier models and compute", "q": "rcq10"}],
   "China gaining lasting advantage without the frontier.")
an("rc4a1", ["access"], "Advantage comes from wide use.",
   [{"t": "Adoption matters more than frontier models"}],
   [{"t": "SAS: 83% of Chinese organizations used generative AI, 65% in US", "q": "rcq7"},
    {"t": "Microsoft: 15.4% use in China, 26.3% in US", "q": "rcq7"}],
   "Frontier leaders capturing most of the gains.",
   p=[{"t": "A lead in everyday use may outlast a model lead"}])
an("rc4a2", ["access"], "Watch what developers actually pick.",
   [{"t": "Developer downloads predict what gets used widely"}],
   [{"t": "Chinese models: 41% of Hugging Face downloads, spring 2026", "q": "rcq6"},
    {"t": "About 61% of OpenRouter tokens by May 2026", "q": "rcq6"}],
   "Chinese open models' share falling.",
   p=[{"t": "A frontier lead may not decide what gets used"}])
an("rc5", ["safety"], "Rivals can manage shared risks while competing.",
   [{"t": "Talks can reduce risk without slowing work", "hit": "rc5a"}],
   [{"t": "September 2026: channel for AI incidents agreed", "q": "rcq8"},
    {"t": "1963 hotline was followed by 1987 risk-reduction centers"}],
   "Talks collapsing or producing nothing.")
an("rc5a", ["truth", "safety"], "Judge agreements by what they limit.",
   [{"t": "Incident channels don't change development"}],
   [{"t": "No verification method has been published", "q": "rcq8"}],
   "Talks producing limits with verification.",
   p=[{"t": "Talks will stay technical exchanges, not arms control"}])
an("rc6", ["access", "fairness"], "Other countries' choices matter too.",
   [{"t": "Buyers decide which models spread", "hit": "rc6a"}],
   [{"t": "UAE adoption 64.0%, Singapore 60.9%, US 28.3% (Microsoft)"}],
   "Buyers having no real choice of models.")
an("rc6a", ["truth"], "Power sits with those who can build.",
   [{"t": "Building capacity matters more than use"}],
   [{"t": "Microsoft: US and China host 86% of data-center capacity", "q": "rcq10"}],
   "Other countries building frontier models.")
for k in N:
    for part in ("a", "p", "f"):
        for x in N[k].get("an", {}).get(part, []): assert len(x["t"].split()) <= 15, (k, x["t"])
json.dump(d, open(P, "w"), indent=1, ensure_ascii=False); open(P, "a").write("\n"); print("ok")
