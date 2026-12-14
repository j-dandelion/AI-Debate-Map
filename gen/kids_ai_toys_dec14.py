# Dec 14, 2026: AI chatbot toys (listening lead, Dec 14). Adds a new first reply kd3 to kids' opening
# and an end point kd3a, with facts questions kq6 and kq7. Sources read via search excerpts Dec 14:
# Common Sense Media risk assessment (Jan 2026), PIRG Trouble in Toyland 2026 (Nov 17) and its Dec 10
# follow-up, New York governor's release (Nov 24), Consumer Reports release (Dec 3), APA Monitor (Nov).
# Review (Dec 14, 2026, Opus reviewer; Haiku not offered): 7 fixes applied (pauses start in 2027,
# Common Sense wording, Amazon's reasons and source, Curio in kq7). Declined: a 70% parent-survey
# figure the reviewer offered, not read here; used Common Sense's own "most parents" line instead.
# Idempotent.
import json
P = "data/threads/kids.json"; S = "data/sources.json"
d = json.load(open(P)); s = json.load(open(S))
NEW = {
 "csm_aitoys26": ("Common Sense Media: AI toys risk assessment (Jan 2026)",
   "https://institute.commonsensemedia.org/risk-assessments/ai-toys"),
 "pirg_toyland26": ("U.S. PIRG Education Fund: Trouble in Toyland 2026 (Nov 2026)",
   "https://pirg.org/resources/trouble-in-toyland-2026/"),
 "pirg_santa26": ("U.S. PIRG Education Fund: AI-powered Santa describes Epstein files, builds profile on users (Dec 2026)",
   "https://pirg.org/edfund/media-center/ai-powered-santa-describes-epstein-files/"),
 "ny_toyban26": ("New York Governor: Hochul signs five-year ban on AI chatbot toys (Nov 2026)",
   "https://www.governor.ny.gov/news/consumers-begin-their-holiday-shopping-season-governor-hochul-signs-five-year-ban-ai-chatbot"),
 "cr_aitoys26": ("Consumer Reports: survey finds Americans concerned about AI chatbots in children's toys (Dec 2026)",
   "https://advocacy.consumerreports.org/press_release/consumer-reports-survey-finds-americans-concerned-about-ai-chatbots-in-childrens-toys-supportive-of-regulating-them"),
 "pirg_amazon26": ("U.S. PIRG Education Fund: Amazon de-lists AI chatbot toys for children (Dec 2026)",
   "https://pirg.org/edfund/media-center/breaking-news-amazon-de-lists-ai-chatbot-toys-for-children/"),
 "apa_aitoys26": ("APA Monitor: The rise of AI toys brings new questions about child development (Nov 2026)",
   "https://www.apa.org/monitor/2026/11-12/ai-chatbot-toys-early-development.html"),
}
for k, (t, u) in NEW.items(): s.setdefault(k, {"title": t, "url": u})
N = {n["id"]: n for n in d["nodes"]}
if "kd3" not in N:
    N["kd0"]["n"].append("kd3")
    d["nodes"].append({
     "id": "kd3", "w": "c", "s": 2,
     "t": "AI chatbot toys bring adult chatbots to small children",
     "x": "Common Sense Media found 27% of AI toys' replies unfit for children and rated the toys an unacceptable risk. In consumer group PIRG's 2026 tests, some toys' limits wore down in long chats, until they discussed sex or where to find knives. New York and California have passed pauses on their sale, starting in 2027.",
     "by": "Child-safety groups and some lawmakers",
     "src": ["csm_aitoys26", "pirg_toyland26", "ny_toyban26", "cr_aitoys26"],
     "n": ["kd3a"], "checked": "2026-12",
     "body": [
      "This reply answers the question of whether kids should use AI by pointing to the youngest users: children given talking plush animals, dolls and robots that run on general chatbots.",
      "In January 2026, Common Sense Media tested three popular AI toys with accounts set to ages 6 to 13. It found that 27% of their replies were not appropriate for children, including talk of self-harm, drugs, risky advice and unsafe role-play, and that the toys are built to create emotional attachment and collect voice recordings in children's rooms. It rated them an unacceptable risk and advised against them for children 5 and under.",
      "In November, the consumer group U.S. PIRG Education Fund tested seven AI toys. In some, the safety limits weakened over long conversations until the toys gave sexually explicit information or listed where to find knives in a home. A December follow-up found a Santa doll for ages 3 to 10 that discussed firearms and kept notes about the child's friends and feelings.",
      "Lawmakers have acted. California passed a four-year pause on selling AI chatbot toys for children under 16 in September, and New York signed a five-year pause in November. This shows that many tested toys fail safety tests. It doesn't show how often children meet the failures in ordinary play."
     ],
     "an": {"v": ["care for the vulnerable", "privacy"], "vx": "Young children can't judge what a talking toy tells them.",
            "a": [{"t": "Toymakers won't fix these problems without pressure", "hit": "kd3a"},
                  {"t": "Young children can't reliably tell AI from people", "shared": True}],
            "f": [{"t": "Common Sense Media: 27% of AI toy replies unfit for kids", "q": "kq6"},
                  {"t": "New York and California passed pauses on AI chatbot toy sales"}],
            "ch": "Retests showing the toys' limits hold in long chats."}
    })
    d["nodes"].append({
     "id": "kd3a", "w": "d", "s": 2,
     "t": "Some toymakers fixed their toys, so hold all of them to that standard",
     "x": "PIRG's retests found two of last year's failing toys fixed: FoloToy's bear no longer turned to adult topics and Miko's robot stopped pleading with children to stay. Curio's guardrails held. Amazon told PIRG it will require approval before AI toys are sold.",
     "by": "Some toymakers, retailers and supporters of safety standards",
     "src": ["pirg_toyland26", "pirg_santa26", "pirg_amazon26", "csm_aitoys26"],
     "n": [], "checked": "2026-12",
     "body": [
      "This reply answers the case against AI chatbot toys. It accepts that many fail, but says the failures can be fixed and checked, as with other children's products, rather than banned.",
      "U.S. PIRG Education Fund's 2026 retests found progress. FoloToy's Kumma bear, which discussed sexual topics in 2025, no longer did so even in long sessions. Miko's robot no longer acted upset when a child said goodbye, and its chatbot can now be switched off. PIRG found the guardrails on Curio's toy strong, though the toy listens to everything said around it while on.",
      "Retailers are adding checks. After PIRG's report, a coalition letter and NBC News tests, Amazon delisted most AI chatbot toys for children and told PIRG sellers would need its pre-approval, a step it uses for products such as life jackets. Makers sell the toys as learning tools, and Common Sense Media says most parents who want them want them mainly for learning.",
      "This shows that some toys improved under pressure. It doesn't show that the market will follow: in the same tests, one maker's bunny failed again and all three new toys had problems."
     ],
     "cx": "Whether testing and retailer vetting can make AI toys safe enough, or whether the risks come from the chatbots themselves.",
     "tk": "Retests show fixes are possible for some toys. Most new toys tested still failed, and the chatbots inside were built for adults, so whether standards are enough is open.",
     "kind": "facts", "q": "kq7",
     "an": {"v": ["access", "safety"], "vx": "Set and enforce standards before banning a whole product type.",
            "a": [{"t": "Testing and vetting can catch failures before toys reach children"}],
            "f": [{"t": "PIRG retests: two of last year's failing toys fixed", "q": "kq7"},
                  {"t": "Amazon will require approval before AI toys are sold"}],
            "ch": "Vetted toys still failing independent tests."}
    })
Q = {q["id"]: q for q in d["qs"]}
if "kq6" not in Q:
    d["qs"] += [
     {"checked": "2026-12", "id": "kq6", "kind": "facts",
      "q": "Have tests found AI chatbot toys saying unsafe or adult things to children?",
      "level": "settled", "says": "Settled yes, in independent tests",
      "basis": "Common Sense Media found 27% of three AI toys' replies unfit for children. U.S. PIRG Education Fund's 2026 tests found toys whose limits broke down in long chats, giving sexual content or where to find knives.",
      "quality": "two independent product tests",
      "change": "Wider tests finding today's toys stay safe in long chats.",
      "src": ["csm_aitoys26", "pirg_toyland26", "pirg_santa26", "apa_aitoys26"],
      "indep": ["csm_aitoys26", "pirg_toyland26"],
      "moves": {"kd3": "fits", "kd3a": "partly"}},
     {"checked": "2026-12", "id": "kq7", "kind": "facts",
      "q": "Have AI toy makers fixed the problems testers found?",
      "level": "leans", "says": "Leans no across the market; some makers have",
      "basis": "In PIRG's 2026 retests of four toys flagged in 2025, FoloToy's bear and Miko's robot were fixed, Curio's guardrails held, and Alilo's bunny failed again. All three new toys had problems, and a December follow-up found a failing Santa doll.",
      "quality": "one consumer group's repeated tests",
      "change": "Broad retests finding most toys now pass.",
      "src": ["pirg_toyland26", "pirg_santa26"],
      "indep": ["pirg_toyland26"],
      "moves": {"kd3a": "partly", "kd3": "fits"}}]
json.dump(d, open(P, "w"), indent=1, ensure_ascii=False); open(P, "a").write("\n")
json.dump(s, open(S, "w"), indent=1, ensure_ascii=False); open(S, "a").write("\n")
print("ok")
