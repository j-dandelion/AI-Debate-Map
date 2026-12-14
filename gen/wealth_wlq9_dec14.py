"""Dec 14, 2026: wealth wlq9 (is the AI usage gap between richer and poorer countries widening?)
Moves from unknown to contested: in percentage points the gap is widening; in growth rates poorer countries are faster."""
# Checked directly against the World Bank's World Development Report 2026 and its background paper table
# summarising Microsoft, Anthropic and OpenAI usage data.
# Review (Dec 14, 2026, Opus reviewer; Haiku not offered): 2 fixes adopted (Anthropic date, ChatGPT-specific growth claim);
# "leans yes" suggested but not adopted, since the WDR sentence it rests on was not checked directly.
# Idempotent.
import json, os
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = os.path.join(R, "data", "threads", "wealth.json")
S = os.path.join(R, "data", "sources.json")
d = json.load(open(P))
for q in d["qs"]:
    if q["id"] == "wlq9":
        q.update({
         "level": "contested",
         "says": "Contested; most measures show it widening, but ChatGPT use is growing faster in poorer countries",
         "basis": "Microsoft measured AI use at 22.9% of working-age people in the Global North and 13.1% in the Global South in the first half of 2025, and 28.8% against 16.2% by mid-2026, so the gap grew from about 10 to about 13 points. Anthropic reported in 2026 that the top 20 countries' share of per-person Claude use rose from 45% to 48%. OpenAI reported that by May 2025 ChatGPT adoption was growing more than four times as fast in the lowest-income countries as in the highest. The World Bank's 2026 World Development Report says AI is reaching poorer countries faster than past technologies did, but the gap in how much it is used remains large: nearly 25% of internet users in high-income countries used ChatGPT by April 2025, against 0.7% in low-income countries. Microsoft's and Anthropic's figures show the gap widening; OpenAI's growth rates point the other way. All of these figures come from company data or web traffic.",
         "quality": "company usage data and web traffic, summarised by the World Bank; no independent survey",
         "change": "Independent surveys of AI use by country, repeated over time.",
         "src": ["ms_q2_2026", "wb_wdr26", "wb_frontier_bg26"],
        })
json.dump(d, open(P, "w"), indent=1, ensure_ascii=False); open(P, "a").write("\n")
s = json.load(open(S))
s.setdefault("wb_wdr26", {"title": "World Bank: World Development Report 2026, The Promise of Artificial Intelligence", "url": "https://documents1.worldbank.org/curated/en/099090426145520570/pdf/P512385-e172c7e3-217d-489e-a2c0-d8d0b2eedcfa.pdf"})
s.setdefault("wb_frontier_bg26", {"title": "World Bank WDR 2026 background paper: AI Adoption Among Frontier Firms in Emerging Markets (Jul 2026)", "url": "https://thedocs.worldbank.org/en/doc/eb0c4ff411fe0b8cca09c4587ba27eb7-0050062026/original/AI-Adoption-Among-Frontier-Firms.pdf"})
json.dump(s, open(S, "w"), indent=1, ensure_ascii=False); open(S, "a").write("\n")
