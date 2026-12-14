# Dec 14, 2026: rcq7 ("Is China ahead of the US in everyday AI use?") refreshed with 2026 figures; stays unknown.
# Checked directly: Microsoft AI Diffusion Report Q2 2026 (PDF table: United States 33.0%, China 17.5% of
# people aged 15 to 64); CNNIC Generative AI Application Development Report 2026 (users over 700 million,
# penetration over 50% by the first half of 2026, estimated by CNNIC from network data). Different measures,
# so the verdict stays unknown. Review (Dec 14, Opus reviewer): Microsoft figures confirmed in the PDF; added its
# note on missing Chinese tools; CNNIC wording now names its network-data method (checked from the PDF text).
import json
s = json.load(open("data/sources.json"))
s.setdefault("ms_diffusion_q2_26", {"title": "Microsoft AI Economy Institute: Global AI Diffusion, Q2 2026 (Sep 2026)",
  "url": "https://www.microsoft.com/en-us/research/wp-content/uploads/2026/09/Microsoft-AI-Diffusion-Report-2026-Q2.pdf"})
s.setdefault("cnnic_genai26", {"title": "CNNIC: Generative AI Application Development Report 2026 (Oct 2026, in Chinese)",
  "url": "https://www.cnnic.net.cn/NMediaFile/2026/1008/MAIN1791445205224NIO3ZYE5MH.pdf"})
open("data/sources.json", "w").write(json.dumps(s, indent=1, ensure_ascii=False) + "\n")
p = "data/threads/race.json"
t = json.load(open(p))
add = (" Newer figures still split by method: Microsoft's estimate for April to June 2026 has 17.5% of working-age"
       " people in China using generative AI against 33.0% in the US, though Microsoft says it leaves out several widely"
       " used Chinese tools; China's internet authority, CNNIC, puts China's generative AI users at over 700 million,"
       " more than half the population, by mid-2026, estimated from its own network data.")
for q in t["qs"]:
    if q["id"] == "rcq7":
        if add.strip() not in q["basis"]:
            q["basis"] = q["basis"] + add
        for k in ("ms_diffusion_q2_26", "cnnic_genai26"):
            if k not in q["src"]:
                q["src"].append(k)
open(p, "w").write(json.dumps(t, indent=1, ensure_ascii=False) + "\n")
# Idempotent.
