# Dec 14, 2026: the AI-run attack wave of Oct to Nov 2026 (listening lead). Sources re-read today:
# NCSC blog (Nov 24, updated Dec 3), CISA alert on agentic offensive frameworks (Nov 30, rev. Dec 8),
# Unit 42 "A Tipping Point" (Dec 1), FBI Flash on ARTEX (Nov 13; listed in CISA's resources).
# - agtq9 (are attackers using AI agents?) moves from unknown to settled yes: two governments confirm it.
# - aq4's FBI alert now has a source (an older lead).
# - New reply aq4a1 (the wave since October) and end point aq4a1a (old weaknesses, faster and noisy),
#   with a new facts question agtq12 (do the attacks exploit new kinds of weakness?).
# - agtq10 notes VulnCheck's November count via Unit 42: 2 of about 38,000 Glasswing findings exploited.
# Review (Dec 14, 2026, Opus reviewer; Haiku not offered): 11 fixes applied (dates from September,
# Unit 42 wording, "noisy" credited to NCSC only, narrower agtq12 question, tk without the unsourced
# "turning victims away"). Declined: a clause on NCSC's Dec 1 blog, not read here.
# Idempotent.
import json
P = "data/threads/agents.json"; S = "data/sources.json"
d = json.load(open(P)); s = json.load(open(S))
NEW = {
 "ncsc_agentic26": ("NCSC: Familiar weaknesses, exploited faster: defending against agentic cyber attacks (Nov 2026)",
   "https://www.ncsc.gov.uk/blogs/familiar-weaknesses-exploited-faster-defending-against-agentic-cyber-attacks"),
 "cisa_aof26": ("CISA: Defending against malicious use of agentic offensive frameworks (Nov 2026, updated Dec 2026)",
   "https://www.cisa.gov/news-events/alerts/2026/11/30/defending-against-malicious-use-agentic-offensive-frameworks"),
 "unit42_tipping26": ("Unit 42 (Palo Alto Networks): A tipping point: incident response and this moment in cybersecurity (Dec 2026)",
   "https://unit42.paloaltonetworks.com/black-october/"),
 "fbi_artex26": ("FBI Flash: Threat overview of the ARTEX autonomous penetration testing framework (Nov 2026)",
   "https://www.ic3.gov/CSA/2026/261113.pdf"),
}
for k, (t, u) in NEW.items(): s.setdefault(k, {"title": t, "url": u})
N = {n["id"]: n for n in d["nodes"]}
aq4 = N["aq4"]
if "fbi_artex26" not in aq4["src"]: aq4["src"].append("fbi_artex26")
aq4a = N["aq4a"]
if "aq4a1" not in N:
    q_old = aq4a.pop("q", None)
    for k in ("cx", "tk", "kind"): aq4a.pop(k, None)
    aq4a["n"] = ["aq4a1"]
    d["nodes"].append({
     "id": "aq4a1", "w": "c", "s": 2,
     "t": "Since September, AI-agent attacks have surged anyway",
     "x": "From autumn 2026, the UK's cyber agency saw a marked rise in AI-assisted attacks, and the US agency CISA responded to numerous ones against government bodies. Palo Alto Networks' response team expects more than 30% more cases than in 2025, almost all of the surge in October and November.",
     "by": "Security agencies and incident responders",
     "src": ["ncsc_agentic26", "cisa_aof26", "unit42_tipping26"],
     "n": ["aq4a1a"], "checked": "2026-12",
     "body": [
      "This reply answers the point that, so far, flaws found with AI aren't exploited more than others. It accepts that count and says it was the wrong thing to watch: the harm arrived another way, through attack tools that run on their own.",
      "In November 2026 the UK's National Cyber Security Centre wrote that since September it had seen a marked rise in AI-assisted attacks, as attackers turned red-team tools built on AI agents against real targets. The US Cybersecurity and Infrastructure Security Agency said it had responded to numerous incidents involving such tools at federal civilian agencies, state, local, tribal and territorial governments and critical infrastructure. The FBI had already issued an alert about one of them, ARTEX.",
      "Incident responders report the strain. Unit 42, Palo Alto Networks' response team, says its cases are on pace to rise more than 30% over 2025, with October and November accounting for almost all of the surge. Hours per case rose 63%, and about two-thirds of the extra hours were in cases where attackers used AI. It also reports rises in cases not tied to AI.",
      "This shows that AI-agent attacks are rising fast and are costly to respond to. It doesn't show how many succeeded, and Unit 42 sells incident response, so its counts may lean toward alarm."
     ],
     "an": {"v": ["safety"], "vx": "Judge the threat by harm, not one statistic.",
            "a": [{"t": "Responder caseloads reflect real growth in attacks", "hit": "aq4a1a"}],
            "f": [{"t": "UK agency saw a marked rise; US agency handled numerous incidents", "q": "agtq9"},
                  {"t": "Unit 42: cases on pace to rise over 30% on 2025"}],
            "ch": "Caseloads falling back to earlier levels."}
    })
    d["nodes"].append({
     "id": "aq4a1a", "w": "d", "s": 2,
     "t": "The attacks are old tricks done faster, and they're noisy",
     "x": "The UK agency says none of the weaknesses being exploited are new, and the tools give no new ability, only speed and scale. CISA says the tactics haven't changed. The UK agency adds that today's tools are noisy and easier to catch, so the usual defenses still work.",
     "by": "Security agencies",
     "src": ["ncsc_agentic26", "cisa_aof26"],
     "n": [], "checked": "2026-12",
     "body": [
      "This reply answers the point that AI-run attacks have surged since October. It doesn't deny the rise. It says the attacks work through the same old gaps, so the answer is familiar.",
      "The UK's National Cyber Security Centre wrote that none of the weaknesses being exploited are new, and that the tools the agents use give no ability a typical attacker didn't already have. What has changed is how fast, persistently and cheaply attacks can be run. The agents mostly find easy targets: passwords left in code, default logins, misconfigured systems and weak interfaces. CISA, the US agency, likewise says these tools don't change attackers' tactics or the flaws they target, only the speed and scale.",
      "The UK agency notes an advantage for defenders: today's tools trade stealth for speed, send a lot of traffic and touch almost anything they find, which makes them easier to detect. CISA likewise advises watching for bursts of activity. The advice is the usual list: know what's exposed, patch, fix settings and use strong sign-in.",
      "This shows that the current wave can be met with known defenses. It doesn't show that defenders have the staff to apply them in time, and the UK agency warns that later tools may be built to be quiet."
     ],
     "cx": "Whether familiar defenses can keep pace with attacks run at machine speed, and whether quieter tools will follow.",
     "tk": "Both agencies agree the weaknesses are old. The open question is capacity: responders report each case now takes far more hours, which bears on whether known fixes get applied in time.",
     "kind": "facts", "q": "agtq12",
     "an": {"v": ["safety", "truth"], "vx": "Fix the basics before fearing the new.",
            "a": [{"t": "Organizations can apply familiar defenses fast enough"}],
            "f": [{"t": "UK agency: none of the exploited weaknesses are new", "q": "agtq12"},
                  {"t": "Today's attack frameworks are noisy and easier to detect"}],
            "p": [{"t": "Quieter attack tools would change this", "by": 2027}],
            "ch": "Attacks that use new kinds of flaw at scale."}
    })
Q = {q["id"]: q for q in d["qs"]}
q9 = Q["agtq9"]
q9.update({"level": "settled", "says": "Settled yes",
  "basis": "Google's threat researchers reported cases from May 2026. By November, the UK's National Cyber Security Centre reported a marked rise in AI-assisted attacks since September, and the US agency CISA said it had responded to numerous incidents involving AI attack frameworks.",
  "quality": "two national security agencies, a company's threat research and an FBI alert",
  "change": "The agencies withdrawing their reports.",
  "src": ["gtig_may26", "gtig_nov26", "helpnet_gtig_nov26", "ncsc_agentic26", "cisa_aof26", "fbi_artex26"],
  "indep": ["ncsc_agentic26", "cisa_aof26"]})
q9["moves"].update({"aq4": "fits", "aq4a1": "fits"})
q10 = Q["agtq10"]
if "unit42_tipping26" not in q10["src"]:
    q10["src"].append("unit42_tipping26")
    q10["says"] = "Leans no, so far"
    q10["basis"] = ("A 2026 VulnCheck count found about 1.3% of flaws credited to AI-assisted discovery had been exploited, roughly the rate for all flaws. "
                    "Its November count of Anthropic's Project Glasswing, cited by Unit 42, found just two of about 38,000 findings linked to known exploitation.")
    q10["quality"] = "one security firm's counts, as of November 2026"
    q10["moves"]["aq4a1"] = "partly"
if "agtq12" not in Q:
    d["qs"].append({"checked": "2026-12", "id": "agtq12", "kind": "facts",
     "q": "Do the AI agent-framework attacks of late 2026 exploit new kinds of weakness?",
     "level": "settled", "says": "Settled no, so far",
     "basis": "The UK's National Cyber Security Centre says none of the weaknesses being exploited are new and the tools give no new capability; CISA says the tactics and targeted flaws haven't changed, only speed and scale.",
     "quality": "two national security agencies' incident findings",
     "change": "Attacks that use new kinds of flaw, or quieter tools built to avoid detection.",
     "src": ["ncsc_agentic26", "cisa_aof26"], "indep": ["ncsc_agentic26", "cisa_aof26"],
     "moves": {"aq4a1a": "fits", "aq4a1": "partly"}})
json.dump(d, open(P, "w"), indent=1, ensure_ascii=False); open(P, "a").write("\n")
json.dump(s, open(S, "w"), indent=1, ensure_ascii=False); open(S, "a").write("\n")
print("ok")
