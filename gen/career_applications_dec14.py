# Dec 14, 2026: AI-written applications and entry-level hiring (listening lead, Dec 14).
# cr1b ("Part of the drop has other causes") stops being an end point. Adds cr1b1 (c): AI cuts beginners'
# hiring another way, by making applications less informative, and end point cr1b1a (d): the estimate is
# tentative, firms are adapting, and other studies find no harm to matching. New facts questions crq6, crq7.
# Sources read Dec 14: Ramani and Zhang, "Adversarial Hiring" (MIT job-market paper, Dec 7, 2026; read via
# the authors' PDF and a Dec 10 news summary); Cui, Dias and Ye (Cowles discussion paper 2577, Nov 2026);
# Tilburg University release on Zaccaria et al. (Feb 2026); Ashlagi, Johari, Kleinberg, Murthy (arXiv, Sep 2026).
# Review (Dec 14, 2026, Opus reviewer; Haiku not offered): 5 fixes applied (59% is 2026 so far; Cui et al.'s
# newcomer warning; "no short-term evidence" wording; Freelancer.com is a freelance market; title no longer says
# "small"). Optional applied: unsourced affiliations dropped, 2010 to 2022, open-source detector.
# Idempotent.
import json
P = "data/threads/career.json"; S = "data/sources.json"
d = json.load(open(P)); s = json.load(open(S))
NEW = {
 "ramani_zhang26": ("Ramani and Zhang (MIT): Adversarial Hiring, working paper (Dec 7, 2026)",
   "https://drive.google.com/file/d/1_u30ecKI2NnLjyE7fbSLbcpKF-njASfb/view"),
 "maccus_hiring26": ("MACCUS: Two studies find AI is squeezing junior hiring from both sides of the desk (Dec 10, 2026)",
   "https://maccus.fr/en/ai-entry-level-hiring/"),
 "cui_signal26": ("Cui, Dias and Ye: Signaling in the Age of AI: Evidence from Cover Letters (Cowles Foundation, Nov 2026)",
   "https://cowles.yale.edu/sites/default/files/2026-11/d2577.pdf"),
 "tilburg_cover26": ("Tilburg University: AI improves cover letters, but worsens matching in the labor market (Feb 2026)",
   "https://www.tilburguniversity.edu/current/press-releases/ai-improves-cover-letters-worsens-matching-labor-market"),
 "ashlagi_eval26": ("Ashlagi, Johari, Kleinberg and Murthy: The Evaluation Bottleneck in Hiring (arXiv, Sep 2026)",
   "https://arxiv.org/html/2609.30058"),
}
for k, (t, u) in NEW.items(): s.setdefault(k, {"title": t, "url": u})
N = {n["id"]: n for n in d["nodes"]}
b = N["cr1b"]
if "cr1b1" not in b["n"]:
    for k in ("cx", "tk", "kind", "q"): b.pop(k, None)
    b["n"].append("cr1b1")
    d["nodes"].append({
     "id": "cr1b1", "w": "c", "s": 2,
     "t": "AI also cuts beginners' hiring by making applications say less",
     "x": "MIT economists find AI-written text makes LinkedIn profiles less useful for predicting pay. Where beginners are hard to judge on paper, firms turned to referrals, credentials and harder interviews, and hired fewer. They estimate this explains about a fifth of the entry-level slowdown relative to experienced hiring since 2023.",
     "by": "Labor economists studying hiring",
     "src": ["ramani_zhang26", "maccus_hiring26", "cui_signal26", "tilburg_cover26"],
     "n": ["cr1b1a"], "checked": "2026-12",
     "body": [
      "This reply answers the point that the entry-level slump has other causes. It accepts that AI doing junior work is not the whole story, and argues AI hurts beginners by a second route: when everyone can send a polished, tailored application, applications stop telling employers who is good.",
      "In a December 2026 working paper, MIT economists Arjun Ramani and Whitney Zhang tracked edits to US LinkedIn profiles. An open-source detector classed nearly 40% of new profile text as AI-written, and AI-written edits made profiles 17.5% less useful for predicting a worker's next wage. In Glassdoor data on nearly 10,000 firms, the share of hires from online applications fell from 72% in 2023 to 59% so far in 2026. For entry-level jobs where candidates are hard to read on paper, firms hired more through recruiters and referrals, favored more education and experience, toughened interviews and hired fewer. The authors estimate this explains about a fifth of the slowdown in entry-level hiring relative to experienced hiring since 2023.",
      "Other studies find the same loss of signal. On Freelancer.com, after an AI cover-letter tool launched, the link between a tailored cover letter and a callback fell by 52%, and employers leaned more on work histories. In a Tilburg University experiment, recruiters were no better than chance at spotting AI-written letters, and AI lifted weaker letters to average.",
      "This shows a real mechanism. It doesn't show how large it is across the economy: the authors call their slowdown estimate tentative."
     ],
     "an": {"v": ["fairness", "livelihood"], "vx": "Beginners without contacts need a fair way to show what they can do.",
            "a": [{"t": "Polished AI applications hide which beginners are good", "hit": "cr1b1a"},
                  {"t": "Beginners rely more on online applications than on contacts", "shared": True}],
            "f": [{"t": "Freelancer.com: tailoring-callback link fell 52% after an AI tool", "q": "crq6"},
                  {"t": "MIT paper: about a fifth of the relative entry-level slowdown", "q": "crq7"}],
            "ch": "Firms finding new signals that restore beginners' hiring."}
    })
    d["nodes"].append({
     "id": "cr1b1a", "w": "d", "s": 2,
     "t": "The effect's size is uncertain, and firms are adapting",
     "x": "The MIT authors call their slowdown estimate tentative. The Freelancer.com study found no short-term sign the weaker signal hurt overall matching or wages. Earlier hiring tests that added information expanded hiring, and the authors say AI used in hiring could add signal too.",
     "by": "Labor economists and hiring researchers",
     "src": ["ramani_zhang26", "maccus_hiring26", "cui_signal26", "ashlagi_eval26"],
     "n": [], "checked": "2026-12",
     "body": [
      "This reply answers the claim that AI-written applications are shutting beginners out. It accepts that applications now say less, but argues the harm is uncertain and that hiring can adjust.",
      "Ramani and Zhang write that they are most confident AI changed interview processes and cut the share of hires from online applications, while their results on the broader hiring slowdown are more tentative. Their data come from Glassdoor, which leans toward white-collar workers. Their paper is a working paper, not yet peer reviewed.",
      "The Freelancer.com study by Cui, Dias and Ye found employers shifted to other signals, such as work history, which the authors say may favor established workers over newcomers. It found no evidence of a short-term effect on overall matching rates or wages. Ramani and Zhang also find that when firms adopted coding tests and one-way video interviews between 2010 and 2022, tools that added information, they expanded hiring, and they suggest AI could be used the same way. A theoretical model by Ashlagi, Johari, Kleinberg and Murthy, a preliminary draft, finds a cheap middle stage of assessment can give capable beginners without experience a path to screening.",
      "This shows the problem may be fixable and its size unsettled. It doesn't show that beginners are unharmed now, since the same studies find employers leaning on experience and contacts that beginners lack."
     ],
     "cx": "How much AI-written applications cut entry-level hiring, and whether better assessments can restore beginners' chances.",
     "tk": "Several studies agree applications now carry less information and employers lean on experience and contacts. How much this cuts entry-level hiring rests on one new working paper, so the size is unknown.",
     "kind": "facts", "q": "crq7",
     "an": {"v": ["truth", "progress"], "vx": "Measure the harm before redesigning hiring around it.",
            "a": [{"t": "Firms can find new signals that work for beginners"}],
            "f": [{"t": "Freelancer.com study: no short-term sign of effects on matching or wages", "q": "crq6"},
                  {"t": "MIT authors call their slowdown estimate tentative", "q": "crq7"}],
            "ch": "Replications finding large entry-level hiring losses from AI applications."}
    })
Q = {q["id"]: q for q in d["qs"]}
if "crq6" not in Q:
    d["qs"] += [
     {"checked": "2026-12", "id": "crq6", "kind": "facts",
      "q": "Do AI-written applications make it harder for employers to tell applicants apart?",
      "level": "leans", "says": "Leans yes",
      "basis": "On Freelancer.com, the link between cover-letter tailoring and callbacks fell 52% after an AI writing tool launched. AI-written LinkedIn edits made profiles 17.5% less useful for predicting pay. In a Tilburg experiment, recruiters could not spot AI-written letters, and AI lifted weaker letters to average.",
      "quality": "several new studies, mostly working papers",
      "change": "Studies finding applications still predict job performance as well as before.",
      "src": ["cui_signal26", "ramani_zhang26", "tilburg_cover26"],
      "indep": ["cui_signal26", "ramani_zhang26", "tilburg_cover26"],
      "moves": {"cr1b1": "fits", "cr1b1a": "partly"}},
     {"checked": "2026-12", "id": "crq7", "kind": "facts",
      "q": "How much of the entry-level hiring slowdown comes from AI-written applications?",
      "level": "unknown", "says": "Unknown; one estimate says about a fifth of the relative slowdown",
      "basis": "Ramani and Zhang estimate lost application information explains about a fifth of the slowdown in entry-level hiring relative to experienced hiring since 2023, and call that result tentative. A separate study of Freelancer.com, a freelance marketplace, found no short-term evidence of effects on overall matching or wages.",
      "quality": "one working paper, not yet peer reviewed",
      "change": "Replications using other hiring data.",
      "src": ["ramani_zhang26", "cui_signal26"],
      "indep": [],
      "moves": {"cr1b1": "partly", "cr1b1a": "fits"}}]
    for q in d["qs"]:
        if q["id"] == "crq2": q["moves"].setdefault("cr1b1", "partly")
json.dump(d, open(P, "w"), indent=1, ensure_ascii=False); open(P, "a").write("\n")
json.dump(s, open(S, "w"), indent=1, ensure_ascii=False); open(S, "a").write("\n")
print("ok")
