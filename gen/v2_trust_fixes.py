# Fixes from the Haiku content review and blind verdicts of the trust v2 unit (Dec 13, 2026).
# Blind verdicts: agreed on tq2 and tq4 (leans). Disagreed on tq1 (blind: settled; kept leans, because accuracy on easy,
# well-indexed questions is high and "settled" needs the other answer tested and failed) and on tq5 (blind: leans yes for
# prominent news in multiple choice; kept contested because the question is about everyday questions, and free-response,
# Hindi and false-premise results pull the other way). The two kept calls cut in opposite directions.
# Applied: 1, 2, 3, 4, 6, 7, 8 (reworded), 9, 11; added tq3 quality.
# Declined: 5 (the "small probe ... rough limit" wording isn't in the source read); 10 ("self-graded" is for a party grading
# its own product; Clear Spark's survey isn't about its own product, and the move names it as a marketing firm).
import json
P = "data/threads/trust.json"; d = json.load(open(P)); N = {n["id"]: n for n in d["nodes"]}; Q = {q["id"]: q for q in d["qs"]}
def rep(obj, key, old, new):
    assert old in obj[key], (key, old); obj[key] = obj[key].replace(old, new)
rep(Q["tq2"], "basis", "A marketing firm's survey found 17.4% of AI users said they always check.",
    "A marketing firm's survey found 78.5% of 2,127 US adults had let AI information shape a real decision, and 17.4% of AI users said they always check.")
rep(Q["tq2"], "basis", "A 2026 preprint found checking depends largely on the person.",
    "A 2026 preprint found checking depends largely on the person. Clicks are only a proxy: none of these measure whether people verify what they read.")
rep(Q["tq4"], "quality", "two studies, both preprints, on tasks where a good source exists",
    "two preprints, on tasks where a good source exists; the PolitiFact test used PolitiFact's own summaries and labels, which may flatter the gain")
rep(Q["tq5"], "basis", "A 2025 test of eight AI search tools found over 60% of answers about news articles wrong.",
    "A 2025 test of eight AI search tools gave wrong answers to over 60% of requests to name a news excerpt's headline, publisher, date and link.")
N["tr2a"]["an"]["f"][0]["t"] = "Over 60% of answers naming a news excerpt's source were wrong in 2025"
N["tr1a"]["an"]["f"][0]["t"] = "People hovered over or clicked chatbot sources under a quarter of the time"
N["tr2"]["flags"][0]["why"] = "Its claim that models now say 'I don't know' rests on OpenAI's account of its own models; it names no source for fewer invented answers."
rep(Q["tq1"], "basis", "by one researcher's count.", "by one researcher's count; he says people representing themselves file many of the flawed documents.")
N["tr2a1"]["an"]["vx"] = "Fixing the cause beats adding checks afterward."
Q["tq3"]["quality"] = "one working paper, one older model, one task"
for k in N:
    for part in ("a", "p", "f"):
        for x in N[k].get("an", {}).get(part, []): assert len(x["t"].split()) <= 15, (k, x["t"])
json.dump(d, open(P, "w"), indent=1, ensure_ascii=False); open(P, "a").write("\n"); print("ok")
