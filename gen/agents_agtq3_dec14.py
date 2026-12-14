"""Dec 14, 2026: agents agtq3 (do many companies run agents without basic controls?)
Stays unknown; adds the first non-vendor sources: an OECD reporting framework and an independent research firm's security survey."""
# Checked directly against the OECD.AI post and ETR's own release (Dec 14, 2026); no separate reviewer pass for this addition.
# Idempotent.
import json, os
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SP = os.path.join(R, "data", "sources.json")
s = json.load(open(SP))
NEW = {
 "oecd_haip_agents26": {"title": "OECD.AI: Governing agentic AI, early findings from the HAIP 2.0 reporting framework (Dec 2026)",
   "url": "https://oecd.ai/en/wonk/governing-agentic-ai-early-findings-from-the-haip-2.0-reporting-framework"},
 "etr_agents26": {"title": "Enterprise Technology Research: Agentic AI Is Live. Enterprise Security Controls Are Not. (Apr 2026)",
   "url": "https://research.etr.ai/etr-data-drop/agentic-ai-is-live.-enterprise-security-controls-are-not"},
}
for k, v in NEW.items():
    s.setdefault(k, v)
json.dump(s, open(SP, "w"), indent=1, ensure_ascii=False); open(SP, "a").write("\n")

P = os.path.join(R, "data", "threads", "agents.json")
d = json.load(open(P))
for q in d["qs"]:
    if q["id"] == "agtq3":
        q.update({
         "says": "Unknown; surveys disagree and none is representative",
         "basis": "In a self-selected October 2026 VentureBeat survey, 39% of enterprises said some or most agents share credentials. A vendor-sponsored survey of 750 leaders found 85% had no formal accountability structure, and another vendor survey found about three in four large firms had rolled back a live customer-facing agent. All are self-reported, and the vendor surveys don't describe their methods. Two sources without a product to sell paint different pictures. In an April 2026 survey of security leaders by Enterprise Technology Research, only 3% had broadly deployed security controls made for agents, and 20% had none, while about half were piloting such controls. Among 26 organizations that build or use agents and reported voluntarily under an OECD framework, 77% described practices for spotting agent risks and 69% had emergency controls such as a way to stop an agent mid-task; organizations that choose to report are likely the better prepared.",
         "quality": "self-reported surveys, mostly from vendors, and one voluntary OECD report; no representative survey",
         "src": ["vb_oct2026", "gravitee_tc", "cxdive_sinch26", "etr_agents26", "oecd_haip_agents26"],
        })
json.dump(d, open(P, "w"), indent=1, ensure_ascii=False); open(P, "a").write("\n")
