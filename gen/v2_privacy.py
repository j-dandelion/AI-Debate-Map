# Approach v2: verdicts, anatomies and flags for privacy. Figures from the existing reviewed bodies (no new sources).
import json
P = "data/threads/privacy.json"; d = json.load(open(P)); N = {n["id"]: n for n in d["nodes"]}
d["qs"] = [
 {"id": "pq1", "kind": "facts", "q": "Do major AI chat services keep and reuse people's chats?",
  "level": "settled", "says": "Yes, by the companies' own policies",
  "basis": "Anthropic keeps chats from consumers who allow training for five years. Google says a subset of Gemini chats is read by human reviewers and kept up to three years. Meta said in October 2025 it would use AI chats to target ads outside the EU, UK and South Korea, with no opt-out. Limits and settings differ by company.",
  "quality": "the companies' own published policies, reported by independent press",
  "change": "Policy changes ending retention and reuse of consumer chats.",
  "src": ["anth_terms", "gemini_privacy_hub", "tc_meta_ads", "tc_terms"], "indep": ["tc_meta_ads", "tc_terms"],
  "moves": {"p0": "fits", "p1": "partly", "p2a": "fits"}, "checked": "2026-12"},
 {"id": "pq2", "kind": "facts", "q": "Do most people leave privacy settings on their defaults?",
  "level": "leans", "says": "Leans yes, from evidence in other fields",
  "basis": "A classic 2003 study in Science found consent rates for organ donation far higher where donation was the default than where people had to opt in. No source on the map measures how many AI users change their training settings.",
  "quality": "strong evidence on defaults in general; none on AI settings specifically",
  "change": "Data showing most AI users change their training settings.",
  "src": ["defaults_jg"], "indep": ["defaults_jg"], "moves": {"p1": "partly", "p1a": "fits", "p2a1": "partly"}, "checked": "2026-12"},
 {"id": "pq3", "kind": "facts", "q": "Can courts make AI companies keep or hand over chats?",
  "level": "settled", "says": "Yes, it has happened",
  "basis": "In The New York Times' copyright suit, a court ordered OpenAI to keep ChatGPT logs it would otherwise have deleted, and later to hand over 20 million de-identified conversations, down from the 1.4 billion the Times first sought. OpenAI said it complied.",
  "quality": "court records and press reports of one major case",
  "change": "An appeals ruling barring such orders.",
  "src": ["logs", "techrepublic_nyt_logs", "tomsguide_20m"], "indep": ["logs", "techrepublic_nyt_logs"],
  "moves": {"p1a": "fits", "p2a": "fits"}, "checked": "2026-12"},
 {"id": "pq4", "kind": "facts", "q": "Do people tell chatbots more personal things than they tell search engines?",
  "level": "unknown", "says": "Unknown; no source on the map compares them",
  "basis": "Meta says more than a billion people chat with Meta AI monthly, often at length, but no source on the map measures how personal chats are compared with searches.",
  "change": "Studies comparing the sensitivity of chat and search data from the same users.",
  "src": ["tc_meta_ads"], "moves": {"p2": "partly", "p2a": "fits"}, "checked": "2026-12"},
 {"id": "pq5", "kind": "values", "q": "Does an opt-out count as consent?",
  "level": "values", "says": "Values question", "moves": {"p1": "fits", "p1a": "fits"}},
 {"id": "pq6", "kind": "values", "q": "Should privacy depend on users choosing the right settings?",
  "level": "values", "says": "Values question", "moves": {"p2a1": "fits", "p0": "fits"}},
]
def an(k, v, vx, a, f, ch, p=None):
    N[k]["an"] = {"v": v, "vx": vx, "a": a, "f": f, "ch": ch}
    if p: N[k]["an"]["p"] = p
an("p0", ["privacy", "autonomy"], "What people say in private shouldn't become a company's asset.",
   [{"t": "Settings don't give users real control", "hit": "p1"}, {"t": "Chat data is more sensitive than older data", "hit": "p2"}],
   [{"t": "Meta said AI chats would target ads, with no opt-out", "q": "pq1"}],
   "Policies that stop keeping and reusing consumer chats.")
an("p1", ["autonomy", "progress"], "People can choose for themselves how their data is used.",
   [{"t": "Users know about the setting and use it", "hit": "p1a"}, {"t": "Other companies offer similar settings"}],
   [{"t": "Anthropic's 2025 terms let consumers turn training off", "q": "pq1"}],
   "Data showing few users change the default.")
N["p1"]["flags"] = [{"f": "narrow", "why": "It rests on one company's terms; other companies' policies differ, as the opening shows."}]
an("p1a", ["privacy", "autonomy"], "Consent should be asked for, not assumed.",
   [{"t": "AI users behave like people facing other defaults"}],
   [{"t": "A court ordered OpenAI to keep logs it would have deleted", "q": "pq3"}],
   "Data showing most AI users actively choose their setting.")
N["p1a"]["flags"] = [{"f": "narrow", "why": "Its evidence on defaults comes from organ donation, not AI settings."}]
an("p2", ["progress"], "AI should be judged by the same standard as other tech.",
   [{"t": "Chat data is like search and social data", "hit": "p2a"}],
   [{"t": "An FTC report found social media firms collected data with few opt-outs"}],
   "Evidence that chat data is used in new or more harmful ways.")
an("p2a", ["privacy", "care for the vulnerable"], "The more personal the data, the more care it needs.",
   [{"t": "People confide more in chatbots than in search", "shared": False}, {"t": "Private options won't reach most users", "hit": "p2a1"}],
   [{"t": "A court ordered 20 million ChatGPT conversations handed over", "q": "pq3"}],
   "Studies showing chats are no more sensitive than searches.")
N["p2a"]["an"]["a"][0].pop("shared")
N["p2a"]["flags"] = [{"f": "overstated", "why": "No source on the map compares how personal chats and searches are."}]
an("p2a1", ["autonomy", "privacy"], "People who care about privacy should have ways to protect it.",
   [{"t": "People will find and use the private options"}],
   [{"t": "Apple says apps on its on-device model keep prompts on the device"}],
   "Evidence that private options stay niche or still keep data.")
for k in N:
    for part in ("a", "p", "f"):
        for x in N[k].get("an", {}).get(part, []): assert len(x["t"].split()) <= 15, (k, x["t"])
json.dump(d, open(P, "w"), indent=1, ensure_ascii=False); open(P, "a").write("\n"); print("ok")
