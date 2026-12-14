"""Dec 14, 2026: fill two 'unknown' questions where independent evidence now exists.

hype hyq5 (state-backed AI-agent espionage): unknown -> leans yes.
productivity prq5 (AI code, review time and defects): unknown -> contested.
"""
# Review (Dec 14, 2026, Opus reviewer; Haiku not offered): 5 fixes applied (Recorded Future attribution, Microsoft success rate, survival wording, code smells, Meta caveats); indep narrowed to Microsoft for the state link.
# Idempotent.
import json, os
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SP = os.path.join(R, "data", "sources.json")
s = json.load(open(SP))
NEW = {
 "ms_storm0940_26": {"title": "Microsoft Threat Intelligence: AI-driven, large-scale nation-state campaign using ARTEX enables supply chain compromise (Oct 21, 2026)",
   "url": "https://www.microsoft.com/en-us/security/blog/2026/10/21/storm-0940-uses-artex-agentic-ai-connectwise-supply-chain-compromise/"},
 "cccs_ai_tools26": {"title": "Canadian Centre for Cyber Security: Cyber threat actors increasingly use automated and AI-enabled tools in cyber attacks (Nov 21, 2026)",
   "url": "https://www.cyber.gc.ca/en/news-events/cyber-threat-actors-increasingly-use-automated-ai-enabled-tools-cyber-attacks"},
 "rf_ai_threats26": {"title": "Recorded Future Insikt Group: AI Is Both Target and Tool for Threat Actors (Nov 2026)",
   "url": "https://www.recordedfuture.com/research/ai-cyber-threat-trends-2026"},
 "cloudsek_lynx26": {"title": "CloudSEK: Off the Rails: Inside an Exposed Silent Lynx Server (Nov 11, 2026)",
   "url": "https://www.cloudsek.com/blog/off-the-rails-inside-an-exposed-silent-lynx-server"},
 "record_lynx26": {"title": "The Record: Kazakhstan-linked hackers used AI agent to spy on Central Asian governments (Nov 12, 2026)",
   "url": "https://therecord.media/kazakhstan-hackers-central-asia"},
 "meta_esem26": {"title": "Mockus, Rigby et al. (Meta, ESEM 2026): A Preliminary Analysis of the Impact of AI Assisted/Generated Code on Quality, Centrality and Review Time at Scale",
   "url": "https://drops.dagstuhl.de/storage/00lipics/lipics-vol394-esem2026/LIPIcs.ESEM.2026.93/LIPIcs.ESEM.2026.93.pdf"},
 "zhong_review26": {"title": "Zhong, Noei, Zou and Adams: Human-AI Synergy in Agentic Code Review (arXiv, 2026)",
   "url": "https://arxiv.org/abs/2603.15911"},
 "liu_aidebt26": {"title": "Liu et al.: Debt Behind the AI Boom: A Large-Scale Empirical Study of AI-Generated Code in the Wild (arXiv, 2026)",
   "url": "https://arxiv.org/abs/2603.28592"},
}
for k, v in NEW.items():
    s.setdefault(k, v)
json.dump(s, open(SP, "w"), indent=1, ensure_ascii=False); open(SP, "a").write("\n")

def upd(name, qid, fields):
    P = os.path.join(R, "data", "threads", name + ".json")
    d = json.load(open(P))
    for q in d["qs"]:
        if q["id"] == qid:
            q.update(fields)
    json.dump(d, open(P, "w"), indent=1, ensure_ascii=False); open(P, "a").write("\n")

upd("hype", "hyq5", {
 "level": "leans",
 "says": "Leans yes, by company reports",
 "basis": "Anthropic first reported disrupting such a campaign. Since then, companies other than Anthropic have described similar cases. Microsoft says a China-state aligned group it calls Storm-0940 used the ARTEX agent framework to target hundreds of organizations for data theft, mostly without success, and Canada's cyber agency cites that report without making its own attribution. Recorded Future, relaying another firm's report, describes a campaign against government bodies in Taiwan run by up to eight AI agents with little human help, without naming who ran it. CloudSEK found an espionage group, which it links to Kazakhstan with medium confidence, using an AI agent for reconnaissance, document collection and cleanup; it does not show the group acted for a state. Anthropic and Microsoft both sell AI and security products, and no government has published its own attribution.",
 "quality": "company incident reports, with one state attribution from Microsoft; no government attribution of its own yet",
 "change": "A government attribution, or evidence that the reported cases were not state-backed or not run by AI agents.",
 "src": ["espionage", "ms_storm0940_26", "cccs_ai_tools26", "rf_ai_threats26", "cloudsek_lynx26", "record_lynx26"],
 "indep": ["ms_storm0940_26"],
})

upd("productivity", "prq5", {
 "level": "contested",
 "says": "Contested",
 "basis": "Faros AI's reports find longer reviews, more bugs and more incidents alongside more AI-written code, but Faros sells developer analytics and shows correlations. Independent studies now point both ways. In 300 open-source projects, reviewers went 11.8% more rounds on AI-generated code. Across 302,600 AI-written commits, 7.5% to 14.8% of each assistant's commits added at least one issue flagged by code checkers, mostly code smells (signs of hard-to-maintain code), and 22.7% of those issues were still there in the latest version; there is no comparison with human-written code. At Meta, changes with more code from its completion tool were reviewed somewhat faster and were not linked to more outages, but most authors work for Meta, engineers chose where to use the tool, and the authors say the comparison is muddied because AI code lands more in test files, larger changes and less central code.",
 "quality": "two independent open-source studies, a company study of its own tool with confounds, and a vendor report",
 "change": "Studies comparing AI and human code on the same kinds of tasks, especially with coding agents rather than autocomplete.",
 "src": ["faros_paradox", "faros_2026_hn", "zhong_review26", "liu_aidebt26", "meta_esem26"],
 "indep": ["zhong_review26", "liu_aidebt26"],
})
