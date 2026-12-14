"""Dec 14, 2026: agents agtq13 (did patching AI-found flaws cause the November 2026 outages?) and
smallbiz sbq5 (is business use of AI models concentrated in a few providers?).
agtq13: unknown -> leans no, except possibly the NSA's (Microsoft's final report, the FAA contractor's finding,
Cloud Security Alliance's review). sbq5: unknown -> leans yes (Menlo Ventures survey and Ramp spend data).
Moves aq4a1a1a and sb2 updated to match."""
# Checked directly against the Cloud Security Alliance research note (Nov 18, 2026), PBS (Nov 22, 2026),
# Menlo Ventures' 2026 State of Enterprise AI (Nov 3, 2026) and coverage of the Ramp AI Index (Oct 2026 data).
# Idempotent.
import json, os
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
T = os.path.join(R, "data", "threads")
S = os.path.join(R, "data", "sources.json")
def load(n): return json.load(open(os.path.join(T, n)))
def save(n, d):
    p = os.path.join(T, n); json.dump(d, open(p, "w"), indent=1, ensure_ascii=False); open(p, "a").write("\n")
d = load("agents.json")
for q in d["qs"]:
    if q["id"] == "agtq13":
        q.update({
         "level": "leans",
         "says": "Leans no for most of them; only the NSA's has been officially tied to patching",
         "basis": "Microsoft's final report traced its outage to a latent Windows defect from a change deployed in July, and the FAA's contractor blamed incompatible routers installed to replace old copper lines. The Director of National Intelligence said patching after AI-found flaws in a widely used programming language caused the NSA network outage. A Cloud Security Alliance review found that the claim tying the outages to patches for AI-found flaws rests on anonymous sources, and that several stated causes don't fit it. Investigations at the FAA and NSA were still open as of December 2026.",
         "quality": "company and agency statements plus one independent review; some root causes still open",
         "change": "Final root-cause reports from the FAA and NSA, or evidence tying other outages to such patches.",
         "src": ["warner_outages26", "cyberscoop_outages26", "politifact_outages26", "cio_rubin_outages26", "csa_outages26", "pbs_clayton_outages26"],
         "indep": ["politifact_outages26", "csa_outages26"],
         "checked": "2026-12",
        })
        q["moves"]["aq4a1a1a"] = "fits"
for n in d["nodes"]:
    if n["id"] == "aq4a1a1a":
        n["x"] = n["x"].replace("a network upgrade at Microsoft, a router at the FAA,", "a months-old software defect at Microsoft, new routers at the FAA,")
        n["checked"] = "2026-12"
save("agents.json", d)
d = load("smallbiz.json")
for q in d["qs"]:
    if q["id"] == "sbq5":
        q.update({
         "level": "leans",
         "says": "Leans yes; two providers take most business spending",
         "basis": "Menlo Ventures, an investor in Anthropic, estimates from a survey of about 400 US enterprise AI decision-makers that Anthropic and OpenAI took 86% of enterprise spending on AI model APIs in 2026, up from 67%, with Google at 9%. Ramp's card and bill-pay data from US businesses, a different measure, found 44.8% paying Anthropic and 40.6% paying OpenAI in October 2026, with xAI next at 6.3%. Both lean toward larger or tech-forward US firms, and spending on Google's AI inside its cloud and office products may not count as API spending.",
         "quality": "one investor survey and one company's transaction data, using different measures that agree",
         "change": "Market data from a source with no stake in an AI provider, including small businesses and non-US firms.",
         "src": ["open_wef", "menlo_ent26", "ramp_aiindex_nov26"],
         "indep": ["ramp_aiindex_nov26"],
         "checked": "2026-12",
        })
        q["moves"]["sb2"] = "fits"
for n in d["nodes"]:
    if n["id"] == "sb2":
        n["x"] = n["x"].replace("Three providers handle about 88% of US business use of AI through their APIs.",
                                "Two providers now take most of US businesses' spending on AI models.")
        if "menlo_ent26" not in n.get("src", []): n.setdefault("src", []).append("menlo_ent26")
        n["body"] = [b.replace("and that three providers handle about 88% of US business use of AI through their APIs, the connections",
                                "and that two providers now take most of US businesses' spending on AI through their APIs (86% of enterprise API spending in 2026, by one investor's survey), the connections") for b in n.get("body", [])]
        for f in n.get("an", {}).get("f", []):
            if f.get("t") == "Three providers handle about 88% of US business AI use through APIs":
                f["t"] = "Two providers take most US business spending on AI models"
        n["checked"] = "2026-12"
save("smallbiz.json", d)
s = json.load(open(S))
s.setdefault("csa_outages26", {"title": "Cloud Security Alliance: The November Outage Cluster, Correlated Fragility and Attribution (Nov 2026)", "url": "https://labs.cloudsecurityalliance.org/research/csa-research-note-november-outage-cluster-correlated-fragili"})
s.setdefault("pbs_clayton_outages26", {"title": "PBS News: As AI detects flaws in computer systems, is it causing more tech outages? (Nov 2026)", "url": "https://www.pbs.org/newshour/nation/as-ai-detects-flaws-in-computer-systems-is-it-causing-more-tech-outages-and-disruptions"})
s.setdefault("menlo_ent26", {"title": "Menlo Ventures: 2026, The State of Enterprise AI (Nov 2026)", "url": "https://menlovc.com/perspective/2026-the-state-of-enterprise-ai/"})
s.setdefault("ramp_aiindex_nov26", {"title": "Ramp AI Index, November 2026 (October data)", "url": "https://ramp.com/data/ai-index-nov-2026"})
json.dump(s, open(S, "w"), indent=1, ensure_ascii=False); open(S, "a").write("\n")
