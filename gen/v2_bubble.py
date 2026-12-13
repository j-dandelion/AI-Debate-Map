# Approach v2: verdicts, anatomies and a flag for bubble. Figures from the existing reviewed bodies.
import json
P = "data/threads/bubble.json"; d = json.load(open(P)); N = {n["id"]: n for n in d["nodes"]}
Q = lambda **k: k
d["qs"] = [
 Q(id="bbq1", kind="facts", q="Is AI spending running far ahead of AI revenue?", level="leans", says="Leans yes",
   basis="One estimate says AI would need about $1.4 trillion a year in customer revenue to justify the build-out, against capital spending in the hundreds of billions a year. MIT researchers found 95% of company AI pilots had no measurable effect on profits.",
   quality="estimates and one report on pilots; revenue figures mostly from the companies",
   change="AI revenue reaching a level that covers the build-out.",
   src=["bubble_aimojo", "mit95", "bubble_tnw"], indep=["mit95", "bubble_aimojo"],
   moves={"bb1": "fits", "bb1a": "partly", "bb2": "partly"}, checked="2026-12"),
 Q(id="bbq2", kind="facts", q="Can the biggest spenders pay for AI from their own profits?", level="leans", says="Leans yes, though borrowing is rising",
   basis="The biggest spenders are among the most profitable firms in history and pay largely from cash flow; Nvidia reported more than $120 billion in net income for fiscal 2026. Bond issuance by the biggest cloud companies still rose from about $20 billion in 2024 to $109 billion in 2025.",
   quality="company results and market reports",
   change="The biggest spenders funding most new capacity with debt.",
   src=["bubble_tnw", "iese_debt"], indep=["bubble_tnw", "iese_debt"],
   moves={"bb1a": "fits", "bb3b": "fits", "bb3b1": "partly"}, checked="2026-12"),
 Q(id="bbq3", kind="prediction", q="Will the AI build-out overshoot demand, as railways and fiber did?", level="unknown", says="Unknown",
   basis="Railways and fiber-optic networks were real technologies whose booms built far more than demand could pay for at first. Whether AI's payoff arrives fast enough to justify what is being built is still open.",
   change="Data-center use and AI revenue keeping pace with capacity, or capacity sitting idle.",
   src=["ise_dark", "fiber_after", "bubble_aimojo"], moves={"bb1a1": "fits", "bb3a": "partly", "bb1": "partly"}, checked="2026-12"),
 Q(id="bbq4", kind="prediction", q="Would AI demand fall fast if a few big labs stumbled?", level="unknown", says="Unknown",
   basis="A small number of AI labs account for much of the demand, often paid for with money from the suppliers they buy from. No source on the map measures how much of today's demand depends on such deals.",
   change="Data on how much chip and cloud demand comes from supplier-funded labs.",
   src=["bubble_circ"], moves={"bb2a": "fits", "bb2": "partly"}, checked="2026-12"),
 Q(id="bbq5", kind="facts", q="Do older AI chips keep earning for years?", level="leans", says="Leans yes, for now",
   basis="On Silicon Data's index, H100 rental prices from smaller cloud providers rose from $2.00 an hour in December 2025 to $2.88 in October 2026, and A100 rental prices rose about 20% in 2026. Nvidia says six-year-old A100s still run at full use. This is during a boom, not a bust.",
   quality="one rental index and Nvidia's own claim, in a period of high demand",
   change="Rental prices for older chips collapsing.",
   src=["fwm_h100_26", "aim_a100_26", "a100_util", "gpu_depr"], indep=["fwm_h100_26"],
   moves={"bb3a1a": "fits", "bb3a1": "partly"}, checked="2026-12"),
 Q(id="bbq6", kind="facts", q="Is borrowing for AI infrastructure growing fast?", level="leans", says="Leans yes",
   basis="Bond issuance by the biggest cloud companies jumped from about $20 billion in 2024 to $109 billion in 2025, and more is going through off-balance-sheet deals with private credit funds, which the Bank for International Settlements has called 'shadow borrowing'. The big spenders mostly carry A to AA credit ratings.",
   quality="market data and a central-bank review",
   change="AI borrowing leveling off.",
   src=["iese_debt", "bis_debt"], indep=["iese_debt", "bis_debt"], moves={"bb3b1": "fits", "bb3b": "partly", "bb3b1a": "partly"}, checked="2026-12"),
 Q(id="bbq7", kind="prediction", q="Would an AI bust spread through lenders, as 2008 did?", level="unknown", says="Unknown",
   basis="Most bonds are investment-grade, but off-balance-sheet private-credit deals aren't covered by those ratings, and how much risk sits there isn't measured on the map.",
   change="Data on private-credit exposure to AI projects.",
   src=["iese_debt", "bis_debt"], moves={"bb3b1a": "fits", "bb3b": "partly"}, checked="2026-12"),
 Q(id="bbq8", kind="facts", q="Do large-load power tariffs weed out speculative data-center demand?", level="leans", says="Leans yes, in one state",
   basis="After Ohio approved a tariff making data centers pay for a minimum share of reserved power, its biggest utility's projected data-center demand fell from about 30 gigawatts to 13.",
   quality="one state's experience",
   change="Other states' tariffs failing to change projected demand.",
   src=["salata_aep", "luc_puco"], indep=["salata_aep"], moves={"bb3c": "fits"}, checked="2026-12"),
 Q(id="bbq9", kind="prediction", q="Will ratepayer protections become binding across states?", level="unknown", says="Unknown",
   basis="Many safeguards are pledges or state-by-state rules, and a 2026 Brookings analysis said the industry's pledge still needs enforcement through utility commissions and legislatures.",
   change="Most states adopting enforceable large-load rules.",
   src=["brookings_pledge"], moves={"bb3c1": "fits", "bb3c": "partly"}, checked="2026-12"),
 Q(id="bbq10", kind="facts", q="Is AI investment a large share of US economic growth?", level="leans", says="Leans yes, by one estimate",
   basis="One estimate, from ING, puts tech investment at around a third of US economic growth in 2026, with the biggest cloud companies set to spend about $800 billion.",
   quality="one bank's estimate",
   change="Other estimates putting AI investment's share of growth far lower.",
   src=["ing_ai_gdp", "cbs_dc"], indep=["ing_ai_gdp"], moves={"bb3": "fits"}, checked="2026-12"),
]
for k, q in {"bb1a1": "bbq3", "bb2a": "bbq4", "bb3a1a": "bbq5", "bb3b1a": "bbq7", "bb3c1": "bbq9"}.items(): N[k]["q"] = q
N["bb3a1a"]["flags"] = [{"f": "self-graded", "why": "That six-year-old A100s run at full use is Nvidia's own claim about its chips."}]
def an(k, v, vx, a, f, ch, p=None):
    N[k]["an"] = {"v": v, "vx": vx, "a": a, "f": f, "ch": ch}
    if p: N[k]["an"]["p"] = p
an("bb1", ["truth", "accountability"], "Investment should be justified by real returns.",
   [{"t": "Revenue gaps lead to a bust, not just slower profits", "hit": "bb1a"}],
   [{"t": "One estimate: about $1.4 trillion a year in revenue needed", "q": "bbq1"},
    {"t": "95% of company AI pilots showed no measurable profit effect", "q": "bbq1"}],
   "AI revenue rising to cover the build-out.")
an("bb1a", ["progress"], "Deep-pocketed firms can afford long bets.",
   [{"t": "Profitable spenders won't overbuild", "hit": "bb1a1"}],
   [{"t": "Nvidia reported over $120 billion in fiscal 2026 net income", "q": "bbq2"}],
   "The biggest spenders turning to heavy borrowing or cutting back.")
an("bb1a1", ["truth"], "Real technologies can still bring financial busts.",
   [{"t": "AI follows the railway and fiber pattern"}],
   [],
   "AI capacity filling with paying demand as it is built.",
   p=[{"t": "Far more may be built than demand can pay for soon"}])
an("bb2", ["progress"], "Follow the demand signals.",
   [{"t": "Customer demand is broad and independent", "hit": "bb2a"}],
   [{"t": "Cloud providers say power and chips, not customers, limit them"}],
   "Cloud providers reporting idle capacity.")
an("bb2a", ["truth", "accountability"], "Check where demand's money comes from.",
   [{"t": "Supplier-funded demand is fragile"}],
   [],
   "Evidence that most demand comes from customers paying their own way.",
   p=[{"t": "Demand could fall quickly if a few labs stumble"}])
an("bb3", ["care for the vulnerable", "fairness"], "People who didn't bet shouldn't pay for others' bets.",
   [{"t": "A bust would leave little of lasting use", "hit": "bb3a"},
    {"t": "A bust would spread through finance", "hit": "bb3b"},
    {"t": "Ratepayers bear the cost of unused power", "hit": "bb3c"}],
   [{"t": "One estimate: tech investment about a third of 2026 US growth", "q": "bbq10"}],
   "Evidence that a correction would stay contained to investors.")
an("bb3a", ["progress"], "Overbuilt infrastructure still serves people later.",
   [{"t": "AI hardware lasts like fiber does", "hit": "bb3a1"}],
   [{"t": "Dot-com fiber later carried the streaming and cloud era", "q": "bbq3"}],
   "Overbuilt AI hardware going to waste after a bust.")
an("bb3a1", ["truth", "accountability"], "Accounting should match how fast assets wear out.",
   [{"t": "Chips lose their value within a few years", "hit": "bb3a1a"}],
   [{"t": "Hyperscalers spread chip costs over about six years"}],
   "Older chips keeping strong rental prices through a downturn.")
an("bb3a1a", ["truth"], "Measure an asset's life by what it still earns.",
   [{"t": "Today's demand for old chips would last into a bust"}],
   [{"t": "H100 rent rose from $2.00 to $2.88 an hour", "q": "bbq5"},
    {"t": "A100 rental prices up about 20% in 2026", "q": "bbq5"}],
   "Older chips' rents falling sharply.")
an("bb3b", ["progress"], "Self-funded investment limits wider damage.",
   [{"t": "The spending is mostly paid from profits", "hit": "bb3b1"}],
   [{"t": "The biggest spenders pay mostly from cash flow", "q": "bbq2"}],
   "Debt becoming the main way AI capacity is funded.")
an("bb3b1", ["accountability", "care for the vulnerable"], "Watch hidden debt before it spreads.",
   [{"t": "Rising AI debt carries real risk to lenders", "hit": "bb3b1a"}],
   [{"t": "Hyperscaler bonds rose from about $20 billion to $109 billion", "q": "bbq6"}],
   "Borrowing leveling off or staying on strong balance sheets.")
an("bb3b1a", ["truth"], "Judge debt risk by the borrower's strength.",
   [{"t": "Investment-grade ratings capture most of the risk"}],
   [{"t": "The big spenders mostly carry A to AA ratings", "q": "bbq6"}],
   "Losses spreading through private-credit funds.",
   p=[{"t": "A bust wouldn't cascade through banks as in 2008"}])
an("bb3c", ["fairness", "care for the vulnerable"], "Those who reserve power should pay for it.",
   [{"t": "Tariffs like Ohio's will spread and hold", "hit": "bb3c1"}],
   [{"t": "Ohio's projected data-center demand fell from about 30 to 13 gigawatts", "q": "bbq8"}],
   "Tariffs failing to shift costs to data centers.")
an("bb3c1", ["fairness", "accountability"], "Protections should bind, not rely on pledges.",
   [{"t": "Pledges without enforcement won't protect customers"}],
   [],
   "Most states adopting enforceable rules.",
   p=[{"t": "Protection will depend on where people live"}])
for k in N:
    for part in ("a", "p", "f"):
        for x in N[k].get("an", {}).get(part, []): assert len(x["t"].split()) <= 15, (k, x["t"])
json.dump(d, open(P, "w"), indent=1, ensure_ascii=False); open(P, "a").write("\n"); print("ok")
