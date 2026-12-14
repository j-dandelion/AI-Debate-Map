# Dec 14, 2026: the November 2026 outage cluster (listening lead: "outages are what AI-written code
# looks like"). Adds a reply to aq4a1a (familiar defenses, i.e. patching) saying the rush to patch
# AI-found flaws is itself breaking systems, and an end point saying each outage had an ordinary
# cause and no public evidence ties them to AI-written code. New facts question agtq13.
# Sources read via search excerpts Dec 14: Warner statement (Nov 17), CyberScoop (Nov 18),
# PolitiFact (Nov 19), CIO opinion by Howard Rubin (Dec 9).
# Review (Dec 14, 2026, Opus reviewer; Haiku not offered): 8 fixes applied (Clayton quotes and his
# "unrelated" remark, the DNI's NSA attribution, Rubin's view stated as he put it, title narrowed).
# Level kept at unknown, as the reviewer advised.
# Idempotent.
import json
P = "data/threads/agents.json"; S = "data/sources.json"
d = json.load(open(P)); s = json.load(open(S))
NEW = {
 "warner_outages26": ("Sen. Mark Warner: statement on network outages (Nov 2026)",
   "https://www.warner.senate.gov/newsroom/press-releases/senate-intel-vice-chair-warner-statement-on-network-outages"),
 "cyberscoop_outages26": ("CyberScoop: Consensus mounts that tech outages were fueled by patching of AI-discovered vulnerabilities (Nov 2026)",
   "https://cyberscoop.com/tech-outages-ai-vulnerability-patching/"),
 "politifact_outages26": ("PolitiFact: As AI detects flaws in computer systems, is it causing more tech outages? (Nov 2026)",
   "https://www.politifact.com/article/2026/nov/19/tech-outages-artificial-intelligence-microsoft/"),
 "cio_rubin_outages26": ("CIO (opinion, Howard Rubin): When the fix becomes the failure, part 1 (Dec 2026)",
   "https://www.cio.com/article/4257994/when-the-fix-becomes-the-failure-part-1-aging-systems-ai-generated-code-and-the-forgotten-discipline-of-software-testing.html"),
}
for k, (t, u) in NEW.items(): s.setdefault(k, {"title": t, "url": u})
N = {n["id"]: n for n in d["nodes"]}
a = N["aq4a1a"]
if "aq4a1a1" not in N:
    for k in ("q", "cx", "tk", "kind"): a.pop(k, None)
    a["n"] = ["aq4a1a1"]
    d["nodes"].append({
     "id": "aq4a1a1", "w": "c", "s": 2,
     "t": "The rush to patch is itself breaking systems",
     "x": "After a week of outages in November 2026, at banks, Microsoft, US air traffic control and an NSA network, Senator Mark Warner said the likely cause was pressure to patch AI-found flaws all at once. The top US intelligence official also pointed to patching.",
     "by": "Lawmakers and officials",
     "src": ["warner_outages26", "cyberscoop_outages26", "politifact_outages26"],
     "n": ["aq4a1a1a"], "checked": "2026-12",
     "body": [
      "This reply answers the point that the attack wave can be met with familiar defenses, such as patching. It says the defense has a cost of its own: when AI finds flaws faster than systems can safely absorb fixes, the fixes break things.",
      "In mid-November 2026, Microsoft services, the US air traffic system, some banks' services and an internal network at the National Security Agency all went down within about a week. Senator Mark Warner, vice chair of the Senate Intelligence Committee, said there was no sign of a cyberattack. He said AI was making it possible to find flaws across huge numbers of systems at once, putting pressure on companies and agencies to patch them all immediately, on systems not built for that pace of change.",
      "At a House Homeland Security Committee hearing, Director of National Intelligence Jay Clayton said the rate of patching and upgrading is increasing, though he called the incidents unrelated. In a Fox Business interview he said patching after AI found flaws in a widely used programming language kept some systems from coming back up, including at the NSA.",
      "This shows that senior officials link the outages to the pace of patching, and the DNI tied the NSA outage to it. It doesn't show a shared cause, and Warner called the evidence early."
     ],
     "an": {"v": ["safety", "accountability"], "vx": "Count the cost of fixes, not just of attacks.",
            "a": [{"t": "The outages share a common cause in patch pressure", "hit": "aq4a1a1a"}],
            "f": [{"t": "Warner: pressure to patch AI-found flaws strained systems", "q": "agtq13"}],
            "ch": "Root-cause reports showing unrelated causes."}
    })
    d["nodes"].append({
     "id": "aq4a1a1a", "w": "d", "s": 2,
     "t": "The outages with stated causes had separate, ordinary ones",
     "x": "The companies and agencies gave separate causes: a network upgrade at Microsoft, a router at the FAA, a software bug in JPMorgan's own hardware systems. PolitiFact found no evidence linking the outages, and no public evidence ties them to AI-written code.",
     "by": "Fact-checkers and the companies involved",
     "src": ["politifact_outages26", "cio_rubin_outages26"],
     "n": [], "checked": "2026-12",
     "body": [
      "This reply answers the claim that the rush to patch AI-found flaws caused the November outages. It also answers a louder version heard online, that the outages show what AI-written code looks like.",
      "PolitiFact checked what each organization reported. Microsoft blamed a network capacity upgrade and said the problem wasn't related to AI. Officials said the nationwide flight stop followed a router upgrade at an FAA site, and ruled out a new FAA AI system. JPMorgan Chase blamed a software bug in its own hardware systems. PolitiFact found no evidence that the outages shared a cause.",
      "A December opinion piece in CIO by Howard Rubin, a technology economics researcher, warned against treating the outages as one common-cause event. It argued that changes are outpacing testing, and found no public evidence, as of November 23, that AI-generated code caused them.",
      "This shows that most outages have ordinary stated causes. It doesn't rule out patch pressure as a background factor. The DNI tied the NSA outage to patching, and full root-cause reports are not yet public."
     ],
     "cx": "Whether AI-driven patching made outages more likely, even if no single outage can be traced to it.",
     "tk": "The stated causes are separate and ordinary, and nothing public ties the outages to AI-written code. Officials still see patch pressure as a common background strain; root-cause reports would settle more.",
     "kind": "facts", "q": "agtq13",
     "an": {"v": ["truth"], "vx": "Blame causes that are on the record.",
            "a": [{"t": "Companies' stated causes are complete and accurate"}],
            "f": [{"t": "Microsoft, the FAA and JPMorgan gave separate, ordinary causes", "q": "agtq13"},
                  {"t": "No public evidence that AI-written code caused the outages"}],
            "ch": "Root-cause reports naming patches for AI-found flaws."}
    })
Q = {q["id"]: q for q in d["qs"]}
if "agtq13" not in Q:
    d["qs"].append({"checked": "2026-12", "id": "agtq13", "kind": "facts",
     "q": "Did patching AI-found flaws cause the November 2026 outages?",
     "level": "unknown", "says": "Unknown; officials suspect it, the stated causes are separate",
     "basis": "Senator Warner and the Director of National Intelligence pointed to the pace of patching, and the DNI tied the NSA outage to it. Microsoft, the FAA and JPMorgan named separate causes: a network upgrade, a router and a software bug. PolitiFact found no evidence linking them. No public evidence ties them to AI-written code.",
     "change": "Published root-cause reports for the outages.",
     "src": ["warner_outages26", "cyberscoop_outages26", "politifact_outages26", "cio_rubin_outages26"],
     "moves": {"aq4a1a1": "partly", "aq4a1a1a": "partly"}})
json.dump(d, open(P, "w"), indent=1, ensure_ascii=False); open(P, "a").write("\n")
json.dump(s, open(S, "w"), indent=1, ensure_ascii=False); open(S, "a").write("\n")
print("ok")
