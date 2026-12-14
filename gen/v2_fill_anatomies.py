# Approach v2: anatomies for moves that lacked one. Figures from the existing reviewed bodies and question bases.
# Review (Dec 14, 2026, Opus): applied 15 fixes: agents aq0: added METR's task-length doubling (agtq1, leans) so the neutral opening's facts aren't only agent errors and scrapped projects.; connect h1a1: added unchallenged assumption that teenagers, not vulnerable adults, are the main group at risk (the body names this gap).; conscious cn0: Rethink Priorities fact now says 'not decisively', as the body and cnq1 do.; dctown dc0: poll items now carry the Change Research source and the March 2025 to April 2026 dates; added Loudoun's tax-cut claim (dcq2) to balance three anti-data-center facts.; ethical et0: 'Reported licensing deals' narrowed to 'deals with reported prices', matching etq1.; kids kd0: attributed the 64%/51% figures to Pew and
# Safe to re-run: a move whose `an` already matches is left alone; a different existing `an` stops the script.
# Opening questions (side q) get a neutral anatomy: values at stake, premises the question takes for granted
# (marked shared, or linked to the reply that challenges them), facts from the body or the debate's question bases.
# They take no 'ch', since a question has no position to give up.
import json

def an(v, vx, a, f, ch=None, p=None):
    x = {"v": v, "vx": vx}
    if a: x["a"] = a
    x["f"] = f
    if ch: x["ch"] = ch
    if p: x["p"] = p
    return x

A = {
 "agents": {
  "aq0": an(["autonomy", "safety", "accountability"], "Weighs getting tasks done unattended against what one mistake can cost.",
   [{"t": "Agents will be given real access to act for people", "shared": True},
    {"t": "Someone should answer when an agent gets something wrong", "shared": True}],
   [{"t": "Nylas says 54% of surveyed organizations had an agent error in 90 days"},
    {"t": "In that survey, incidents rose from 45% to 70% as agent numbers grew"},
    {"t": "Gartner forecasts over 40% of agentic AI projects scrapped by end of 2027"},
    {"t": "METR (2025): length of tasks agents finish half the time doubled every seven months", "q": "agtq1"}]),
 },
 "auto": {
  "au1b1a": an(["truth"], "Claims about understanding should rest on tests that match the real task.",
   [{"t": "A world model has to capture causes, not just positions and dates"},
    {"t": "What models learn in a closed game says little about open language"}],
   [{"t": "The Othello models were trained on game data, a narrow task", "q": "auq7"},
    {"t": "The space-and-time authors say their findings aren't a causal world model", "q": "auq7"}],
   ch="Similar internal structure found for causes in the open world, in general-purpose models."),
  "au3b1": an(["truth", "progress"], "A fixable design flaw shouldn't be treated as a built-in limit.",
   [{"t": "Labs will adopt scoring that penalizes confident errors"},
    {"t": "Fewer confident errors are worth slightly lower accuracy"}],
   [{"t": "OpenAI says GPT-5 hallucinates significantly less, though the problem remains", "q": "auq4"},
    {"t": "In OpenAI's comparison, abstaining more cut errors at a small accuracy cost", "q": "auq4"}],
   ch="Independent tests showing models still guess confidently after scoring changes.",
   p=[{"t": "Rewarding abstention will cut confident errors"}]),
 },
 "bubble": {
  "bb0": an(["livelihood", "progress"], "Weighs AI's possible payoff against losses for people who never bet on it.",
   [{"t": "A price bubble and a useful technology can exist together", "shared": True}],
   [{"t": "Big Tech's 2026 capital spending runs to hundreds of billions, mostly for AI", "q": "bbq1"},
    {"t": "Some AI chip and power stocks fell 20% to 60% from 2026 peaks"},
    {"t": "The dot-com crash wiped out companies while the internet kept growing"}]),
 },
 "career": {
  "cr0": an(["livelihood"], "Turns on whether skills learned now still pay off for people starting out.",
   [{"t": "AI could replace whole jobs, not just tasks within them", "hit": "cr2"}],
   [{"t": "45% of employed US adults used generative AI for work in May 2026"},
    {"t": "Young workers' employment in the most AI-exposed jobs fell nearly 4% in a year", "q": "crq1"},
    {"t": "Stanford's lab says that pattern alone doesn't show AI caused it", "q": "crq2"},
    {"t": "Vanguard finds young graduates in exposed jobs only modestly below trend", "q": "crq2"}]),
 },
 "connect": {
  "h1a1": an(["care for the vulnerable", "accountability"], "Once a harm is recognized, companies and lawmakers can limit it.",
   [{"t": "Age limits keep minors away from companion chatbots", "hit": "h1a1a"},
    {"t": "The new laws will be enforced and work as intended"},
    {"t": "Teenagers, not vulnerable adults, are the main group at risk"}],
   [{"t": "Character.AI and Meta have barred minors from their AI chatbots"},
    {"t": "California and New York have passed laws on companion chatbots"}],
   ch="Evidence that the age limits and laws fail to reduce harm to teenagers."),
  "h1a1a": an(["care for the vulnerable", "safety"], "Rules count only if they're checked and enforced.",
   [{"t": "The gaps the regulator found remain after its review", "hit": "h1a1a1"},
    {"t": "Australia's findings reflect companion apps elsewhere"}],
   [{"t": "None of four companion apps Australia checked had robust age verification"},
    {"t": "Three of the four didn't point users to crisis help on self-harm"},
    {"t": "A preprint found chatbots took no action after identifying a child"}],
   ch="Independent checks showing companion apps now verify age reliably."),
  "h1a1a1": an(["care for the vulnerable", "accountability"], "Targeted rules, enforced, change what companies do.",
   [{"t": "The review, not other pressures, prompted the changes"},
    {"t": "The new age checks actually keep children out"}],
   [{"t": "Character.AI added age checks for Australian users"},
    {"t": "Chub AI blocked Australian users and left the country"},
    {"t": "Breaching a direction to comply can bring penalties up to A$49.5 million"}],
   ch="Evidence that the new checks fail, or that children move to apps elsewhere."),
 },
 "conscious": {
  "cn0": an(["truth", "care for the vulnerable"], "Weighs misleading people about AI feelings against harming systems that might feel.",
   [{"t": "If an AI had experiences, that would matter morally", "shared": True},
    {"t": "How a system works inside says more than what it says", "shared": True}],
   [{"t": "Scientists have no agreed theory of consciousness", "q": "cnq1"},
    {"t": "A 2023 report by 19 researchers found no current system a strong candidate", "q": "cnq1"},
    {"t": "Rethink Priorities found evidence points against 2024 language models being conscious, not decisively", "q": "cnq1"},
    {"t": "The report saw nothing obvious stopping systems that meet its indicators", "q": "cnq2"}]),
 },
 "dctown": {
  "dc0": an(["livelihood", "the environment"], "Weighs tax revenue and jobs against land, power and water.",
   [{"t": "A town's decision can shape whether a project goes ahead", "shared": True}],
   [{"t": "Change Research polls: local data center support fell from 51% to about 25%", "q": "dcq1"},
    {"t": "Opposition rose from 26% to about 65%, March 2025 to April 2026", "q": "dcq1"},
    {"t": "Data Center Watch counted at least 75 projects blocked or delayed in early 2026", "q": "dcq1"},
    {"t": "Loudoun County says data-center taxes let it cut its property tax rate", "q": "dcq2"}]),
 },
 "disclose": {
  "ds0": an(["truth", "fairness"], "Weighs honesty about AI use against the trust penalty for saying so.",
   [{"t": "People reading the work may want to know AI helped", "hit": "ds2"}],
   [{"t": "In 13 experiments, people who disclosed AI use were trusted less", "q": "dsq1"},
    {"t": "Trust fell further when someone else exposed the AI use", "q": "dsq1"},
    {"t": "74% of surveyed researchers were unclear what they should disclose", "q": "dsq4"}]),
 },
 "ethical": {
  "et0": an(["fairness", "accountability"], "Treats acceptability as conditions a product can meet or fail.",
   [{"t": "Many objections concern how products are built, not AI as such"}],
   [{"t": "Licensing deals with reported prices are with large firms, such as News Corp and Reddit", "q": "etq1"},
    {"t": "Some US states require chatbots to disclose they aren't human", "q": "etq3"},
    {"t": "The EU's AI Act requires some AI-generated content to be labeled", "q": "etq3"}]),
 },
 "kids": {
  "kd0": an(["care for the vulnerable", "livelihood"], "Weighs protecting children against preparing them for work with AI.",
   [{"t": "Early use of AI shapes the skills kids end up with", "shared": True}],
   [{"t": "Pew: 64% of US teens say they use chatbots; 51% of parents think so"},
    {"t": "Teens most often used them to search for information (57%) and schoolwork (54%)"},
    {"t": "12% of teens used chatbots for emotional support or advice"},
    {"t": "Only 18% of parents accepted chatbots for emotional support"}]),
 },
 "mathai": {
  "mr0": an(["truth", "progress"], "Weighs real discovery against claims from the companies being tested.",
   [{"t": "Checkable math is a fair test of AI research ability", "hit": "mr4a"}],
   [{"t": "An OpenAI model disproved Erdős's 1946 unit distance conjecture", "q": "mrq1"},
    {"t": "Some AI 'solutions' turned out to be old results", "q": "mrq2"},
    {"t": "An Anthropic mathematician announced a Lean proof of the Riemann hypothesis on November 20", "q": "mrq4"},
    {"t": "An AI-written paper passed a workshop accepting about 70% of submissions", "q": "mrq8"}]),
 },
 "milcos": {
  "mc0": an(["accountability", "safety"], "Weighs a maker's knowledge of its system against elected control of war.",
   [{"t": "A maker can offer terms, and a buyer can refuse to buy", "shared": True}],
   [{"t": "The Pentagon designated Anthropic a supply-chain risk after it sought two exceptions", "q": "mcq1"},
    {"t": "A California judge held one designation unlawful; the D.C. Circuit upheld another", "q": "mcq1"},
    {"t": "The Pentagon approved models from xAI, Google and six others", "q": "mcq7"}]),
 },
 "open": {
  "op0": an(["safety", "access"], "Weighs misuse that can't be undone against openness and spreading power.",
   [],
   [{"t": "Over 270 companies and groups signed a letter calling open weights essential"},
    {"t": "Anthropic's CEO says released weights of top models can't be withdrawn"},
    {"t": "A Cloud Security Alliance note called it an evidence-poor dispute"}]),
 },
 "psychosis": {
  "ps2a": an(["safety", "accountability"], "Safety fixes should be graded by someone other than the company.",
   [{"t": "A company's own tests can't settle safety without outside checks"}],
   [{"t": "The 27% to 92% figures come from OpenAI's own tests", "q": "psq4"},
    {"t": "A JAMA Psychiatry study found ChatGPT didn't reliably respond safely", "q": "psq4"}],
   ch="Independent tests showing chatbots now respond safely to psychotic messages.",
   p=[{"t": "Agreeable, engaging chatbots will persist while the business reason remains"}]),
  "ps3a1": an(["care for the vulnerable", "autonomy"], "Protect those at risk without restricting everyone.",
   [{"t": "People at risk can be identified well enough to target"},
    {"t": "Rules on self-harm can be extended to delusions"}],
   [{"t": "California's SB 243 requires companion chatbots to have self-harm protocols"},
    {"t": "New York passed a similar law"}],
   ch="Evidence that targeted rules miss most people at risk or don't work."),
 },
 "responsible": {
  "rs0": an(["accountability", "access"], "Weighs holding makers to account against users answering for their tools.",
   [],
   [{"t": "EU liability rules cover AI software placed on the market after December 8, 2026", "q": "rsq1"},
    {"t": "A UK taskforce says common law can handle AI harms", "q": "rsq1"},
    {"t": "China's top court keeps fault-based liability as the default, in guidance", "q": "rsq1"}]),
 },
 "rsi": {
  "ri0": an(["progress", "safety"], "Weighs faster science against systems improving faster than people can check.",
   [{"t": "More AI-written work means faster progress", "hit": "ri2"}],
   [{"t": "Anthropic says AI wrote over 80% of its merged code by May 2026", "q": "riq1"},
    {"t": "OpenAI said in September 2026 it had an 'automated research intern'", "q": "riq4"},
    {"t": "The one outside check of Anthropic was partly redacted", "q": "riq2"},
    {"t": "AI building its successors with little human input hasn't been shown"}]),
 },
 "wall": {
  "wl0": an(["truth", "progress"], "Turns on which wall: capability, reliability, or money and power.",
   [{"t": "Test scores measure the progress that matters", "hit": "wl1a1"}],
   [{"t": "METR: the best models' task length doubles about every 3.6 months", "q": "waq1"},
    {"t": "Stanford's 2026 AI Index says capability is not plateauing", "q": "waq1"},
    {"t": "A review found invalid questions in 2% to 42% of test items", "q": "waq1"},
    {"t": "Agents did worse on judgment-heavy tasks than on ones with clear answers", "q": "waq3"}]),
  "wl1b1a": an(["truth"], "A tested estimate of the recent past still counts.",
   [{"t": "A sound estimate of the past is a sound forecast"},
    {"t": "Anthropic's redacted evidence supports the headline figure"}],
   [{"t": "METR found dropping tests above 85% still gave about 1.9 times (1.4 to 2.3)", "q": "waq2"}],
   ch="New tests with headroom showing no acceleration."),
  "wl2a": an(["truth"], "Confidence about the future needs evidence, not a hopeful track record.",
   [{"t": "Today's boom resembles earlier ones that ended in AI winters"}],
   [{"t": "AI booms in the 1970s and 1980s ended in 'AI winters'", "q": "waq8"}],
   ch="New methods continuing to arrive and lift measured progress for years."),
  "wl3a1": an(["progress"], "AI running whole research loops matters more than coding speed.",
   [{"t": "A lab-chosen test problem reflects real research"},
    {"t": "Gains on a small problem will carry to production-scale models"}],
   [{"t": "In Anthropic's own test, nine agents recovered 97% of a gap; two humans, 23%", "q": "waq4"},
    {"t": "Anthropic says the best method showed no significant gain at production scale", "q": "waq4"}],
   ch="Agent-run research producing gains on production-scale models, checked by outsiders."),
 },
 "wealth": {
  "wr0": an(["fairness", "livelihood"], "Turns on who owns AI's gains, not only how large they are.",
   [{"t": "AI will create large gains to be shared out", "shared": True}],
   [{"t": "Workers' share of US income fell to a record low 52.8% in 2026", "q": "wlq1"},
    {"t": "The labor share has been falling for decades, since before AI", "q": "wlq1"},
    {"t": "Stock ownership was concentrated long before ChatGPT", "q": "wlq2"},
    {"t": "Epoch AI estimates prices for a given AI performance fall about 13 times a year", "q": "wlq6"}]),
 },
}

for deb, moves in A.items():
    P = f"data/threads/{deb}.json"; d = json.load(open(P)); N = {n["id"]: n for n in d["nodes"]}
    qids = {q["id"] for q in d.get("qs", [])}
    changed = False
    for k, x in moves.items():
        for part in ("a", "p", "f"):
            for it in x.get(part, []):
                assert len(it["t"].split()) <= 15, (deb, k, it["t"])
                assert "q" not in it or it["q"] in qids, (deb, k, it)
        if "an" in N[k]:
            assert N[k]["an"] == x, f"{deb}:{k} already has a different anatomy"
            continue
        N[k]["an"] = x; changed = True
    if changed:
        json.dump(d, open(P, "w"), indent=1, ensure_ascii=False); open(P, "a").write("\n")
print("ok")
