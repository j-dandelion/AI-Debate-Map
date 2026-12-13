# Approach v2: verdicts and anatomies for accessibility. Figures from the existing reviewed bodies (no new sources). No flags earned.
import json
P = "data/threads/accessibility.json"; d = json.load(open(P)); N = {n["id"]: n for n in d["nodes"]}
d["qs"] = [
 {"id": "aq1", "kind": "facts", "q": "Do AI visual assistants help blind people with everyday tasks?",
  "level": "leans", "says": "Leans yes, in small studies",
  "basis": "In a 10-day Maryland study, 11 blind people rated 83% of 418 interactions with Be My AI successful and got near-instant answers. In a two-week Cornell diary study, 20 blind and low-vision people rated a GPT-4o app somewhat satisfying (4.13 of 5).",
  "quality": "two small studies presented at CHI 2026; the Cornell participants were expert users",
  "change": "Larger studies finding blind users gain little over existing tools or volunteers.",
  "src": ["chi26_sayitmyway", "cornell_diary26"], "indep": ["chi26_sayitmyway", "cornell_diary26"],
  "moves": {"ac0": "fits", "ac1": "partly", "ac1a": "fits"}, "checked": "2026-12"},
 {"id": "aq2", "kind": "facts", "q": "Are AI visual assistants reliable enough to trust without checking?",
  "level": "leans", "says": "Leans no",
  "basis": "In the Cornell study, 92% of photo descriptions had no invented details, but 22% of answers were incorrect and 22% of follow-up responses contained invented details; in one case the app missed visible mold on cheese.",
  "quality": "one small diary study with expert users",
  "change": "Larger tests showing error rates low enough for unchecked use on tasks that matter.",
  "src": ["cornell_diary26"], "indep": ["cornell_diary26"],
  "moves": {"ac0": "partly", "ac1": "fits", "ac1a": "partly"}, "checked": "2026-12"},
 {"id": "aq3", "kind": "facts", "q": "Has cheap AI help led to cuts in human support for disabled people?",
  "level": "unknown", "says": "Unknown; worry, but no evidence of cuts yet",
  "basis": "In a survey of 42 people about sign language technology, some worried it would replace interpreters, while others saw uses where no interpreter is available. No source on the map documents cuts.",
  "change": "Budget or staffing data showing human support cut after AI tools arrived.",
  "src": ["atwell_slt25"], "moves": {"ac2": "partly", "ac2a": "partly"}, "checked": "2026-12"},
 {"id": "aq4", "kind": "values", "q": "Who should decide whether an imperfect tool is good enough?",
  "level": "values", "says": "Values question", "moves": {"ac1": "fits", "ac1a": "fits"}},
 {"id": "aq5", "kind": "values", "q": "Does AI widen disabled people's choices, or become an excuse to cut help?",
  "level": "values", "says": "Values question", "moves": {"ac2": "fits", "ac2a": "fits"}},
]
def an(k, v, vx, a, f, ch, p=None):
    N[k]["an"] = {"v": v, "vx": vx, "a": a, "f": f, "ch": ch}
    if p: N[k]["an"]["p"] = p
an("ac0", ["access", "autonomy"], "Disabled people should be able to do everyday tasks on their own terms.",
   [{"t": "Answers are accurate enough to be useful", "hit": "ac1"}, {"t": "AI help adds to human support rather than replacing it", "hit": "ac2"}],
   [{"t": "Users rated 83% of 418 Be My AI interactions successful", "q": "aq1"}],
   "Larger studies showing little gain over existing help.")
an("ac1", ["safety", "truth"], "Tools people rely on for what they can't see must be accurate.",
   [{"t": "Users can't easily catch the errors", "hit": "ac1a"}],
   [{"t": "22% of follow-up responses contained invented details in one study", "q": "aq2"}],
   "Tests showing errors are rare on tasks that matter.")
an("ac1a", ["autonomy", "access"], "Disabled people can judge for themselves when a tool is good enough.",
   [{"t": "Users catch the errors that matter"}],
   [{"t": "Blind users double-checked and chose when to call a human", "q": "aq1"}],
   "Evidence that users miss errors that cause real harm.")
an("ac2", ["care for the vulnerable", "human dignity"], "Cheaper help shouldn't mean less human support.",
   [{"t": "Budget holders will use AI to justify cuts", "hit": "ac2a"}],
   [{"t": "Some deaf survey respondents worried tools would replace interpreters", "q": "aq3"}],
   "Evidence that human support holds steady as AI tools spread.")
an("ac2a", ["autonomy", "access"], "Disabled people should have both options.",
   [{"t": "Cuts can be fought separately from the tools"}],
   [{"t": "No source on the map documents cuts so far", "q": "aq3"}],
   "Cases where support was cut once AI help arrived.")
for k in N:
    for part in ("a", "p", "f"):
        for x in N[k].get("an", {}).get(part, []): assert len(x["t"].split()) <= 15, (k, x["t"])
json.dump(d, open(P, "w"), indent=1, ensure_ascii=False); open(P, "a").write("\n"); print("ok")
