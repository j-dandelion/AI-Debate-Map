# Approach v2: verdicts and anatomies for wealth. Figures from the existing reviewed bodies.
import json
P = "data/threads/wealth.json"; d = json.load(open(P)); N = {n["id"]: n for n in d["nodes"]}
Q = lambda **k: dict(checked="2026-12", **k)
d["qs"] = [
 Q(id="wlq1", kind="facts", q="Is workers' share of US income at a record low?", level="leans", says="Leans yes",
   basis="Workers' pay and benefits fell to 52.8% of US income in the second quarter of 2026, the lowest since records began in 1947, while corporate profits' share rose from about 7% in 1980 to nearly 12%. The fall started decades before AI, so the figure doesn't show AI caused it.",
   quality="official income data, reported by Fortune", change="Revised data putting the share above earlier lows.",
   src=["labor_share", "axios_capital"], indep=["labor_share"], moves={"wr1": "fits", "wr1b": "partly"}),
 Q(id="wlq2", kind="facts", q="Is stock ownership concentrated among the richest households?", level="settled", says="Settled yes",
   basis="Federal Reserve data show the top 10% of households hold about 87% of stocks and mutual funds outside workplace retirement plans, and the bottom half 0.6%; in plans like 401(k)s, the bottom half hold about 5%. Gallup finds 62% of adults own some stock, but only 28% in households earning under $50,000.",
   quality="Federal Reserve wealth data and a long-running Gallup survey agree", change="Fed data showing ownership spreading sharply.",
   src=["fed_top10", "fred_b50_eq", "fred_b50_dc", "gallup_stock"], indep=["fred_b50_eq", "gallup_stock"],
   moves={"wr1": "fits", "wr1a": "partly", "wr1a1": "fits"}),
 Q(id="wlq3", kind="facts", q="Has automation widened US wage gaps since 1980?", level="leans", says="Leans yes",
   basis="Acemoglu and Restrepo link 50% to 70% of changes in the US wage structure since 1980 to relative wage declines of groups whose tasks were automated. Autor and coauthors find that since 1980 technology has replaced more US jobs than it created and widened the wage gap, though about 60% of today's jobs didn't exist in 1940.",
   quality="peer-reviewed economics; estimates depend on models", change="Studies attributing most of the change to other causes.",
   src=["acem_restrepo", "autor_net", "autor_new"], indep=["acem_restrepo", "autor_net"],
   moves={"wr1": "fits", "wr1b": "against", "wr1b1": "fits"}),
 Q(id="wlq4", kind="facts", q="Does AI narrow the gap between less and more skilled workers?", level="contested", says="Contested; depends on the task",
   basis="With 5,179 customer-support agents, AI raised issues resolved per hour 14% on average and 34% for novices. In a trial with 758 consultants, the bottom half improved more. In a five-month trial of 640 Kenyan entrepreneurs, an AI mentor helped strong performers by about 15% while weaker ones did about 8% worse.",
   quality="randomized and field studies in different settings", change="Studies showing which tasks level and which widen gaps.",
   src=["genai_work", "bcg_jagged", "otis_kenya"], indep=["genai_work", "bcg_jagged", "otis_kenya"],
   moves={"wr2": "partly", "wr2a": "partly"}),
 Q(id="wlq5", kind="prediction", q="Will narrower skill gaps raise pay for less skilled workers?", level="unknown", says="Unknown",
   basis="If novices can do a veteran's work, employers may pay less for skill rather than more to novices. None of the cited studies measured pay.",
   change="Studies of wages in jobs where AI leveled output.", src=["genai_work", "otis_kenya"],
   moves={"wr2": "partly", "wr2a": "fits"}),
 Q(id="wlq6", kind="facts", q="Is AI getting much cheaper for the same performance?", level="leans", says="Leans yes",
   basis="Epoch AI estimates the price of reaching a given level of AI performance has fallen about 13 times a year, and open models trail the best closed ones by about four months.",
   quality="one research group's estimates", change="Prices for a given level of performance leveling off.",
   src=["epoch_price", "epoch_open"], indep=["epoch_price"], moves={"wr3": "fits", "wr3a": "partly"}),
 Q(id="wlq7", kind="facts", q="Has any 2026 AI tax or AI wealth-fund bill become law?", level="settled", says="Settled no, as of late 2026",
   basis="The Congressional Research Service reviewed the 2026 AI tax proposals in November 2026; none had passed. Roll Call reported the Sanders wealth fund bill as unlikely to become law.",
   quality="the CRS review and news reporting", change="Any of the bills passing.",
   src=["crs_aitax", "rollcall_swf"], indep=["crs_aitax", "rollcall_swf"], moves={"wr4": "partly", "wr4a": "fits"}),
 Q(id="wlq8", kind="prediction", q="Will the US adopt a policy that shares AI's gains widely?", level="unknown", says="Unknown",
   basis="Interest crosses party lines: Senator Sanders filed a wealth fund bill and Vice President Vance said the administration likes the idea of Americans owning a stake, though not through cash payments. No bill has passed.",
   change="A bill gaining sponsors from both parties, or passing.", src=["rollcall_swf", "vance_stake", "crs_aitax"],
   moves={"wr4": "partly", "wr4a": "partly", "wr4a1": "fits"}),
 Q(id="wlq9", kind="facts", q="Is the AI usage gap between richer and poorer countries widening?", level="unknown", says="Unknown; one company's data says yes",
   basis="Microsoft measured AI use at 28.8% of working-age people in the Global North and 16.2% in the Global South by mid-2026, and says the gap widened each period. That rests on Microsoft's own telemetry. The IMF's 2024 analysis expects AI to worsen inequality in most scenarios, a forecast rather than a usage measure.",
   change="Independent surveys of AI use by country.", src=["ms_q2_2026", "imf_ai"],
   moves={"wr5": "fits", "wr5a": "partly"}),
 Q(id="wlq10", kind="prediction", q="Will poorer countries catch up on AI use, as with mobile phones?", level="unknown", says="Unknown",
   basis="Mobile phones and mobile money spread across poorer regions faster than landlines or bank branches. Whether AI follows depends on costs, connections and skills no source on the map measures.",
   change="Usage in the Global South growing faster than in the North.", src=["ms_q2_2026", "imf_ai"],
   moves={"wr5a": "fits", "wr5": "partly"}),
 Q(id="wlq11", kind="values", q="Is cheaper AI a fair way to share its gains, or do people need a share of income or ownership?", level="values",
   says="A values question", basis="One side counts lower prices as wealth for everyone who buys. The other says cheap help doesn't pay rent or give anyone a say in how the gains are used.",
   moves={"wr3": "fits", "wr3a": "fits", "wr1a1": "partly"}),
 Q(id="wlq12", kind="values", q="Should governments share AI's gains through taxes, ownership stakes, or not at all?", level="values",
   says="A values question", basis="Proposals range from taxes on AI or capital to public wealth funds and children's investment accounts; free-market critics say AI taxes would slow the gains they're meant to share.",
   moves={"wr4": "fits", "wr4b": "partly", "wr4b1": "fits", "wr6": "fits", "wr6a": "partly"}),
]
for k, q in {"wr1b1": "wlq3", "wr2a": "wlq5", "wr4a1": "wlq8", "wr5a": "wlq10"}.items(): N[k]["q"] = q
N["wr5"]["flags"] = [{"f": "narrow", "why": "The usage figures come from one company's own telemetry."}]
def an(k, v, vx, a, f, ch, p=None):
    N[k]["an"] = {"v": v, "vx": vx, "a": a, "f": f, "ch": ch}
    if p: N[k]["an"]["p"] = p
an("wr1", ["fairness", "livelihood"], "Gains should reach the people who do the work.",
   [{"t": "AI's gains will mostly flow to shareholders", "hit": "wr1a"},
    {"t": "This time won't follow the long-run pattern of rising wages", "hit": "wr1b"}],
   [{"t": "Workers' share of US income: 52.8%, lowest since 1947", "q": "wlq1"},
    {"t": "Top 10% hold about 87% of stocks outside retirement plans", "q": "wlq2"}],
   "Workers' share of income rising as AI spreads.")
an("wr1a", ["access"], "Broad ownership spreads the gains.",
   [{"t": "Owning some stock means sharing in AI's gains", "hit": "wr1a1"}],
   [{"t": "62% of US adults own stock, mostly through funds", "q": "wlq2"}],
   "Evidence that ordinary savers' AI gains are small.")
an("wr1a1", ["fairness"], "How much people own matters, not just whether.",
   [{"t": "Rallies widen the gap even when everyone gains"}],
   [{"t": "Bottom half hold 0.6% of stocks outside retirement plans", "q": "wlq2"},
    {"t": "28% own stock in households under $50,000", "q": "wlq2"}],
   "The bottom half's share of stocks rising substantially.")
an("wr1b", ["progress"], "Trust the long record of technology.",
   [{"t": "AI will follow past waves of automation", "hit": "wr1b1"}],
   [{"t": "About 60% of today's jobs didn't exist in 1940", "q": "wlq3"}],
   "Evidence that AI displaces work faster than past waves.")
an("wr1b1", ["livelihood", "care for the vulnerable"], "People live in the short run.",
   [{"t": "Gains are shared only when workers and voters force it"}],
   [{"t": "Automation linked to 50% to 70% of wage-structure change since 1980", "q": "wlq3"}],
   "Wages rising quickly with AI without policy changes.",
   p=[{"t": "Without pressure, AI's gains could take decades to reach workers"}])
an("wr2", ["access", "fairness"], "Tools that help beginners most are good news.",
   [{"t": "Leveling within jobs narrows pay gaps", "hit": "wr2a"}],
   [{"t": "Novice support agents gained 34%, against 14% on average", "q": "wlq4"},
    {"t": "Bottom-half consultants improved more than the top half", "q": "wlq4"}],
   "Studies showing AI widening skill gaps in most jobs.")
an("wr2a", ["livelihood"], "Output gains don't settle who gets paid.",
   [{"t": "Employers will pay less for skill when novices can match it"}],
   [{"t": "Kenyan trial: strong entrepreneurs gained about 15%, weaker lost about 8%", "q": "wlq4"}],
   "Wages rising for novices in jobs AI levels.",
   p=[{"t": "Leveled jobs may mean fewer, cheaper veterans"}])
an("wr3", ["access", "progress"], "Cheaper help is real wealth.",
   [{"t": "Low prices matter more than who owns the stock", "hit": "wr3a"}],
   [{"t": "Price for a given performance falls about 13 times a year", "q": "wlq6"},
    {"t": "Open models trail the best closed ones by months", "q": "wlq6"}],
   "AI prices rising as a few firms gain pricing power.")
an("wr3a", ["livelihood", "autonomy"], "A share of income and a say matter, not just cheap help.",
   [{"t": "AI may cut wages while it cuts prices"}],
   [],
   "Evidence that AI's price cuts outweigh any wage losses.")
an("wr4", ["fairness", "access"], "Governments can steer who benefits.",
   [{"t": "Proposals will become working policy", "hit": "wr4a"},
    {"t": "AI's gains can be taxed in practice", "hit": "wr4b"}],
   [{"t": "Sanders' bill: half the biggest AI firms' stock into a public fund"},
    {"t": "Alaska has paid oil dividends to residents for decades"}],
   "Sharing schemes failing where they were tried.")
an("wr4a", ["accountability"], "Judge plans by what has passed.",
   [{"t": "Bills that haven't passed won't soon", "hit": "wr4a1"}],
   [{"t": "None of the 2026 AI tax bills has passed", "q": "wlq7"},
    {"t": "OpenAI dropped its cap on investor profits in 2025"}],
   "One of the bills passing.")
an("wr4a1", ["fairness"], "Reforms often start as failed proposals.",
   [{"t": "Cross-party interest can turn into law"}],
   [{"t": "Sanders and Vance both back an AI stake, in different forms", "q": "wlq8"}],
   "Cross-party support fading without a bill moving.",
   p=[{"t": "Some version of sharing AI's gains may pass later"}])
an("wr4b", ["progress", "truth"], "Taxes should be workable and not slow growth.",
   [{"t": "AI can't be defined well enough to tax", "hit": "wr4b1"}],
   [{"t": "Payroll taxes: about $1.8 trillion; corporate: about $381 billion (FY2026)"}],
   "A workable AI tax definition used in practice.")
an("wr4b1", ["fairness"], "Tax gains broadly rather than single out machines.",
   [{"t": "A general capital tax reaches AI's gains"}],
   [],
   "Capital taxes failing to reach AI's gains.")
an("wr5", ["fairness", "care for the vulnerable"], "Poorer countries shouldn't fall further behind.",
   [{"t": "Early usage gaps will last", "hit": "wr5a"}],
   [{"t": "AI use: 28.8% in the North, 16.2% in the South", "q": "wlq9"}],
   "The usage gap narrowing in independent data.")
an("wr5a", ["access", "progress"], "Cheap phones can carry help where it's scarce.",
   [{"t": "AI will spread like mobile phones did"}],
   [],
   "AI use in the South stalling as costs or skills block it.",
   p=[{"t": "Phone-based AI tutors and medical advice reach poor regions"}])
an("wr6", ["autonomy", "access"], "Ownership beats handouts.",
   [{"t": "Small accounts can grow into a real stake", "hit": "wr6a"}],
   [{"t": "US citizens born 2025 to 2028 can get $1,000 deposits"}],
   "Accounts staying too small to matter.")
an("wr6a", ["livelihood"], "A stake should be big enough to live on.",
   [{"t": "Savings can't stand in for wages"}],
   [{"t": "White House estimate: $1,000 grows to $2,577 to $21,229 by 18"}],
   "Plans to grow the accounts far beyond $1,000.")
for k in N:
    for part in ("a", "p", "f"):
        for x in N[k].get("an", {}).get(part, []): assert len(x["t"].split()) <= 15, (k, x["t"])
json.dump(d, open(P, "w"), indent=1, ensure_ascii=False); open(P, "a").write("\n"); print("ok")
