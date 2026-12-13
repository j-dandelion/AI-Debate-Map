# Approach v2: verdicts, anatomies and a flag for agi. Figures from the existing reviewed bodies.
import json
P = "data/threads/agi.json"; d = json.load(open(P)); N = {n["id"]: n for n in d["nodes"]}
d["qs"] = [
 {"id": "agq1", "kind": "facts", "q": "Are measured AI capabilities still improving fast?",
  "level": "leans", "says": "Leans yes, unevenly",
  "basis": "METR finds the length of software tasks AI agents can complete about half the time doubled roughly every seven months from 2019 to 2025, and about every four months since 2023. The International AI Safety Report 2026, by more than 100 experts, found capabilities kept improving in math, coding and science, but progress is uneven and agents remain unreliable on long, multi-step work. METR's tasks are mostly software work.",
  "quality": "outside evaluators, not fully independent of the labs; mostly software tasks",
  "change": "Measured capability gains stalling across evaluations.",
  "src": ["metr_th", "iasr_ip"], "indep": ["iasr_ip", "metr_th"], "moves": {"ag2a": "fits", "ag0": "partly"}, "checked": "2026-12"},
 {"id": "agq2", "kind": "facts", "q": "Have forecasters moved their AGI dates earlier?",
  "level": "leans", "says": "Leans yes",
  "basis": "A review by 80,000 Hours found the forecasting groups it tracked had shortened their estimates. On Metaculus, the median fell from about 50 years away in 2020 to a 50% chance by 2033 as of February 2026, though it rose about two years in the latest year. A 2023 survey of AI researchers put 50% on high-level machine intelligence by 2047, 13 years earlier than in 2022.",
  "quality": "forecasts, which the same review doesn't rate as especially dependable",
  "change": "Forecasting groups pushing dates later.",
  "src": ["agi_80k"], "indep": ["agi_80k"], "moves": {"ag0": "fits", "ag1a": "fits"}, "checked": "2026-12"},
 {"id": "agq3", "kind": "facts", "q": "Do AGI forecasts have a track record to judge them by?",
  "level": "leans", "says": "Leans no",
  "basis": "There's no agreed definition of AGI and no history of settled AGI forecasts. RAND notes the field lacks basic tools to calibrate these predictions, and 80,000 Hours rates none of the forecasts it reviewed as especially dependable.",
  "quality": "expert reviews of forecasting methods",
  "change": "A body of resolved AGI-related forecasts with measured accuracy.",
  "src": ["agi_rand", "agi_80k"], "indep": ["agi_rand", "agi_80k"], "moves": {"ag1": "fits", "ag1a": "partly"}, "checked": "2026-12"},
 {"id": "agq4", "kind": "prediction", "q": "Will human-level AI arrive within a few years?",
  "level": "unknown", "says": "Unknown",
  "basis": "Lab leaders give timelines from one to three years to within the decade, with different definitions. Metaculus puts 25% by 2029 and 50% by 2033. These forecasts have no track record, and capability trends are mostly measured on software tasks.",
  "change": "Systems matching people across most work, or a long stall in capability gains.",
  "src": ["agi_davos", "agi_80k", "agi_rand"], "moves": {"ag0": "fits", "ag1a": "fits", "ag2a": "partly", "ag1": "partly"}, "checked": "2026-12"},
 {"id": "agq5", "kind": "values", "q": "How should people prepare for a possibility whose timing can't be pinned down?",
  "level": "values", "says": "Values question", "moves": {"ag1a": "fits", "ag2": "partly"}},
]
N["ag1a"]["q"] = "agq4"; N["ag2a"]["q"] = "agq1"
N["ag0"]["flags"] = [{"f": "self-graded", "why": "The shortest timelines come from lab leaders speaking about their own companies' work."}]
def an(k, v, vx, a, f, ch, p=None):
    N[k]["an"] = {"v": v, "vx": vx, "a": a, "f": f, "ch": ch}
    if p: N[k]["an"]["p"] = p
an("ag0", ["progress", "safety"], "Take a fast-moving technology seriously before it arrives.",
   [{"t": "Forecasts of AGI timing carry real information", "hit": "ag1"},
    {"t": "Lab leaders' timelines aren't mainly shaped by their interests", "hit": "ag2"}],
   [{"t": "Metaculus median fell from about 50 years away to 2033", "q": "agq2"},
    {"t": "Agents' task length doubled about every seven months, 2019 to 2025", "q": "agq1"}],
   "Capability gains stalling, or forecasters pushing dates out.",
   p=[{"t": "Human-level AI within a few years is a serious possibility"}])
an("ag1", ["truth"], "Claims about the future should be checkable.",
   [{"t": "Without a track record, forecasts deserve little weight", "hit": "ag1a"}],
   [{"t": "No agreed AGI definition or settled AGI forecasts exist", "q": "agq3"}],
   "Resolved forecasts showing good accuracy.")
an("ag1a", ["safety", "progress"], "Prepare for a possibility even without a date.",
   [{"t": "Preparing now costs less than being caught out"}],
   [{"t": "Metaculus: 25% chance by 2029, 50% by 2033", "q": "agq4"},
    {"t": "Researchers' 2023 median was 2047, 13 years earlier than 2022", "q": "agq2"}],
   "Evidence that early preparation wastes effort or misfires.",
   p=[{"t": "General AI may come within about a decade"}])
an("ag2", ["truth", "accountability"], "Weigh claims by the incentives of those making them.",
   [{"t": "Timelines mainly reflect labs' fundraising interests", "hit": "ag2a"}],
   [{"t": "OpenAI says its own measurements show it met its 2026 research goal"}],
   "Outside measurements confirming the labs' claims.")
an("ag2a", ["truth", "progress"], "Trust outside measurement over company claims.",
   [{"t": "METR and the safety report are independent enough to trust"}],
   [{"t": "Task length doubled about every four months since 2023", "q": "agq1"},
    {"t": "OpenAI had to approve METR's post on its model", "q": "agq1"}],
   "Fully independent evaluations finding slower progress.")
for k in N:
    for part in ("a", "p", "f"):
        for x in N[k].get("an", {}).get(part, []): assert len(x["t"].split()) <= 15, (k, x["t"])
json.dump(d, open(P, "w"), indent=1, ensure_ascii=False); open(P, "a").write("\n"); print("ok")
