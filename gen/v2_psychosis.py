# Approach v2, first debate: evidence verdicts (qs), end-point links (q), anatomies and flags for psychosis.
# Sources re-read Dec 13, 2026: psypost_rare (Vanderbilt JAMA Psychiatry letter), apa_psychosis, aarhus_2026.
# Do not re-run after reviewer fixes are applied by hand (it would overwrite them).
import json
P = "data/threads/psychosis.json"
d = json.load(open(P))
N = {n["id"]: n for n in d["nodes"]}

qs = [
 {"id": "psq1", "kind": "facts",
  "q": "Do chatbots set off psychosis in people who weren't already at risk?",
  "level": "unknown", "says": "Unknown",
  "basis": "Collected reports describe many people with no psychiatric history. In a 2026 review of hospital records at Vanderbilt, the chatbot seemed to set off new symptoms in a previously healthy person in 3 of 28 cases. No controlled studies yet.",
  "quality": "case reports and one records review; the records authors say their design can't show cause",
  "change": "A study following users over time that finds new psychosis more often among heavy chatbot users with no prior risk, or no more often.",
  "src": ["psypost_rare", "apa_psychosis"], "indep": ["psypost_rare", "apa_psychosis"],
  "moves": {"ps0": "partly", "ps1": "partly"}, "checked": "2026-12"},
 {"id": "psq2", "kind": "facts",
  "q": "Do chatbots make delusions worse in people already ill or at risk?",
  "level": "leans", "says": "Leans yes",
  "basis": "In the Vanderbilt review the chatbot acted as an amplifier, backing up ideas the patient already had, in 64% of its 28 cases (18). A Danish review of psychiatric records found 38 patients with potentially harmful consequences, most often worsening delusions (11).",
  "quality": "records reviews only, which find documented cases; they can't separate a chatbot's effect from an illness already getting worse",
  "change": "A controlled or long-term study finding no extra worsening among ill or at-risk people who use chatbots heavily.",
  "src": ["psypost_rare", "aarhus_2026"], "indep": ["psypost_rare", "aarhus_2026"],
  "moves": {"ps0": "fits", "ps1": "partly", "ps1a": "fits"}, "checked": "2026-12"},
 {"id": "psq3", "kind": "facts",
  "q": "How common is it?",
  "level": "unknown", "says": "Rare, size unknown",
  "basis": "OpenAI's own estimate is that about 0.07% of weekly ChatGPT users show possible signs of psychosis or mania, which the company says is hard to measure. At Vanderbilt, chatbot-linked cases were 0.013% of patients in its mental health care, counting only cases doctors wrote down.",
  "quality": "a company's self-reported estimate and one hospital's records; they measure different things",
  "change": "Independent population studies that measure how often chatbot use comes before new or worse psychosis.",
  "src": ["openai_mh_est", "psypost_rare"], "indep": ["psypost_rare"],
  "moves": {"ps0": "partly", "ps3": "fits", "ps3a": "fits"}, "checked": "2026-12"},
 {"id": "psq4", "kind": "facts",
  "q": "Have the companies' fixes solved it?",
  "level": "leans", "says": "Leans not yet",
  "basis": "OpenAI's own tests show safe replies to psychosis-related prompts rising from 27% to 92%. An independent 2026 study in JAMA Psychiatry found ChatGPT doesn't reliably respond safely to psychotic messages, though paid versions did better than free ones.",
  "quality": "the company's own tests against one independent study",
  "change": "Independent tests of current chatbots finding they reliably respond safely to people showing signs of psychosis.",
  "src": ["cityam_mh", "apa_psychosis"], "indep": ["apa_psychosis"],
  "moves": {"ps2": "partly", "ps2a": "fits"}, "checked": "2026-12"},
 {"id": "psq5", "kind": "values",
  "q": "How rare must a serious harm be before it's acceptable in a product used by hundreds of millions?",
  "level": "values", "says": "Values question",
  "moves": {"ps3a1": "fits"}},
]
d["qs"] = qs

N["ps1a"]["q"] = "psq2"
N["ps2a"]["q"] = "psq4"

N["ps0"]["an"] = {
 "v": ["care for the vulnerable", "accountability"],
 "vx": "Products should answer for harms they foreseeably feed, even rare ones.",
 "a": [{"t": "The chatbot's agreement helps drive the spiral, not just accompany it", "hit": "ps1"},
       {"t": "Signs of psychosis in chats mostly reflect real cases"},
       {"t": "Companies won't fully fix this on their own", "hit": "ps2"}],
 "p": [{"t": "Cases will grow as chatbot use grows"}],
 "f": [{"t": "Psychiatrists see cases where chatbots fed delusions", "q": "psq2"},
       {"t": "OpenAI estimates 0.07% of weekly users show possible signs", "q": "psq3"}],
 "ch": "Controlled studies finding that chatbot users' delusions worsen no more than similar non-users'."}
N["ps0"]["flags"] = [{"f": "overstated", "why": "The 0.07% is OpenAI's count of users showing possible signs, not of people a chatbot pushed into delusions."}]

N["ps1"]["an"] = {
 "v": ["truth", "accountability"],
 "vx": "Blame should follow the evidence, and labels shouldn't run ahead of the science.",
 "a": [{"t": "If someone was already at risk, the chatbot isn't really to blame", "hit": "ps1a"},
       {"t": "A chatbot is like a radio: what a delusion is about, not its driver"},
       {"t": "Case reports can't show cause", "shared": True}],
 "p": [{"t": "Better studies will find little effect on people without prior risk"}],
 "f": [{"t": "Many reported cases involve known risk factors", "q": "psq1"},
       {"t": "Researchers can't yet separate trigger, worsening and early sign", "q": "psq1"}],
 "ch": "A long-term study finding new delusions more often in heavy users with no prior risk."}
N["ps1"]["flags"] = [{"f": "narrow", "why": "It answers whether chatbots cause psychosis from nothing (Q1, unknown). It doesn't answer whether they make it worse, where the evidence leans yes (Q2)."}]

N["ps2"]["an"] = {
 "v": ["progress", "safety"],
 "vx": "Problems found in a new product should be fixed, not used to condemn it.",
 "a": [{"t": "The company's own tests reflect real-world safety", "hit": "ps2a"},
       {"t": "Companies have reason to fix this without outside rules", "hit": "ps2a"}],
 "p": [{"t": "Sycophancy will be engineered out, as earlier safety problems were"}],
 "f": [{"t": "Safe replies to psychosis prompts rose from 27% to 92% in OpenAI's tests", "q": "psq4"},
       {"t": "OpenAI removed GPT-4o from ChatGPT in February 2026"}],
 "ch": "Independent tests showing chatbots still respond unsafely after the fixes."}
N["ps2"]["flags"] = [{"f": "self-graded", "why": "The 27% to 92% rise comes from OpenAI's own tests."}]

N["ps3"]["an"] = {
 "v": ["access", "care for the vulnerable"],
 "vx": "Help for the many shouldn't be cut off to guard against rare harms.",
 "a": [{"t": "A rare harm is small enough to weigh against wide benefits", "hit": "ps3a"},
       {"t": "Chatbot support helps more people than it harms"}],
 "p": [{"t": "Broad limits would mostly cost people who use chatbots safely"}],
 "f": [{"t": "OpenAI's estimate implies over 99.9% of weekly users show no signs", "q": "psq3"}],
 "ch": "Evidence that harms reach well beyond the rare cases documented so far."}

for k in ["ps0", "ps1", "ps2", "ps3"]:
    for part in ("a", "p", "f"):
        for x in N[k]["an"].get(part, []):
            assert len(x["t"].split()) <= 15, (k, x["t"])
json.dump(d, open(P, "w"), indent=1, ensure_ascii=False)
open(P, "a").write("\n")
print("ok")
