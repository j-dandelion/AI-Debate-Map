# Approach v2: verdicts, anatomies and flags for water. Figures from the existing reviewed bodies (no new sources).
import json
P = "data/threads/water.json"; d = json.load(open(P)); N = {n["id"]: n for n in d["nodes"]}
d["qs"] = [
 {"id": "wq1", "kind": "facts", "q": "Is US data-center water use small next to other national uses?",
  "level": "leans", "says": "Leans yes nationally, not always locally",
  "basis": "Lawrence Berkeley National Laboratory estimated US data centers directly consumed about 17 billion gallons in 2023, plus about 211 billion at power plants. EPA puts residential outdoor use at 8 to 9 billion gallons a day, and the golf industry puts course irrigation at about 531 billion a year. A single site can still strain one town's supply.",
  "quality": "national estimates from a federal lab and EPA, with an industry figure for golf; local strain isn't captured",
  "change": "National estimates putting data centers' total water use near the largest uses.",
  "src": ["lbnl_dc", "epa_outdoor", "gcsaa_2024"], "indep": ["lbnl_dc", "epa_outdoor"],
  "moves": {"w1": "partly", "w1a1": "fits", "w3": "fits", "w3a": "partly"}, "checked": "2026-12"},
 {"id": "wq2", "kind": "facts", "q": "Are many data centers being built in dry or water-stressed areas?",
  "level": "leans", "says": "Leans yes",
  "basis": "A June 2026 Guardian analysis found 517 of 809 planned US data centers in places that had drought in the past year, with a similar share of existing ones. WEF reports about a quarter of data centers sit in water-stressed areas. Planned projects aren't all built.",
  "quality": "one press analysis of planned projects and a global estimate",
  "change": "Data showing new sites mostly avoid stressed basins or use little water there.",
  "src": ["toms_hw_drought", "wef"], "indep": ["toms_hw_drought", "wef"],
  "moves": {"w0": "fits", "w1a1": "partly", "w1a1a": "fits"}, "checked": "2026-12"},
 {"id": "wq3", "kind": "facts", "q": "Does the water used to make data centers' power exceed what they use on site?",
  "level": "leans", "says": "Leans yes, depending on the grid",
  "basis": "Lawrence Berkeley National Laboratory put US data centers' power-plant water at about 211 billion gallons in 2023 against about 17 billion on site. Meta's own 2024 figures put water tied to its electricity at about 24 times its direct use, counted differently. Dry-cooled gas plants use little water.",
  "quality": "one federal-lab estimate plus a company's figures; depends heavily on plant type",
  "change": "Grid-level estimates showing power-plant water small next to on-site use.",
  "src": ["lbnl_dc", "techtarget_shadow_water26"], "indep": ["lbnl_dc"],
  "moves": {"w1": "against", "w1a": "fits", "w3a": "fits", "w3a1a": "fits"}, "checked": "2026-12"},
 {"id": "wq4", "kind": "prediction", "q": "Will the industry's water use follow its best new designs?",
  "level": "unknown", "says": "Unknown",
  "basis": "Some newer sites use closed-loop cooling or recycled water, by company accounts, but most existing data centers use evaporative cooling and rarely reuse water, and sealed systems often use more electricity.",
  "change": "Industry-wide data showing water use per unit of computing falling fast.",
  "src": ["dck_reuse", "ms_water"], "moves": {"w3a1": "partly", "w3a1a": "fits"}, "checked": "2026-12"},
 {"id": "wq5", "kind": "facts", "q": "Are states adding water checks before data centers are approved?",
  "level": "settled", "says": "Yes, in some states",
  "basis": "California's September 2026 package bars local approval of certain data-center builds until a water supply assessment is filed and requires water-use reporting. Texas paused permits for a water review, and New York ordered an environmental review covering water.",
  "quality": "a law firm's summary of enacted laws and orders",
  "change": "Repeal or courts blocking these rules.",
  "src": ["cov_ca_dc26"], "indep": ["cov_ca_dc26"], "moves": {"w2a1": "fits", "w2a": "partly"}, "checked": "2026-12"},
 {"id": "wq6", "kind": "values", "q": "Is bad siting a reason to oppose AI, or to regulate data centers?",
  "level": "values", "says": "Values question", "moves": {"w1a1": "fits", "w1a1a": "fits"}},
 {"id": "wq7", "kind": "values", "q": "Is local pushback enough protection, or should rules come first?",
  "level": "values", "says": "Values question", "moves": {"w2": "fits", "w2a": "fits", "w2a1": "fits"}},
]
N["w3a1a"]["q"] = "wq4"; N["w2a1"]["q"] = "wq5"
def an(k, v, vx, a, f, ch, p=None):
    N[k]["an"] = {"v": v, "vx": vx, "a": a, "f": f, "ch": ch}
    if p: N[k]["an"]["p"] = p
an("w0", ["the environment", "care for the vulnerable"], "Communities' water shouldn't be spent without their say.",
   [{"t": "Data-center water use strains local supplies", "hit": "w3"}, {"t": "Local checks won't stop harmful projects", "hit": "w2"}],
   [{"t": "About a quarter of data centers sit in water-stressed areas", "q": "wq2"}],
   "Evidence that new sites avoid stressed areas or use little water.")
an("w1", ["progress"], "Judge water use by its real size.",
   [{"t": "On-site cooling is the whole footprint", "hit": "w1a"}],
   [{"t": "Google measured 0.26 mL per typical prompt"}],
   "Independent figures showing per-prompt water far higher.")
N["w1"]["flags"] = [{"f": "self-graded", "why": "The 0.26 mL figure is Google's own measurement of its own product, counting on-site water only."}]
an("w1a", ["the environment", "truth"], "Count all the water, not the friendliest share.",
   [{"t": "National totals hide local strain", "hit": "w1a1"}],
   [{"t": "Power-plant water was about 211 billion gallons in 2023, per Berkeley Lab", "q": "wq3"}],
   "Grid data showing power-plant water is small.")
an("w1a1", ["progress", "accountability"], "Fix siting rather than oppose the technology.",
   [{"t": "Siting can be steered away from dry places", "hit": "w1a1a"}],
   [{"t": "US data centers used about 17 billion gallons on site in 2023", "q": "wq1"}],
   "Evidence that new sites keep going where water is scarce.")
an("w1a1a", ["the environment", "fairness"], "Towns deserve facts before projects are approved.",
   [{"t": "Planned projects will mostly be built as planned"}],
   [{"t": "517 of 809 planned US data centers sit in recent drought areas", "q": "wq2"}],
   "Evidence that rules are steering projects away from dry places.")
an("w2", ["autonomy", "progress"], "Local democracy can stop harmful projects.",
   [{"t": "Communities can block projects that would harm them", "hit": "w2a"}],
   [{"t": "Local opposition blocked or delayed 75 projects in early 2026"}],
   "Harmful projects going ahead despite local opposition.")
an("w2a", ["fairness", "care for the vulnerable"], "Protection shouldn't depend on who can organize.",
   [{"t": "Places with less capacity to organize lose out", "hit": "w2a1"}],
   [{"t": "833 local groups opposed data centers by March 2026"}],
   "Evidence that all communities get advance water checks.")
an("w2a1", ["accountability", "progress"], "Build the check into approval.",
   [{"t": "New state checks will be strong enough"}],
   [{"t": "California bars some approvals until a water assessment is filed", "q": "wq5"}],
   "Projects approved under the new rules still straining water supply.")
an("w3", ["progress", "truth"], "Keep data-center water in proportion.",
   [{"t": "On-site use is the fair comparison", "hit": "w3a"}],
   [{"t": "Golf course irrigation is about 531 billion gallons a year", "q": "wq1"}],
   "Totals that include power-plant water rivaling the largest uses.")
an("w3a", ["the environment", "fairness"], "Count where water comes from and how fast use grows.",
   [{"t": "Newer designs won't cut use much", "hit": "w3a1"}],
   [{"t": "Golf got only 7 to 9% of its water from municipal supplies"}],
   "Evidence that data-center water growth stays slow.")
an("w3a1", ["progress", "the environment"], "High water use is a design choice that can change.",
   [{"t": "The industry will adopt water-saving designs", "hit": "w3a1a"}],
   [{"t": "Most existing data centers use evaporative cooling and rarely reuse water", "q": "wq4"}],
   "Industry data showing little uptake of water-saving designs.")
N["w3a1"]["flags"] = [{"f": "self-graded", "why": "Its design claims are Microsoft's own statements about its own sites, which the move says."}]
an("w3a1a", ["the environment", "truth"], "Count the whole footprint, including the power plant.",
   [{"t": "Saved water on site is offset by power-plant water"}],
   [{"t": "Meta's electricity water was about 24 times its direct use", "q": "wq3"}],
   "Evidence that water-saving sites draw power from low-water plants.",
   p=[{"t": "Average facilities, not best designs, will set water use"}])
for k in N:
    for part in ("a", "p", "f"):
        for x in N[k].get("an", {}).get(part, []): assert len(x["t"].split()) <= 15, (k, x["t"])
json.dump(d, open(P, "w"), indent=1, ensure_ascii=False); open(P, "a").write("\n"); print("ok")
